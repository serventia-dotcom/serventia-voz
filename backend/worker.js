import Anthropic from "@anthropic-ai/sdk";

/**
 * Serventia Áudio e Vídeo — Backend (Cloudflare Worker)
 * ----------------------------------------------------------------------------
 * Faz duas coisas:
 *   1) PAGAMENTO — vende pacotes de minutos via Mercado Pago (Pix) e credita
 *      o saldo do usuário quando o pagamento é aprovado (webhook).
 *   2) TRANSCRIÇÃO — transcreve via Transkriptor e desconta os minutos usados.
 *
 * Segredos (configurar com `wrangler secret put`):
 *   MP_ACCESS_TOKEN        -> Access Token de PRODUÇÃO do Mercado Pago
 *   TRANSKRIPTOR_API_KEY   -> chave da API do Transkriptor
 *   RESEND_API_KEY         -> (opcional) chave do Resend para enviar e-mail com a
 *                             marca Serventia.ai. Sem ela, o sistema simplesmente
 *                             não envia e-mail — nada quebra.
 *   MP_TESTE               -> (opcional) "1" durante os testes em sandbox: faz o
 *                             Pix ser aprovado automaticamente (pagador "APRO").
 *                             REMOVA (ou deixe diferente de "1") em produção.
 *   EXIGIR_LOGIN           -> (opcional) "1" liga a exigência de login por código
 *                             enviado ao e-mail (saldo, transcrever, apagar).
 *                             Ligue só DEPOIS de publicar o site novo e ativar o Resend.
 *   ADMIN_TOKEN            -> (opcional) senha para o endpoint de simulação de
 *                             aprovação (/api/simular-pagamento), usado só em teste.
 *   ANTHROPIC_API_KEY      -> (opcional) chave da API do Claude, usada na "Ata de
 *                             prints e fotos" (lê o texto das capturas de tela).
 *                             Sem ela, essa tela avisa que a leitura não está ativa.
 *   MIN_POR_IMAGEM         -> (opcional) minutos descontados do saldo por imagem
 *                             lida (padrão: 1).
 *
 * Banco (D1): binding `DB` (ver schema.sql)
 * ----------------------------------------------------------------------------
 */

// Identidade da marca usada nos e-mails (ajuste quando o domínio estiver no ar).
// remetente PRECISA usar um domínio verificado no Resend (SPF/DKIM).
const MARCA = {
  nome:      "Serventia.ai",
  remetente: "Serventia.ai <contato@atavoz.com.br>",
  site:      "https://atavoz.com.br",
  logo:      "https://serventia-voz.pages.dev/icon-192.png", // troque se o logo ficar em outra URL
  cor:       "#833178",
  corEsc:    "#5C2154",
  corViva:   "#A6459A",
};

// Pacotes de créditos (edite os valores como quiser). Preço em BRL.
// valor = preço CHEIO mensal. Os descontos são calculados no servidor:
//   CNS válido ................ 10%
//   CNS + código CNBMINAS ..... 20%
//   Plano anual (sozinho) ..... 30% sobre 12x o mensal (pagamento único)
const PACOTES = {
  avulso:    { nome: "Avulso",    minutos: 30,  valor: 39.90 },
  padrao:    { nome: "Padrão",    minutos: 150, valor: 169.90 },
  serventia: { nome: "Serventia", minutos: 500, valor: 499.90 },
};

// -------- Cupons de desconto por associação (SECRETO — não exibir ao usuário) --------
// Cada código -> { desconto (fração), associacao }. Para adicionar outra associação
// ou outro código no futuro, basta incluir uma nova linha aqui.
const CUPONS = {
  CNBMINAS10: { desconto: 0.10, associacao: "CNB-Minas" },
  CNBMINAS20: { desconto: 0.20, associacao: "CNB-Minas" },
};
const DESC_ANUAL = 0.30; // 30% (plano anual, pagamento único)
const MESES_ANO = 12;

// Auphonic — melhoria OPCIONAL de áudio (redução de ruído + nivelamento).
// Usa o preset padrão do próprio Auphonic "Voice Cleaner" (remove ruído e nivela a voz).
// O preset pessoal antigo ("2GL9VB...") não existe mais na conta, e toda melhoria
// falhava em silêncio. Para usar outro preset, defina a variável AUPHONIC_PRESET.
// A chave fica no segredo AUPHONIC_API_KEY (wrangler secret put AUPHONIC_API_KEY).
const AUPHONIC_PRESET_PADRAO = "auphonic_cleaner";

function cnsNormalizado(cns) {
  return String(cns || "").replace(/\D/g, "");
}

// Normaliza o código digitado (maiúsculas, sem espaços) e procura no registro.
function acharCupom(codigo) {
  const k = String(codigo || "").trim().toUpperCase().replace(/\s+/g, "");
  return CUPONS[k] ? { codigo: k, desconto: CUPONS[k].desconto, associacao: CUPONS[k].associacao } : null;
}

const arredonda2 = (n) => Math.round(n * 100) / 100;

// Calcula a cobrança (valor + desconto + associação) no servidor — nunca confie no preço do navegador.
// Regra: o desconto vem 100% do CÓDIGO. O CNS é só identificação (entra no relatório). Anual = 30% sozinho.
function calcularCobranca(pacote, { promo, periodo }) {
  const p = PACOTES[pacote];
  if (!p) return null;
  if (periodo === "anual") {
    return { periodo: "anual", minutos: p.minutos,
             valor: arredonda2(p.valor * MESES_ANO * (1 - DESC_ANUAL)),
             desconto: "anual30", cupom: null, associacao: null, percentual: 30 };
  }
  const c = acharCupom(promo);
  const fator = c ? 1 - c.desconto : 1;
  return { periodo: "mensal", minutos: p.minutos, valor: arredonda2(p.valor * fator),
           desconto: c ? c.codigo : "nenhum", cupom: c ? c.codigo : null,
           associacao: c ? c.associacao : null, percentual: c ? Math.round(c.desconto * 100) : 0 };
}

// Verifica se o CNS dá direito ao desconto de associado CNB.
// Se houver lista de associados cadastrada (tabela cnb_associados), exige estar nela;
// se a lista estiver vazia, aceita qualquer CNS de formato válido (autodeclaração).
async function ehAssociadoCNB(env, cns) {
  const n = cnsNormalizado(cns);
  if (n.length < 6 || n.length > 7) return false;
  try {
    const c = await env.DB.prepare("SELECT COUNT(*) AS n FROM cnb_associados").first();
    if (c && c.n > 0) {
      const achou = await env.DB.prepare("SELECT 1 FROM cnb_associados WHERE cns = ?").bind(n).first();
      return !!achou;
    }
  } catch (e) { /* tabela pode não existir ainda */ }
  return true;
}

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Authorization",
};

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), {
    status,
    headers: { "Content-Type": "application/json", ...CORS },
  });

// ---------------------------------------------------------------- utilidades D1
// Os créditos valem por 30 dias a partir da compra. Cada nova compra renova a
// validade de todo o saldo para +30 dias. Passado o prazo, o saldo vira 0.
// Plano ANUAL: renova a cota a cada 30 dias (sem acumular) por 12 meses.

