/**
 * Ata de página da internet / vídeo de rede social por link
 * ----------------------------------------------------------------------------
 * capturarLink(env, url)
 *   1) Baixa a página direto do servidor (sem navegador): guarda o código HTML
 *      exatamente como chegou, o status HTTP, os cabeçalhos e o hash SHA-256.
 *   2) Abre a página num navegador de verdade (Cloudflare Browser Rendering,
 *      binding BROWSER) e tira a FOTO DA PÁGINA INTEIRA (JPEG), o texto visível
 *      e os endereços de vídeo que a página carregou.
 *      Sem o binding BROWSER, a captura sai só com o código e o texto do HTML.
 *   3) Diz se há vídeo e como transcrever:
 *        - YouTube / Google Drive / Dropbox / OneDrive -> pelo link (Transkriptor)
 *        - arquivo de vídeo direto achado na página   -> baixar (rota /api/baixar-video)
 *        - nenhum                                     -> o escrevente envia o arquivo
 *
 * A data e a hora da captura vêm do relógio do servidor (não do computador do
 * usuário), e o hash de cada peça é calculado aqui, antes de sair do servidor.
 */
import puppeteer from "@cloudflare/puppeteer";

const UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36";
const MAX_HTML = 5 * 1024 * 1024;     // guarda até 5 MB do código da página
const MAX_TEXTO = 80000;              // caracteres do texto visível
const MAX_ALTURA = 12000;             // altura máxima da foto da página (px)
export const MAX_VIDEO = 300 * 1024 * 1024; // vídeo baixado pelo servidor: até 300 MB

// Sites que o Transkriptor transcreve direto pelo link
const PLATAFORMA_LINK = [
  [/(^|\.)youtube\.com$|(^|\.)youtu\.be$/i, "YouTube"],
  [/(^|\.)drive\.google\.com$/i, "Google Drive"],
  [/(^|\.)dropbox\.com$/i, "Dropbox"],
  [/(^|\.)onedrive\.live\.com$|(^|\.)1drv\.ms$|sharepoint\.com$/i, "OneDrive"],
];
const PLATAFORMAS = [
  [/(^|\.)instagram\.com$/i, "Instagram"], [/(^|\.)tiktok\.com$/i, "TikTok"],
  [/(^|\.)facebook\.com$|(^|\.)fb\.watch$/i, "Facebook"], [/(^|\.)(x|twitter)\.com$/i, "X (Twitter)"],
  [/(^|\.)kwai\.com$/i, "Kwai"], [/(^|\.)vimeo\.com$/i, "Vimeo"], [/(^|\.)linkedin\.com$/i, "LinkedIn"],
  [/(^|\.)threads\.(net|com)$/i, "Threads"], ...PLATAFORMA_LINK,
];

async function sha256Bytes(buf) {
  const h = await crypto.subtle.digest("SHA-256", buf);
  return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function base64(buf) {
  const u = new Uint8Array(buf); let s = "";
  for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
  return btoa(s);
}

// Só endereços públicos da internet (nada de rede interna)
export function validarUrl(bruta) {
  let u;
  try { u = new URL(String(bruta || "").trim()); } catch { return null; }
  if (!["http:", "https:"].includes(u.protocol)) return null;
  const h = u.hostname.toLowerCase();
  if (!h.includes(".") || h === "localhost" || h.endsWith(".local") || h.endsWith(".internal")) return null;
  if (/^\d+\.\d+\.\d+\.\d+$/.test(h)) {
    const [a, b] = h.split(".").map(Number);
    if (a === 10 || a === 127 || a === 0 || (a === 169 && b === 254) || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168) || a >= 224) return null;
  }
  if (h.startsWith("[")) return null; // IPv6 literal
  u.hash = "";
  return u;
}