// Renova o ciclo do plano anual de um usuário, se necessário (leitura seamless).
async function garantirCicloAnual(env, email) {
  // Plano anual ativo e ciclo de 30 dias vencido -> repõe a cota (não acumula).
  await env.DB.prepare(
    `UPDATE usuarios
        SET minutos = plano_minutos, expira_em = datetime('now','+30 days')
      WHERE email = ? AND plano IS NOT NULL
        AND plano_fim > datetime('now')
        AND (expira_em IS NULL OR expira_em < datetime('now'))`
  ).bind(email).run();
  // Plano anual terminou (12 meses) -> encerra o plano; o saldo passa a expirar normalmente.
  await env.DB.prepare(
    `UPDATE usuarios SET plano = NULL, plano_minutos = NULL, plano_fim = NULL
      WHERE email = ? AND plano IS NOT NULL AND plano_fim < datetime('now')`
  ).bind(email).run();
}

async function infoSaldo(env, email) {
  await garantirCicloAnual(env, email);
  const row = await env.DB.prepare(
    `SELECT CASE WHEN expira_em IS NOT NULL AND expira_em < datetime('now')
                 THEN 0 ELSE minutos END AS minutos,
            expira_em, plano, plano_fim
       FROM usuarios WHERE email = ?`
  ).bind(email).first();
  return row
    ? { minutos: row.minutos, expira_em: row.expira_em, plano: row.plano, plano_fim: row.plano_fim }
    : { minutos: 0, expira_em: null, plano: null, plano_fim: null };
}

async function saldoDe(env, email) {
  return (await infoSaldo(env, email)).minutos;
}

// Ativa (ou renova) um plano anual: cota imediata + validade de 30 dias + fim em 12 meses.
async function ativarPlanoAnual(env, email, pacote, allowance) {
  await env.DB.prepare(
    `INSERT INTO usuarios (email, minutos, criado_em, expira_em, plano, plano_minutos, plano_fim)
     VALUES (?, ?, datetime('now'), datetime('now','+30 days'), ?, ?, datetime('now','+365 days'))
     ON CONFLICT(email) DO UPDATE SET
       minutos = excluded.minutos,
       expira_em = datetime('now','+30 days'),
       plano = excluded.plano,
       plano_minutos = excluded.plano_minutos,
       plano_fim = datetime('now','+365 days')`
  ).bind(email, allowance, pacote, allowance).run();
}

async function creditar(env, email, minutos) {
  // Se o saldo anterior já estava vencido, ele é descartado (começa do zero);
  // caso contrário, soma. Em ambos os casos, renova a validade para +30 dias.
  await env.DB.prepare(
    `INSERT INTO usuarios (email, minutos, criado_em, expira_em)
     VALUES (?, ?, datetime('now'), datetime('now','+30 days'))
     ON CONFLICT(email) DO UPDATE SET
       minutos = CASE
         WHEN usuarios.expira_em IS NOT NULL AND usuarios.expira_em < datetime('now')
         THEN excluded.minutos
         ELSE usuarios.minutos + excluded.minutos END,
       expira_em = datetime('now','+30 days')`
  ).bind(email, minutos).run();
}

async function debitar(env, email, minutos) {
  await env.DB.prepare(
    "UPDATE usuarios SET minutos = MAX(0, minutos - ?) WHERE email = ?"
  ).bind(minutos, email).run();
}

// Confirma uma compra aprovada: credita os minutos, marca como paga e envia o
// comprovante por e-mail. Idempotente — se já estiver 'paga', não faz nada.
// Usada tanto pelo webhook do Mercado Pago quanto pela simulação de teste.
async function confirmarCompra(env, paymentId) {
  const compra = await env.DB.prepare(
    "SELECT * FROM compras WHERE payment_id = ?"
  ).bind(String(paymentId)).first();
  if (!compra || compra.status === "paga") return { creditado: false };

  if (compra.periodo === "anual") {
    await ativarPlanoAnual(env, compra.email, compra.pacote, compra.minutos);
  } else {
    await creditar(env, compra.email, compra.minutos);
  }
  await env.DB.prepare("UPDATE compras SET status = 'paga' WHERE payment_id = ?")
    .bind(String(paymentId)).run();

  const saldo = await saldoDe(env, compra.email);
  const assunto = compra.periodo === "anual"
    ? `Serventia.ai — Plano Anual ativado (${compra.minutos} min/mês)`
    : `Serventia.ai — pagamento confirmado (+${compra.minutos} min)`;
  await enviarEmail(env, {
    para: compra.email,
    assunto,
    html: emailCompraHtml({
      email: compra.email, pacote: compra.pacote,
      minutos: compra.minutos, valor: compra.valor, saldo, periodo: compra.periodo,
    }),
  });
  return { creditado: true, email: compra.email, minutos: compra.minutos, saldo, periodo: compra.periodo };
}

// ---------------------------------------------------------------- Mercado Pago
async function criarPagamentoPix(env, { email, pacote, valor, notificationUrl }) {
  // Em modo de teste (MP_TESTE = "1"), o Mercado Pago aprova o Pix
  // automaticamente quando o nome do pagador é "APRO" — assim o webhook
  // dispara sem precisar escanear QR. Em produção, isso NÃO é enviado.
  const teste = String(env.MP_TESTE || "") === "1";
  const payer = teste ? { email, first_name: "APRO" } : { email };

  const resp = await fetch("https://api.mercadopago.com/v1/payments", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${env.MP_ACCESS_TOKEN}`,
      "Content-Type": "application/json",
      "X-Idempotency-Key": crypto.randomUUID(),
    },
    body: JSON.stringify({
      transaction_amount: Number(valor),
      description: `Serventia Voz — pacote ${pacote}`,
      payment_method_id: "pix",
      payer,
      notification_url: notificationUrl,
    }),
  });
  const dados = await resp.json();
  if (!resp.ok) throw new Error(dados.message || "Falha ao criar cobrança no Mercado Pago");
  return dados;
}

// Cria uma cobrança por BOLETO. O Mercado Pago exige dados completos do pagador
// (nome, sobrenome, CPF/CNPJ e endereço completo).
async function criarPagamentoBoleto(env, { email, pacote, valor, notificationUrl, pagador }) {
  const p = pagador || {};
  const doc = String(p.doc || "").replace(/\D/g, "");
  const tipoDoc = doc.length > 11 ? "CNPJ" : "CPF";
  const teste = String(env.MP_TESTE || "") === "1";
  const resp = await fetch("https://api.mercadopago.com/v1/payments", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${env.MP_ACCESS_TOKEN}`,
      "Content-Type": "application/json",
      "X-Idempotency-Key": crypto.randomUUID(),
    },
    body: JSON.stringify({
      transaction_amount: Number(valor),
      description: `Serventia Voz — pacote ${pacote}`,
      payment_method_id: "bolbradesco",
      payer: {
        email,
        first_name: teste ? "APRO" : (p.nome || ""),
        last_name: p.sobrenome || "",
        identification: { type: tipoDoc, number: doc },
        address: {
          zip_code: String(p.cep || "").replace(/\D/g, ""),
          street_name: p.rua || "",
          street_number: String(p.numero || "N/A"),
          neighborhood: p.bairro || "",
          city: p.cidade || "",
          federal_unit: String(p.uf || "").toUpperCase().slice(0, 2),
        },
      },
      notification_url: notificationUrl,
    }),
  });
  const dados = await resp.json();
  if (!resp.ok) throw new Error(dados.message || "Falha ao gerar o boleto no Mercado Pago");
  return dados;
}

async function consultarPagamento(env, paymentId) {
  const resp = await fetch(`https://api.mercadopago.com/v1/payments/${paymentId}`, {
    headers: { "Authorization": `Bearer ${env.MP_ACCESS_TOKEN}` },
  });
  return resp.json();
}

// ---------------------------------------------------------------- E-mail (Resend)
// Envio best-effort: se não houver RESEND_API_KEY ou se falhar, o fluxo continua.
async function enviarEmail(env, { para, assunto, html }) {
  if (!env.RESEND_API_KEY || !para) return false;
  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${env.RESEND_API_KEY}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        from: MARCA.remetente,
        to: [para],
        subject: assunto,
        html,
      }),
    });
    return r.ok;
  } catch (e) {
    return false; // e-mail nunca deve derrubar o pagamento
  }
}

const brl = (v) => "R$ " + Number(v || 0).toFixed(2).replace(".", ",");

// Modelo de e-mail (comprovante de compra) na marca Serventia.ai
function emailCompraHtml({ email, pacote, minutos, valor, saldo, periodo }) {
  const nomePacote = (PACOTES[pacote] && PACOTES[pacote].nome) || pacote || "—";
  const anual = periodo === "anual";
  const linhaPlano = anual ? "Plano Anual — " + nomePacote : nomePacote + " (mensal)";
  const linhaMin = anual
    ? minutos + " min/mês (renova a cada 30 dias, 12 meses)"
    : "+" + minutos + " min";
  return `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;background:#F7F2F8;font-family:Arial,Helvetica,sans-serif;color:#3a3a3c">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F7F2F8;padding:24px 12px">
    <tr><td align="center">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
             style="max-width:560px;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 6px 22px rgba(92,33,84,.08)">
        <tr><td style="background:linear-gradient(135deg,${MARCA.corEsc},${MARCA.cor} 55%,${MARCA.corViva});padding:28px 24px;text-align:center">
          <img src="${MARCA.logo}" alt="${MARCA.nome}" width="52" height="52" style="display:inline-block;border:0;margin-bottom:8px">
          <div style="color:#fff;font-size:20px;font-weight:bold;letter-spacing:.3px">Pagamento confirmado</div>
          <div style="color:#f2e6f0;font-size:13px;margin-top:4px">Seus créditos já estão disponíveis</div>
        </td></tr>
        <tr><td style="padding:26px 28px">
          <p style="font-size:15px;margin:0 0 14px">Olá! Recebemos o seu pagamento e adicionamos os minutos ao seu saldo. Este e-mail serve como <b>comprovante</b> da compra.</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #f0d9ec;border-radius:12px;background:#fff6fb;margin:8px 0 18px">
            <tr><td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef">Plano</td>
                <td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef;text-align:right;font-weight:bold">${linhaPlano}</td></tr>
            <tr><td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef">Minutos</td>
                <td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef;text-align:right;font-weight:bold;color:${MARCA.cor}">${linhaMin}</td></tr>
            <tr><td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef">Valor pago</td>
                <td style="padding:12px 16px;font-size:14px;border-bottom:1px solid #f3e2ef;text-align:right;font-weight:bold">${brl(valor)}</td></tr>
            <tr><td style="padding:12px 16px;font-size:14px">Saldo atual</td>
                <td style="padding:12px 16px;font-size:14px;text-align:right;font-weight:bold;color:${MARCA.cor}">${saldo} min</td></tr>
          </table>
          <p style="font-size:13px;color:#8a7a8c;margin:0 0 18px">Conta de créditos: <b>${email}</b></p>
          <div style="text-align:center;margin:6px 0 4px">
            <a href="${MARCA.site}" style="display:inline-block;background:${MARCA.cor};color:#fff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 26px;border-radius:12px">Transcrever agora</a>
          </div>
        </td></tr>
        <tr><td style="padding:16px 28px 4px;text-align:center">
          <div style="font-size:12.5px;color:#8a7a8c;background:#faf5fb;border:1px solid #f0e4f2;border-radius:10px;padding:10px 12px">
            🧾 <b>Nota fiscal:</b> para emissão de NF, solicite pelo e-mail
            <a href="mailto:contato@serventia.ai" style="color:${MARCA.cor}">contato@serventia.ai</a>,
            informando o e-mail desta compra.</div>
        </td></tr>
        <tr><td style="padding:14px 28px;border-top:1px solid #f0eaf2;text-align:center">
          <div style="font-size:12px;color:#9a8a9c">${MARCA.nome} — transcrição de áudio e vídeo para serventias</div>
          <div style="font-size:12px;color:#b8a8ba;margin-top:4px">Dúvidas? Responda este e-mail ou escreva para contato@serventia.ai</div>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body></html>`;
}

// ---------------------------------------------------------------- Transkriptor
const TK = "https://api.tor.app/developer";
const tkHeaders = (key) => ({
  "Authorization": `Bearer ${key}`,
  "Content-Type": "application/json",
  "Accept": "application/json",
});

async function tkTranscrever(env, { arquivoBlob, arquivoNome, url, language, service }) {
  let orderId;
  if (url) {
    const r = await fetch(`${TK}/transcription/url`, {
      method: "POST", headers: tkHeaders(env.TRANSKRIPTOR_API_KEY),
      body: JSON.stringify({ url, language, service }),
    });
    orderId = (await r.json()).order_id;
  } else {
    const up = await fetch(`${TK}/transcription/local_file/get_upload_url`, {
      method: "POST", headers: tkHeaders(env.TRANSKRIPTOR_API_KEY),
      body: JSON.stringify({ file_name: arquivoNome }),
    });
    const { upload_url, public_url } = await up.json();
    await fetch(upload_url, { method: "PUT", body: arquivoBlob });
    const ini = await fetch(`${TK}/transcription/local_file/initiate_transcription`, {
      method: "POST", headers: tkHeaders(env.TRANSKRIPTOR_API_KEY),
      body: JSON.stringify({ url: public_url, language, service }),
    });
    orderId = (await ini.json()).order_id;
  }
  if (!orderId) throw new Error("Transkriptor não retornou order_id.");

  // Poll (limitado pelo tempo do Worker; áudios curtos concluem rápido)
  for (let i = 0; i < 40; i++) {
    await new Promise((r) => setTimeout(r, 4000));
    const r = await fetch(`${TK}/files/${orderId}/content`, { headers: tkHeaders(env.TRANSKRIPTOR_API_KEY) });
    const dados = await r.json();
    const status = (dados.status || "").toLowerCase();
    if (status === "completed") return { content: dados.content || [], orderId };
    if (["failed", "error", "cancelled"].includes(status))
      throw new Error(`Transkriptor falhou (status: ${status}).`);
  }
  throw new Error("Tempo esgotado esperando o Transkriptor.");
}