// Endereço da versão "incorporável" da postagem (onde o vídeo aparece sem login)
function urlEmbed(bruta) {
  let u; try { u = new URL(bruta); } catch { return null; }
  const h = u.hostname.toLowerCase();
  let m;
  if (/(^|\.)instagram\.com$/.test(h) && (m = u.pathname.match(/^\/(?:[\w.]+\/)?(p|reel|reels|tv)\/([\w-]+)/)))
    return `https://www.instagram.com/${m[1] === "reels" ? "reel" : m[1]}/${m[2]}/embed/`;
  if (/(^|\.)tiktok\.com$/.test(h) && (m = u.pathname.match(/\/video\/(\d+)/)))
    return `https://www.tiktok.com/embed/v2/${m[1]}`;
  if (/(^|\.)facebook\.com$/.test(h) && /\/(videos|reel|watch)/.test(u.pathname + u.search))
    return `https://www.facebook.com/plugins/video.php?href=${encodeURIComponent(u.href)}&show_text=false`;
  return null;
}

function plataformaDe(host) {
  for (const [re, nome] of PLATAFORMAS) if (re.test(host)) return nome;
  return null;
}
function transcrevePorLink(host) { return PLATAFORMA_LINK.some(([re]) => re.test(host)); }

// Lê <meta> e <title> do HTML sem navegador
function metadados(html) {
  const meta = {};
  const re = /<meta\s+[^>]*>/gi; let m;
  while ((m = re.exec(html))) {
    const tag = m[0];
    const k = (tag.match(/(?:property|name|itemprop)\s*=\s*["']([^"']+)["']/i) || [])[1];
    const v = (tag.match(/content\s*=\s*["']([^"']*)["']/i) || [])[1];
    if (k && v != null && !(k.toLowerCase() in meta)) meta[k.toLowerCase()] = decodificar(v);
  }
  const t = (html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1];
  return { meta, titulo: t ? decodificar(t.replace(/\s+/g, " ").trim()) : "" };
}
function decodificar(s) {
  return String(s).replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#0?39;|&apos;/g, "'")
    .replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)));
}
function textoDoHtml(html) {
  return decodificar(html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<noscript[\s\S]*?<\/noscript>/gi, " ")
    .replace(/<(br|\/p|\/div|\/li|\/h\d|\/tr)[^>]*>/gi, "\n").replace(/<[^>]+>/g, " "))
    .replace(/[ \t ]+/g, " ").replace(/\n\s*\n+/g, "\n\n").trim();
}

// 1) Download direto (o "original" da página, com hash)
async function baixarDireto(alvo) {
  const r = await fetch(alvo.href, {
    redirect: "follow",
    headers: { "User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8", "Accept-Language": "pt-BR,pt;q=0.9" },
  });
  const tipo = r.headers.get("content-type") || "";
  const cab = {};
  for (const k of ["content-type", "content-length", "date", "last-modified", "server", "etag"]) {
    const v = r.headers.get(k); if (v) cab[k] = v;
  }
  let bytes = null, html = "";
  if (/text|html|xml|json/i.test(tipo) || !tipo) {
    const buf = await r.arrayBuffer();
    bytes = buf.byteLength > MAX_HTML ? buf.slice(0, MAX_HTML) : buf;
    html = new TextDecoder("utf-8", { fatal: false }).decode(bytes);
  } else {
    try { r.body && r.body.cancel(); } catch { /* nada */ }
  }
  return {
    status: r.status, url_final: r.url || alvo.href, cabecalhos: cab, tipo,
    html, bytesBuf: bytes, html_bytes: bytes ? bytes.byteLength : 0, html_sha256: bytes ? await sha256Bytes(bytes) : "",
    truncado: !!bytes && bytes.byteLength >= MAX_HTML,
  };
}

// 2) Navegador de verdade: foto da página inteira + texto visível + vídeos carregados
async function abrirNoNavegador(env, alvo) {
  const browser = await puppeteer.launch(env.BROWSER);
  try {
    const page = await browser.newPage();
    await page.setUserAgent(UA);
    await page.setExtraHTTPHeaders({ "Accept-Language": "pt-BR,pt;q=0.9" });
    await page.setViewport({ width: 1280, height: 900, deviceScaleFactor: 1 });
    const videos = new Set();
    page.on("response", (resp) => {
      try {
        const ct = (resp.headers()["content-type"] || "").toLowerCase();
        const u = resp.url();
        if (/^https?:/.test(u) && (ct.startsWith("video/") || /\.(mp4|webm|mov|m4v)(\?|$)/i.test(u))) videos.add(u);
      } catch { /* nada */ }
    });
    let status = null;
    try {
      const resp = await page.goto(alvo.href, { waitUntil: "networkidle2", timeout: 25000 });
      status = resp ? resp.status() : null;
    } catch (e) { /* página pesada: segue com o que carregou */ }
    // rola até o fim para carregar imagens "preguiçosas" e volta ao topo
    try {
      await page.evaluate(async (max) => {
        for (let y = 0; y < Math.min(document.body.scrollHeight, max); y += 800) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); }
        window.scrollTo(0, 0);
      }, MAX_ALTURA);
      await new Promise((r) => setTimeout(r, 800));
    } catch { /* nada */ }
    if (/^chrome-error:|^about:blank/.test(page.url())) throw new Error("o navegador não conseguiu abrir a página");
    const info = await page.evaluate((maxTxt) => {
      const vids = [...document.querySelectorAll("video, video source")]
        .map((v) => v.currentSrc || v.src || "").filter((s) => /^https?:/.test(s));
      const pv = [...document.querySelectorAll("video[poster]")].find((v) => (v.getAttribute("poster") || "").trim());
      const poster = pv ? pv.poster : "";
      return {
        titulo: document.title || "", url: location.href,
        texto: (document.body ? document.body.innerText : "").slice(0, maxTxt),
        altura: Math.max(document.body ? document.body.scrollHeight : 0, document.documentElement.scrollHeight),
        vids, poster, temVideo: !!document.querySelector("video, iframe[src*='youtube'], iframe[src*='vimeo']"),
      };
    }, MAX_TEXTO);
    const altura = Math.min(Math.max(info.altura || 900, 900), MAX_ALTURA);
    const img = await page.screenshot({ type: "jpeg", quality: 72, clip: { x: 0, y: 0, width: 1280, height: altura }, captureBeyondViewport: true });
    for (const v of info.vids) videos.add(v);
    // Redes sociais costumam esconder o vídeo de quem não está logado; a versão
    // "incorporável" (embed) da postagem quase sempre mostra o vídeo.
    const emb = urlEmbed(info.url || alvo.href);
    if (!videos.size && emb) {
      try {
        const p2 = await browser.newPage();
        await p2.setUserAgent(UA);
        p2.on("response", (resp) => {
          try {
            const ct = (resp.headers()["content-type"] || "").toLowerCase(), u = resp.url();
            if (/^https?:/.test(u) && (ct.startsWith("video/") || /\.(mp4|webm|mov|m4v)(\?|$)/i.test(u))) videos.add(u);
          } catch { /* nada */ }
        });
        await p2.goto(emb, { waitUntil: "networkidle2", timeout: 15000 }).catch(() => {});
        try { await p2.evaluate(() => { const v = document.querySelector("video"); if (v) { v.muted = true; v.play().catch(() => {}); } }); } catch { /* nada */ }
        await new Promise((r) => setTimeout(r, 1500));
        const vs = await p2.evaluate(() => [...document.querySelectorAll("video, video source")]
          .map((v) => v.currentSrc || v.src || "").filter((s) => /^https?:/.test(s))).catch(() => []);
        for (const v of vs) videos.add(v);
        await p2.close();
      } catch { /* segue sem o embed */ }
    }
    return {
      status, titulo: info.titulo, url_final: info.url, texto: info.texto,
      imagem: img, largura: 1280, altura, cortada: (info.altura || 0) > MAX_ALTURA,
      videos: [...videos], tem_video: info.temVideo || videos.size > 0, poster: info.poster,
    };
  } finally {
    try { await browser.close(); } catch { /* nada */ }
  }
}