async function tkDeletar(env, orderId) {
  const r = await fetch(`${TK}/files/${orderId}`, {
    method: "DELETE", headers: tkHeaders(env.TRANSKRIPTOR_API_KEY),
  });
  return r.ok;
}

function formatar(content, comTempo = true) {
  const mmss = (ms) => {
    const s = Math.floor((ms || 0) / 1000);
    return `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
  };
  const mapa = {}; const linhas = [];
  for (const seg of content || []) {
    const spk = seg.Speaker || "";
    if (spk && !(spk in mapa)) mapa[spk] = `Locutor ${Object.keys(mapa).length + 1}`;
    const tempo = comTempo ? `[${mmss(seg.StartTime)}] ` : "";
    const pre = mapa[spk] ? `${mapa[spk]}: ` : "";
    const t = (seg.text || "").trim();
    if (t) linhas.push(`${tempo}${pre}${t}`);
  }
  return linhas.join("\n");
}

function minutosDoConteudo(content) {
  let fim = 0;
  for (const seg of content || []) fim = Math.max(fim, seg.EndTime || 0);
  return Math.max(1, Math.ceil(fim / 60000)); // arredonda pra cima; mínimo 1
}

// ---------------------------------------------------------------- Auphonic
// Melhora o áudio (redução de ruído + nivelamento) usando o preset configurado.
// Fluxo: inicia a produção (Simple API) -> aguarda ficar "Done" (status 3) ->
// baixa o arquivo MP3 limpo e o devolve como Blob para transcrever.
// Se qualquer etapa falhar, LANÇA erro (o chamador cai no plano B: usa o áudio
// original e cobra simples). Nunca deve derrubar a transcrição.
async function auphonicMelhorar(env, arquivoBlob, arquivoNome) {
  const key = env.AUPHONIC_API_KEY;
  if (!key) throw new Error("Auphonic não configurado (sem AUPHONIC_API_KEY).");
  const auth = { "Authorization": "bearer " + key };

  // 1) Inicia a produção com o preset (upload do arquivo original)
  const fd = new FormData();
  fd.append("preset", env.AUPHONIC_PRESET || AUPHONIC_PRESET_PADRAO);
  fd.append("title", arquivoNome || "audio");
  fd.append("action", "start");
  fd.append("input_file", arquivoBlob, arquivoNome || "audio");
  const ini = await fetch("https://auphonic.com/api/simple/productions.json", {
    method: "POST", headers: auth, body: fd,
  });
  const iniJson = await ini.json().catch(() => ({}));
  const uuid = iniJson && iniJson.data && iniJson.data.uuid;
  if (!ini.ok || !uuid)
    throw new Error("Auphonic: falha ao iniciar (" +
      ((iniJson && (iniJson.error_message || iniJson.error_code)) || ini.status) + ").");

  // 2) Aguarda concluir (status 3 = Done). Limitado pelo tempo do Worker.
  for (let i = 0; i < 60; i++) {
    await new Promise((r) => setTimeout(r, 4000));
    const st = await fetch("https://auphonic.com/api/production/" + uuid + ".json", { headers: auth });
    const sj = await st.json().catch(() => ({}));
    const dados = (sj && sj.data) || {};
    const status = dados.status;
    const statusStr = String(dados.status_string || "").toLowerCase();
    if (status === 3) {
      const saidas = dados.output_files || [];
      const mp3 = saidas.find((o) => String(o.format || "").toLowerCase().includes("mp3")) || saidas[0];
      if (!mp3 || !mp3.download_url) throw new Error("Auphonic: sem arquivo de saída.");
      const dl = await fetch(mp3.download_url, { headers: auth });
      if (!dl.ok) throw new Error("Auphonic: falha ao baixar o áudio limpo.");
      const buf = await dl.arrayBuffer();
      // Devolve o áudio limpo (para transcrever) e o uuid da produção
      // (para o cliente poder baixar depois via /api/audio-melhorado).
      return { blob: new Blob([buf], { type: "audio/mpeg" }), uuid };
    }
    if (statusStr.includes("error") || statusStr.includes("incomplet") || statusStr.includes("fail"))
      throw new Error("Auphonic: " + (dados.status_string || "erro no processamento") + ".");
  }
  throw new Error("Auphonic: tempo esgotado no processamento.");
}

// ---------------------------------------------------------------- ata de prints e fotos (Claude)
// O navegador manda a imagem (já reduzida) e o Claude devolve, em JSON, o que está na
// tela: aplicativo, contato, foto de perfil, mensagens com remetente/data/hora e uma
// narração pronta para a ata. O hash SHA-256 é calculado no navegador, sobre o arquivo
// ORIGINAL, e não passa por aqui.
const MODELO_VISAO = "claude-opus-5-5";
const IMG_TIPOS = ["image/jpeg", "image/png", "image/webp", "image/gif"];
const IMG_MAX_BYTES = 3.5 * 1024 * 1024; // limite da API: 5 MB por imagem depois do base64
const IMG_MAX_PARTES = 12;               // print comprido cortado em até 12 partes (cobrado como 1 imagem)

const minPorImagem = (env) => {
  const n = Number(env.MIN_POR_IMAGEM);
  return Number.isFinite(n) && n >= 0 ? n : 1;
};

function base64DeBuffer(buf) {
  const bytes = new Uint8Array(buf);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}

const LEITURA_SCHEMA = {
  type: "object",
  additionalProperties: false,
  required: ["tipo", "aplicativo", "cabecalho", "barra_de_status", "mensagens", "texto_integral",
             "descricao_visual", "narrativa_ata", "trechos_ilegiveis"],
  properties: {
    tipo: { type: "string", enum: ["conversa", "publicacao", "comentarios", "perfil", "email", "outra_tela", "fotografia", "documento"] },
    aplicativo: { type: "string" },
    cabecalho: {
      type: "object",
      additionalProperties: false,
      required: ["nome_exibido", "identificador", "foto_perfil", "status"],
      properties: {
        nome_exibido: { type: "string" },
        identificador: { type: "string" },
        foto_perfil: { type: "string" },
        status: { type: "string" },
      },
    },
    barra_de_status: { type: "string" },
    mensagens: {
      type: "array",
      items: {
        type: "object",
        additionalProperties: false,
        required: ["remetente", "lado", "data", "hora", "tipo", "conteudo", "observacao"],
        properties: {
          remetente: { type: "string" },
          lado: { type: "string", enum: ["recebida", "enviada", "indefinido"] },
          data: { type: "string" },
          hora: { type: "string" },
          tipo: { type: "string", enum: ["texto", "audio", "imagem", "video", "documento", "figurinha", "link", "apagada", "chamada", "outro"] },
          conteudo: { type: "string" },
          observacao: { type: "string" },
        },
      },
    },
    texto_integral: { type: "string" },
    descricao_visual: { type: "string" },
    narrativa_ata: { type: "string" },
    trechos_ilegiveis: { type: "string" },
  },
};

const LEITURA_SISTEMA = `Você auxilia um tabelião de notas brasileiro a redigir atas notariais de capturas de tela (prints) e fotografias.
Você recebe UMA imagem e deve descrever, com fidelidade absoluta, somente o que está visível nela. O tabelião confere tudo antes de lavrar a ata.

Regras de fidelidade:
- Transcreva os textos exatamente como aparecem: mesma grafia, erros de digitação, abreviações, maiúsculas, pontuação e emojis (descreva o emoji entre colchetes quando não puder reproduzi-lo, ex.: [emoji de polegar para cima]).
- Nunca invente, complete ou corrija nomes, números, datas, horas ou palavras. O que estiver cortado, borrado ou ilegível deve ser marcado como [ilegível] ou [cortado] e listado em "trechos_ilegiveis".
- Não identifique pessoas reais pelo rosto. Descreva a foto de perfil apenas pelo que se vê (ex.: "fotografia de pessoa de cabelos escuros sorrindo, fundo azul"; "ícone padrão sem foto").
- Não faça juízo de valor nem conclusões sobre autenticidade, intenção ou veracidade do conteúdo.

Como preencher:
- tipo: o tipo de tela. "fotografia" para foto comum (cena, objeto, documento fotografado com câmera).
- aplicativo: o aplicativo ou site reconhecível (WhatsApp, Instagram, Facebook, Gmail, Outlook, Telegram, SMS etc.). Use "" se não for possível saber.
- cabecalho: dados do topo da tela. nome_exibido = nome do contato, grupo, perfil ou remetente do e-mail; identificador = número de telefone, @usuário ou endereço de e-mail visível; foto_perfil = descrição objetiva da foto de perfil; status = "online", "visto por último...", "digitando..." ou outra informação visível. Use "" no que não aparecer.
- barra_de_status: hora do relógio do aparelho, operadora, bateria e sinais visíveis na barra superior do celular, se houver.
- mensagens: cada mensagem, comentário ou e-mail, na ordem em que aparece, de cima para baixo.
  * remetente: em conversa individual do WhatsApp/Instagram, as mensagens à ESQUERDA (balões claros) são do contato do cabeçalho, use o nome_exibido; as da DIREITA (balões verdes ou coloridos) são do titular do aparelho, use "Titular do aparelho". Em grupo, use o nome que aparece acima de cada balão. Em e-mail, o remetente indicado.
  * data: a data como exibida na tela, incluindo separadores como "Hoje", "Ontem" ou "12 de novembro de 2026". Se a mensagem estiver abaixo de um separador de data, use a data desse separador. Se nenhuma data aparecer, use "".
  * hora: o horário exibido junto da mensagem (ex.: "14:32"). Se não aparecer, "".
  * tipo e conteudo: para texto, o texto exato; para áudio, a duração e o que mais estiver visível (ex.: "mensagem de voz de 0:42"); para imagem/vídeo/figurinha, descreva o que se vê; para mensagem apagada, o aviso exibido. Mensagens encaminhadas, respondidas (citação) ou editadas: indique em "observacao" (ex.: "Encaminhada"; "Responde à mensagem: ..."; "Editada"). Indique também os sinais de leitura visíveis (ex.: "dois tiques azuis").
  * Para fotografia ou tela sem mensagens, deixe a lista vazia.
- texto_integral: todo o texto legível da imagem, na ordem de leitura, linha a linha.
- descricao_visual: descrição objetiva dos elementos visuais relevantes (layout, imagens, fotos, ícones, cores). Para fotografia, é a descrição principal da cena.
- narrativa_ata: um ou dois parágrafos em português formal, na terceira pessoa, prontos para a ata notarial, começando por "A imagem reproduz..." (ou "A fotografia mostra..."), dizendo de que aplicativo é a tela, com quem é a conversa (nome e identificador), a descrição da foto de perfil e o período das mensagens. NÃO repita o texto das mensagens na narrativa: elas serão reproduzidas logo depois, uma a uma.`;

// "partes": uma imagem, ou várias quando um print muito comprido foi cortado no navegador.
async function lerImagemComClaude(env, partes) {
  const client = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY, maxRetries: 2 });
  const resp = await client.beta.messages.create({
    model: MODELO_VISAO,
    max_tokens: 16000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    output_config: { effort: "medium", format: { type: "json_schema", schema: LEITURA_SCHEMA } },
    system: LEITURA_SISTEMA,
    messages: [{
      role: "user",
      content: [
        ...partes.map((p) => ({ type: "image", source: { type: "base64", media_type: p.mediaType, data: base64DeBuffer(p.bytes) } })),
        { type: "text", text: partes.length > 1
          ? `As ${partes.length} imagens acima são partes consecutivas de UMA MESMA captura de tela comprida, de cima para baixo, com uma pequena sobreposição entre uma parte e a seguinte. Trate-as como uma única imagem e não repita as mensagens que aparecem na sobreposição. Descreva-a para a ata notarial, seguindo as regras.`
          : "Descreva esta imagem para a ata notarial, seguindo as regras." },
      ],
    }],
  });
  if (resp.stop_reason === "refusal") throw new Error("A IA não conseguiu ler esta imagem. Descreva-a à mão.");
  if (resp.stop_reason === "max_tokens") throw new Error("A imagem tem texto demais para uma leitura só. Recorte-a em partes menores.");
  const bloco = resp.content.find((b) => b.type === "text");
  if (!bloco) throw new Error("A IA não devolveu a leitura.");
  return JSON.parse(bloco.text);
}

// ---------------------------------------------------------------- login por código no e-mail
// Sem login, qualquer pessoa que digitasse o e-mail de outra gastaria o saldo dela.
// Agora: a pessoa pede um código, recebe no e-mail, digita no site e ganha uma
// "chave de sessão" (token) que o navegador guarda. Só quem tem a chave usa o saldo.
const LOGIN_CODIGO_MIN = 10;     // código vale 10 minutos
const LOGIN_TENTATIVAS = 5;      // tentativas erradas antes de exigir novo código
const LOGIN_SESSAO_DIAS = 90;    // sessão vale 90 dias no mesmo navegador

const normEmail = (e) => String(e || "").trim().toLowerCase();
const exigeLogin = (env) => String(env.EXIGIR_LOGIN || "") === "1";

async function sha256Hex(txt) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(txt));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function codigoAleatorio() {
  const n = crypto.getRandomValues(new Uint32Array(1))[0] % 1000000;
  return String(n).padStart(6, "0");
}

function tokenAleatorio() {
  const b = crypto.getRandomValues(new Uint8Array(32));
  return [...b].map((x) => x.toString(16).padStart(2, "0")).join("");
}

// Devolve o e-mail dono da sessão (cabeçalho Authorization: Bearer <token>), ou null.
async function emailDaSessao(request, env) {
  const h = request.headers.get("authorization") || "";
  const token = h.startsWith("Bearer ") ? h.slice(7).trim() : "";
  if (!token) return null;
  const row = await env.DB.prepare(
    "SELECT email FROM sessoes WHERE token_hash = ? AND expira_em > datetime('now')"
  ).bind(await sha256Hex(token)).first();
  return row ? row.email : null;
}

// Decide qual e-mail usar numa rota protegida.
// Com EXIGIR_LOGIN=1: só o e-mail da sessão vale (o e-mail digitado é ignorado).
// Sem EXIGIR_LOGIN (transição): usa a sessão se houver; senão o e-mail informado.
async function emailAutorizado(request, env, emailInformado) {
  const daSessao = await emailDaSessao(request, env);
  if (daSessao) return { email: daSessao };
  if (exigeLogin(env)) return { erro: json({ error: "Entre com o código enviado ao seu e-mail.", login: true }, 401) };
  return { email: emailInformado || null }; // transição: comportamento antigo
}

function emailCodigoHtml(codigo) {
  return `<div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;padding:24px">
    <h2 style="color:${MARCA.cor};margin:0 0 12px">${MARCA.nome}</h2>
    <p>Seu código de acesso é:</p>
    <p style="font-size:32px;letter-spacing:8px;font-weight:bold;color:${MARCA.corEsc}">${codigo}</p>
    <p style="color:#666;font-size:13px">Ele vale por ${LOGIN_CODIGO_MIN} minutos. Se não foi você que pediu, ignore este e-mail.</p>
  </div>`;
}

// ---------------------------------------------------------------- roteador
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const rota = url.pathname;

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });

    try {
      // Lista de pacotes
      if (rota === "/api/pacotes" && request.method === "GET") {
        return json({ pacotes: PACOTES });
      }

      // Status da configuração (sem expor segredos) — para conferir a virada
      // para produção. modo_teste DEVE ser false em produção.
      if (rota === "/api/status" && request.method === "GET") {
        return json({
          modo_teste: String(env.MP_TESTE || "") === "1",
          simulacao_ativa: !!env.ADMIN_TOKEN,
          email_ativo: !!env.RESEND_API_KEY,
          login_exigido: exigeLogin(env),
          pagamento_configurado: !!env.MP_ACCESS_TOKEN,
          leitura_imagem_ativa: !!env.ANTHROPIC_API_KEY,
          minutos_por_imagem: minPorImagem(env),
        });
      }

      // Login 1/2: envia um código de 6 dígitos para o e-mail
      if (rota === "/api/entrar" && request.method === "POST") {
        const { email: bruto } = await request.json();
        const email = normEmail(bruto);
        if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json({ error: "e-mail inválido" }, 400);
        if (!env.RESEND_API_KEY) return json({ error: "envio de e-mail não configurado" }, 503);
        // Limite simples: um código novo por minuto por e-mail
        const ant = await env.DB.prepare(
          "SELECT 1 FROM codigos_login WHERE email = ? AND criado_em > datetime('now','-1 minute')"
        ).bind(email).first();
        if (ant) return json({ error: "Aguarde 1 minuto para pedir outro código." }, 429);
        const codigo = codigoAleatorio();
        await env.DB.prepare(
          `INSERT INTO codigos_login (email, codigo_hash, tentativas, criado_em, expira_em)
           VALUES (?, ?, 0, datetime('now'), datetime('now', ?))
           ON CONFLICT(email) DO UPDATE SET codigo_hash = excluded.codigo_hash, tentativas = 0,
             criado_em = excluded.criado_em, expira_em = excluded.expira_em`
        ).bind(email, await sha256Hex(email + ":" + codigo), `+${LOGIN_CODIGO_MIN} minutes`).run();
        const ok = await enviarEmail(env, { para: email, assunto: `Seu código de acesso: ${codigo}`, html: emailCodigoHtml(codigo) });
        if (!ok) return json({ error: "Não consegui enviar o e-mail. Tente de novo." }, 502);
        return json({ ok: true });
      }

      // Login 2/2: confere o código e devolve a chave de sessão (token)
      if (rota === "/api/confirmar" && request.method === "POST") {
        const { email: bruto, codigo } = await request.json();
        const email = normEmail(bruto);
        const row = await env.DB.prepare(
          "SELECT codigo_hash, tentativas FROM codigos_login WHERE email = ? AND expira_em > datetime('now')"
        ).bind(email).first();
        if (!row || row.tentativas >= LOGIN_TENTATIVAS)
          return json({ error: "Código vencido. Peça um novo." }, 401);
        const confere = row.codigo_hash === await sha256Hex(email + ":" + String(codigo || "").trim());
        if (!confere) {
          await env.DB.prepare("UPDATE codigos_login SET tentativas = tentativas + 1 WHERE email = ?").bind(email).run();
          return json({ error: "Código incorreto." }, 401);
        }
        await env.DB.prepare("DELETE FROM codigos_login WHERE email = ?").bind(email).run();
        // Se o cadastro antigo tiver o e-mail com maiúsculas, a sessão usa a grafia gravada no saldo
        const cad = await env.DB.prepare("SELECT email FROM usuarios WHERE LOWER(email) = ? LIMIT 1").bind(email).first();
        const emailSessao = cad ? cad.email : email;
        const token = tokenAleatorio();
        await env.DB.prepare(
          "INSERT INTO sessoes (token_hash, email, criado_em, expira_em) VALUES (?, ?, datetime('now'), datetime('now', ?))"
        ).bind(await sha256Hex(token), emailSessao, `+${LOGIN_SESSAO_DIAS} days`).run();
        return json({ ok: true, token, email: emailSessao });
      }

      // Sair: apaga a sessão deste navegador
      if (rota === "/api/sair" && request.method === "POST") {
        const h = request.headers.get("authorization") || "";
        if (h.startsWith("Bearer "))
          await env.DB.prepare("DELETE FROM sessoes WHERE token_hash = ?").bind(await sha256Hex(h.slice(7).trim())).run();
        return json({ ok: true });
      }

      // Saldo do usuário (com a validade dos créditos e o plano atual)
      if (rota === "/api/saldo" && request.method === "GET") {
        const aut = await emailAutorizado(request, env, url.searchParams.get("email"));
        if (aut.erro) return aut.erro;
        const email = aut.email;
        if (!email) return json({ error: "informe o email" }, 400);
        const info = await infoSaldo(env, email);
        return json({ email, minutos: info.minutos, expira_em: info.expira_em,
                      plano: info.plano, plano_fim: info.plano_fim });
      }

      // Valida um código de desconto sem revelar os demais (para o preço na tela).
      // Retorna só o desconto do código digitado; nunca lista os códigos existentes.
      if (rota === "/api/validar-cupom" && request.method === "GET") {
        const c = acharCupom(url.searchParams.get("codigo"));
        return json(c ? { valido: true, percentual: Math.round(c.desconto * 100) }
                      : { valido: false, percentual: 0 });
      }

      // Comprar créditos. Aceita: pacote, cns, promo, periodo (mensal|anual),
      // metodo (pix|boleto) e, para boleto, o objeto pagador com endereço.
      if (rota === "/api/comprar" && request.method === "POST") {
        const { email, pacote, cns, promo, periodo, metodo, pagador } = await request.json();
        const p = PACOTES[pacote];
        if (!email || !p) return json({ error: "email ou pacote inválido" }, 400);
        // Cálculo do valor SEMPRE no servidor (nunca confie no preço do navegador)
        const cob = calcularCobranca(pacote, { promo, periodo });
        const notificationUrl = `${url.origin}/api/webhook`;

        let pg, extra = {};
        if (metodo === "boleto") {
          const d = String(pagador?.doc || "").replace(/\D/g, "");
          if (!pagador?.nome || !pagador?.sobrenome || d.length < 11 ||
              !pagador?.cep || !pagador?.rua || !pagador?.bairro || !pagador?.cidade || !pagador?.uf) {
            return json({ error: "Para boleto, preencha nome, sobrenome, CPF/CNPJ e o endereço completo." }, 400);
          }
          pg = await criarPagamentoBoleto(env, { email, pacote, valor: cob.valor, notificationUrl, pagador });
          extra = {
            boleto_url: pg.transaction_details?.external_resource_url || null,
            linha_digitavel: pg.barcode?.content || pg.transaction_details?.digitable_line || null,
          };
        } else {
          pg = await criarPagamentoPix(env, { email, pacote, valor: cob.valor, notificationUrl });
          const tx = pg.point_of_interaction?.transaction_data || {};
          extra = { copia_cola: tx.qr_code, qr_code_base64: tx.qr_code_base64 };
        }

        await env.DB.prepare(
          `INSERT INTO compras (payment_id, email, pacote, minutos, valor, status, periodo, cns, cupom, associacao, criado_em)
           VALUES (?, ?, ?, ?, ?, 'pendente', ?, ?, ?, ?, datetime('now'))`
        ).bind(String(pg.id), email, pacote, p.minutos, cob.valor, cob.periodo,
               cnsNormalizado(cns) || null, cob.cupom, cob.associacao).run();
        return json({
          payment_id: pg.id,
          metodo: metodo === "boleto" ? "boleto" : "pix",
          minutos: p.minutos,
          valor: cob.valor,
          periodo: cob.periodo,
          desconto: cob.desconto,
          percentual: cob.percentual,
          ...extra,
        });
      }

      // Webhook do Mercado Pago -> credita quando aprovado
      if (rota === "/api/webhook" && request.method === "POST") {
        let paymentId = url.searchParams.get("data.id") || url.searchParams.get("id");
        try {
          const corpo = await request.json();
          paymentId = paymentId || corpo?.data?.id || corpo?.id;
        } catch (_) {}
        if (!paymentId) return json({ ok: true });
        const pg = await consultarPagamento(env, paymentId);
        if ((pg.status || "") === "approved") {
          await confirmarCompra(env, paymentId);
        }
        return json({ ok: true });
      }

      // Status de um pagamento — o site consulta em intervalos para fechar a tela
      // do Pix sozinho quando o pagamento é aprovado. Confirmação ativa: se o
      // Mercado Pago já aprovou, credita na hora (não depende só do webhook).
      if (rota === "/api/pagamento" && request.method === "GET") {
        const paymentId = url.searchParams.get("payment_id");
        if (!paymentId) return json({ error: "informe o payment_id" }, 400);
        let compra = await env.DB.prepare("SELECT * FROM compras WHERE payment_id = ?")
          .bind(String(paymentId)).first();
        if (!compra) return json({ status: "desconhecido" }, 404);
        if (compra.status !== "paga") {
          try {
            const pg = await consultarPagamento(env, paymentId);
            if ((pg.status || "") === "approved") {
              await confirmarCompra(env, paymentId);
              compra = { ...compra, status: "paga" };
            }
          } catch (e) { /* mantém pendente se a consulta falhar */ }
        }
        return json({
          status: compra.status === "paga" ? "paga" : "pendente",
          saldo: await saldoDe(env, compra.email),
          minutos: compra.minutos,
        });
      }

      // Simular aprovação (APENAS TESTE) — roda o mesmo caminho do webhook
      // (credita + e-mail) para provar o fluxo sem depender do Pix de sandbox.
      // Protegido por ADMIN_TOKEN: só funciona se o segredo estiver configurado
      // e for enviado no cabeçalho. Não faça isso em produção.
      if (rota === "/api/simular-pagamento" && request.method === "POST") {
        const token = request.headers.get("x-admin-token") || "";
        if (!env.ADMIN_TOKEN || token !== env.ADMIN_TOKEN)
          return json({ error: "não autorizado" }, 401);
        const { payment_id } = await request.json();
        if (!payment_id) return json({ error: "informe o payment_id" }, 400);
        const r = await confirmarCompra(env, payment_id);
        return json({ ok: true, ...r });
      }

      // Transcrever (Transkriptor) e descontar minutos
      // Ata de prints e fotos: lê UMA imagem com o Claude e cobra MIN_POR_IMAGEM do saldo
      if (rota === "/api/ler-imagem" && request.method === "POST") {
        if (!env.ANTHROPIC_API_KEY)
          return json({ error: "A leitura de imagens ainda não foi ativada no servidor." }, 503);
        const fd = await request.formData();
        const aut = await emailAutorizado(request, env, fd.get("email"));
        if (aut.erro) return aut.erro;
        const email = aut.email;
        if (!email) return json({ error: "informe o email" }, 400);
        const arqs = fd.getAll("imagem").filter((f) => f && typeof f !== "string");
        if (!arqs.length) return json({ error: "envie a imagem" }, 400);
        if (arqs.length > IMG_MAX_PARTES) return json({ error: "Imagem comprida demais. Recorte-a em partes menores." }, 413);
        for (const f of arqs) {
          if (!IMG_TIPOS.includes(f.type)) return json({ error: "Formato de imagem não aceito. Use JPG, PNG ou WEBP." }, 415);
          if (f.size > IMG_MAX_BYTES) return json({ error: "Imagem grande demais (máx. 3,5 MB)." }, 413);
        }
        const custo = minPorImagem(env);
        if (custo > 0 && (await saldoDe(env, email)) < custo)
          return json({ error: "Sem saldo de minutos. Compre um pacote para continuar." }, 402);

        let leitura;
        try {
          const partes = [];
          for (const f of arqs) partes.push({ bytes: await f.arrayBuffer(), mediaType: f.type });
          leitura = await lerImagemComClaude(env, partes);
        } catch (e) {
          // falha na leitura não é cobrada
          return json({ error: e instanceof Anthropic.APIError ? "O serviço de leitura de imagens está indisponível agora. Tente de novo em instantes." : (e.message || "Falha ao ler a imagem.") }, 502);
        }
        if (custo > 0) await debitar(env, email, custo);
        return json({ leitura, minutos_usados: custo, saldo: await saldoDe(env, email) });
      }

      if (rota === "/api/transcrever" && request.method === "POST") {
        const ct = request.headers.get("content-type") || "";
        let email, comTempo = true, idioma = "pt-BR", servico = "Standard";
        let arquivoBlob = null, arquivoNome = null, link = null, melhorar = false;

        if (ct.includes("multipart/form-data")) {
          const fd = await request.formData();
          email = fd.get("email");
          link = fd.get("url") || null;
          comTempo = String(fd.get("timestamps") ?? "true") === "true";
          melhorar = String(fd.get("melhorar") ?? "false") === "true";
          idioma = fd.get("idioma") || "pt-BR";
          servico = (fd.get("servico") === "Legenda") ? "Subtitle" : "Standard";
          const f = fd.get("arquivo");
          if (f && typeof f !== "string") { arquivoBlob = f; arquivoNome = f.name || "audio"; }
        } else {
          const b = await request.json();
          email = b.email; link = b.url || null;
          comTempo = b.timestamps ?? true;
          melhorar = b.melhorar === true || b.melhorar === "true";
          idioma = b.idioma || "pt-BR";
          servico = (b.servico === "Legenda") ? "Subtitle" : "Standard";
        }

        const aut = await emailAutorizado(request, env, email);
        if (aut.erro) return aut.erro;
        email = aut.email;
        if (!email) return json({ error: "informe o email" }, 400);
        if (!arquivoBlob && !link) return json({ error: "envie um arquivo ou uma URL" }, 400);
        if ((await saldoDe(env, email)) <= 0)
          return json({ error: "Sem saldo de minutos. Compre um pacote para continuar." }, 402);

        // Melhoria OPCIONAL do áudio (só para arquivo enviado; link/URL não passa pelo Auphonic).
        // Se der certo, cobra em DOBRO; se falhar, usa o áudio original e cobra simples.
        let fatorCobranca = 1;
        let melhorado = false;
        let audioMelhoradoUuid = null;
        let blobParaTranscrever = arquivoBlob;
        if (melhorar && arquivoBlob) {
          try {
            const enh = await auphonicMelhorar(env, arquivoBlob, arquivoNome);
            blobParaTranscrever = enh.blob;
            audioMelhoradoUuid = enh.uuid;
            fatorCobranca = 2;
            melhorado = true;
          } catch (e) {
            console.error("Melhoria de áudio falhou:", e && e.message);
            // Plano B: transcreve o original e cobra simples — o cliente não paga pela falha.
            blobParaTranscrever = arquivoBlob;
            fatorCobranca = 1;
            melhorado = false;
          }
        }

        const { content, orderId } = await tkTranscrever(env, {
          arquivoBlob: blobParaTranscrever, arquivoNome, url: link, language: idioma, service: servico,
        });
        const texto = formatar(content, comTempo);
        const usados = minutosDoConteudo(content);
        const cobrar = usados * fatorCobranca; // melhoria = conta em dobro
        await debitar(env, email, cobrar);
        // Registra para exclusão automática em 24h
        await env.DB.prepare(
          "INSERT OR REPLACE INTO transcricoes (order_id, email, criado_em) VALUES (?, ?, datetime('now'))"
        ).bind(String(orderId), email).run();
        return json({
          transcricao: texto, minutos_usados: cobrar, minutos_audio: usados,
          melhorado: melhorado, melhoria_solicitada: melhorar,
          audio_melhorado_uuid: audioMelhoradoUuid,
          saldo: await saldoDe(env, email), order_id: orderId,
        });
      }

      // Baixar o áudio MELHORADO (proxy seguro do Auphonic — a chave nunca vai ao cliente).
      if (rota === "/api/audio-melhorado" && request.method === "GET") {
        const uuid = url.searchParams.get("uuid");
        if (!uuid) return json({ error: "informe o uuid" }, 400);
        const key = env.AUPHONIC_API_KEY;
        if (!key) return json({ error: "Auphonic não configurado" }, 500);
        const auth = { "Authorization": "bearer " + key };
        const st = await fetch("https://auphonic.com/api/production/" + uuid + ".json", { headers: auth });
        const sj = await st.json().catch(() => ({}));
        const saidas = (sj && sj.data && sj.data.output_files) || [];
        const mp3 = saidas.find((o) => String(o.format || "").toLowerCase().includes("mp3")) || saidas[0];
        if (!mp3 || !mp3.download_url)
          return json({ error: "Áudio melhorado indisponível (pode ter expirado no Auphonic)." }, 404);
        const dl = await fetch(mp3.download_url, { headers: auth });
        if (!dl.ok) return json({ error: "Falha ao obter o áudio melhorado." }, 502);
        const nomeArq = String(mp3.filename || "audio-melhorado.mp3").replace(/[^a-zA-Z0-9._-]/g, "_");
        return new Response(dl.body, {
          status: 200,
          headers: {
            "Content-Type": "audio/mpeg",
            "Content-Disposition": 'attachment; filename="' + nomeArq + '"',
            ...CORS,
          },
        });
      }

      // Apagar um arquivo agora (usuário) — remove do Transkriptor e do registro
      if (rota === "/api/apagar" && request.method === "POST") {
        const { order_id } = await request.json();
        if (!order_id) return json({ error: "informe o order_id" }, 400);
        // Só o dono apaga (quando houver sessão ou o login for exigido)
        const dono = await emailDaSessao(request, env);
        if (dono || exigeLogin(env)) {
          const reg = await env.DB.prepare("SELECT email FROM transcricoes WHERE order_id = ?").bind(String(order_id)).first();
          if (!dono || (reg && normEmail(reg.email) !== normEmail(dono))) return json({ error: "não autorizado" }, 403);
        }
        try { await tkDeletar(env, order_id); } catch (e) { /* segue mesmo se já sumiu */ }
        await env.DB.prepare("DELETE FROM transcricoes WHERE order_id = ?")
          .bind(String(order_id)).run();
        return json({ ok: true });
      }

      return json({ error: "rota não encontrada" }, 404);
    } catch (e) {
      return json({ error: String(e.message || e) }, 500);
    }
  },

  // Tarefa agendada (cron): apaga arquivos com mais de 24 horas
  async scheduled(event, env, ctx) {
    const antigos = await env.DB.prepare(
      "SELECT order_id FROM transcricoes WHERE criado_em < datetime('now','-24 hours')"
    ).all();
    for (const row of (antigos.results || [])) {
      try { await tkDeletar(env, row.order_id); } catch (e) { /* ignora */ }
      await env.DB.prepare("DELETE FROM transcricoes WHERE order_id = ?")
        .bind(row.order_id).run();
    }
    // Limpa códigos e sessões vencidos
    await env.DB.prepare("DELETE FROM codigos_login WHERE expira_em < datetime('now')").run();
    await env.DB.prepare("DELETE FROM sessoes WHERE expira_em < datetime('now')").run();
    // Planos anuais: repõe a cota dos ciclos vencidos (sem acumular) e encerra os que já fecharam 12 meses
    await env.DB.prepare(
      `UPDATE usuarios SET minutos = plano_minutos, expira_em = datetime('now','+30 days')
        WHERE plano IS NOT NULL AND plano_fim > datetime('now')
          AND (expira_em IS NULL OR expira_em < datetime('now'))`
    ).run();
    await env.DB.prepare(
      `UPDATE usuarios SET plano = NULL, plano_minutos = NULL, plano_fim = NULL
        WHERE plano IS NOT NULL AND plano_fim < datetime('now')`
    ).run();
    // Zera os créditos vencidos (validade de 30 dias) — planos anuais ativos já foram repostos acima
    await env.DB.prepare(
      "UPDATE usuarios SET minutos = 0 WHERE expira_em IS NOT NULL AND expira_em < datetime('now') AND minutos > 0"
    ).run();
  },
};