export async function capturarLink(env, alvo) {
  const capturado_em = new Date().toISOString();
  let direto = null, erroDireto = null;
  try { direto = await baixarDireto(alvo); } catch (e) { erroDireto = String(e.message || e); }

  let nav = null, erroNav = null;
  if (env.BROWSER) {
    try { nav = await abrirNoNavegador(env, alvo); } catch (e) { erroNav = String(e.message || e); }
  } else erroNav = "navegador de captura não configurado";

  if (!direto && !nav) throw new Error("Não foi possível abrir o endereço. Confira o link e tente de novo. (" + (erroDireto || erroNav) + ")");

  const { meta, titulo } = metadados(direto ? direto.html : "");
  const urlFinal = (nav && nav.url_final) || (direto && direto.url_final) || alvo.href;
  const host = new URL(urlFinal).hostname;
  const hostInf = alvo.hostname;

  // vídeos: meta tags + o que o navegador viu
  const candidatos = [];
  for (const k of ["og:video:secure_url", "og:video:url", "og:video", "twitter:player:stream"]) if (meta[k]) candidatos.push(meta[k]);
  if (nav) candidatos.push(...nav.videos);
  const videoUrls = [...new Set(candidatos.filter((u) => /^https?:/.test(u) && !/\.m3u8|\.mpd/i.test(u)))]
    .filter((u) => !/youtube\.com\/embed|player\.vimeo/i.test(u)).slice(0, 5);
  const porLink = transcrevePorLink(hostInf) || transcrevePorLink(host);
  const plataforma = plataformaDe(hostInf) || plataformaDe(host);
  const temVideo = porLink && /youtu|watch|shorts|\/file\/|dropbox|1drv|onedrive/i.test(urlFinal)
    || videoUrls.length > 0 || !!(nav && nav.tem_video) || /video/i.test(meta["og:type"] || "");

  let imagem = null;
  if (nav && nav.imagem) {
    const buf = nav.imagem.buffer ? nav.imagem.buffer.slice(nav.imagem.byteOffset, nav.imagem.byteOffset + nav.imagem.byteLength) : nav.imagem;
    imagem = { base64: base64(buf), sha256: await sha256Bytes(buf), bytes: buf.byteLength,
      largura: nav.largura, altura: nav.altura, cortada: nav.cortada, tipo: "image/jpeg" };
  }
  const texto = ((nav && nav.texto) || (direto ? textoDoHtml(direto.html) : "")).slice(0, MAX_TEXTO);

  return {
    capturado_em,
    url_informada: alvo.href,
    url_final: urlFinal,
    status_http: (direto && direto.status) || (nav && nav.status) || null,
    cabecalhos: direto ? direto.cabecalhos : {},
    titulo: (nav && nav.titulo) || meta["og:title"] || titulo || "",
    descricao: meta["og:description"] || meta["description"] || "",
    autor: meta["author"] || meta["article:author"] || meta["og:site_name"] || "",
    publicado_em: meta["article:published_time"] || meta["datepublished"] || meta["og:updated_time"] || "",
    plataforma,
    texto, texto_sha256: texto ? await sha256Bytes(new TextEncoder().encode(texto)) : "",
    // código-fonte exatamente como chegou (bytes em base64, para o hash bater com o arquivo salvo)
    html_base64: direto && direto.bytesBuf ? base64(direto.bytesBuf) : "", html_sha256: direto ? direto.html_sha256 : "",
    html_bytes: direto ? direto.html_bytes : 0, html_truncado: direto ? direto.truncado : false,
    imagem,
    navegador: !!nav, aviso_navegador: nav ? null : erroNav,
    video: {
      tem: !!temVideo,
      transcrever_por_link: porLink && !!temVideo,
      urls: videoUrls,
      poster: (nav && nav.poster) || meta["og:image"] || "",
    },
  };
}

// Baixa um arquivo de vídeo (para o escrevente guardar, calcular o hash e transcrever)
export async function baixarVideo(alvo, referer) {
  const r = await fetch(alvo.href, {
    redirect: "follow",
    headers: { "User-Agent": UA, "Accept": "video/*,*/*;q=0.8", ...(referer ? { "Referer": referer } : {}) },
  });
  if (!r.ok) throw new Error("O site não liberou o vídeo (HTTP " + r.status + ").");
  const tipo = (r.headers.get("content-type") || "").toLowerCase();
  if (!(tipo.startsWith("video/") || tipo.startsWith("audio/") || tipo.includes("octet-stream") || tipo.includes("mp4")))
    throw new Error("O endereço não é um arquivo de vídeo (" + (tipo || "tipo desconhecido") + ").");
  const tam = +r.headers.get("content-length") || 0;
  if (tam > MAX_VIDEO) throw new Error("Vídeo grande demais para baixar por aqui (" + Math.round(tam / 1048576) + " MB).");
  return { body: r.body, tipo: tipo || "video/mp4", tamanho: tam };
}
