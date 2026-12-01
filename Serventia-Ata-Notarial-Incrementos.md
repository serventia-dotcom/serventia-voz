# Serventia — Atas Notariais de Conteúdo Digital

**Plano de Incrementos do sistema Serventia Áudio e Vídeo**
Versão 1.0 — 08/08/2026 · Autor do projeto: SERVENTIA.AI (Professor Gilberto Netto)

> Complementa os documentos `Serventia-Audio-Video-Arquitetura.md` e
> `Serventia-Audio-Video-Privacidade.md`. Este documento é planejamento — descreve
> o **salto de produto**: de um transcritor de áudio para um **assistente de lavratura
> de atas notariais de conteúdo digital**.

---

## 0. O que muda (a virada do produto)

Até aqui o sistema fazia uma coisa: recebia um áudio/vídeo e devolvia a transcrição.

A partir de agora ele passa a **auxiliar o tabelião a lavrar a ata notarial de
conteúdo digital** — o ato em que o notário narra fielmente o que constatou numa
rede social, site ou mensagem, e o registra como prova. A transcrição continua
sendo o coração, mas vira **um pilar entre quatro**.

A esteira completa de uma ata passa a ser:

```
[1] CAPTAR o conteúdo (link ou arquivo) — vídeo, imagem, print
        ▼
[2] EXTRAIR o que ele contém:
      • áudio → transcrição (com locutor e tempo)
      • texto na imagem → OCR
      • cena da imagem/vídeo → descrição por IA
        ▼
[3] LACRAR: hash de integridade + URL + data/hora do acesso + metadados
        ▼
[4] REDIGIR: rascunho da ata no padrão cartorário (DOCX/PDF)
        ▼
[5] GUARDAR: arquivos + hash por protocolo (Cloudflare R2)
```

---

## 1. Os quatro incrementos aprovados

| # | Incremento | O que entrega | Onde roda | Esforço | Risco |
|---|---|---|---|---|---|
| **A** | OCR + descrição de imagens estáticas | Texto que aparece na imagem + narração do que a imagem mostra | **Cloudflare (na sua stack)** | Baixo | Baixo |
| **B** | Transcrição de vídeo de redes sociais | Áudio de Reels/TikTok/Facebook virando texto | Serviço de mídia à parte | Médio-alto | Médio (ToS das redes) |
| **C** | Integridade: hash + metadados | Prova de que o arquivo não foi alterado, com data/hora e URL | Worker (na sua stack) | Baixo | Baixo |
| **D** | Gerador de minuta da ata | Rascunho da ata em DOCX/PDF juntando tudo | Worker + gerador de documento | Médio | Baixo |

A boa notícia: **A, C e boa parte de D ficam dentro da sua infraestrutura** e são de
baixo custo/risco. O único ponto que exige uma peça nova e uma decisão de fornecedor
é o **B** (vídeo de rede social), já detalhado abaixo.

---

## 2. Detalhe de cada pilar

### Pilar A — OCR + descrição de imagens estáticas 🟢

Duas capacidades diferentes, que muitas vezes o usuário confunde:

- **OCR** (reconhecimento de texto): lê o **texto escrito** dentro da imagem — print
  de conversa, story com legenda, cartaz, comentário, recibo. Devolve o texto.
- **Descrição por IA** (visão): quando a imagem **não é texto**, a IA descreve a cena
  — "fotografia mostra uma pessoa de camisa vermelha em frente a um portão, segurando
  um cartaz". Serve de apoio para a *narração fiel*.

**Como encaixa na sua stack (privacidade):**

- A **descrição por IA** roda no **Cloudflare Workers AI** (modelo de visão). Fica na
  sua conta, **não vai para os EUA e não treina modelo** — é o Nível 2 do seu
  documento de privacidade. Ideal para dado de serventia.
- O **OCR** pode rodar com um motor livre e gratuito (Tesseract) dentro do mesmo
  serviço de mídia do Pilar B, ou também por modelo de visão da Cloudflare. Para
  texto denso, o motor dedicado costuma ser mais fiel.

**Entrada:** por enquanto, imagem **enviada** pelo usuário (upload) — não depende de
baixar nada de rede social, então sai rápido e sem o risco do Pilar B.

**Custo:** praticamente nulo (Tesseract é grátis; o Workers AI tem franquia e preço
muito baixo por imagem).

### Pilar B — Transcrição de vídeo de redes sociais 🟠

Recapitulando a análise que já fizemos: o endpoint de URL do Transkriptor só entende
**YouTube, Drive e Dropbox** — **não** abre link de Instagram/Reels, TikTok ou
Facebook. E o `yt-dlp` (que baixa desses sites) **não roda dentro do Cloudflare
Worker**. Logo, é preciso uma **peça nova**: um pequeno serviço de mídia.

Dois caminhos (decisão ainda em aberto):

| | Caminho 1 — Baixador próprio | Caminho 2 — API pronta |
|---|---|---|
| Como | Serviço com `yt-dlp`+`ffmpeg` extrai o áudio e manda ao Transkriptor | API externa recebe o link e devolve o texto |
| Qualidade | **Igual à de hoje** (locutor, tempo, Auphonic) | Menor/variável (legenda da rede) |
| Custo do "baixar" | ~R$0 (cabe na franquia do plano) | US$5–47/mês por volume |
| Esforço/manutenção | Maior (manter quando as redes mudam) | Menor (fornecedor cuida) |

> **Meio-termo recomendado:** usar um serviço pronto só para *extrair o áudio* do
> link, e mandar esse áudio ao **seu Transkriptor de sempre** — mantém locutor,
> tempo, Auphonic e a cobrança por minutos, sem manter o `yt-dlp` você mesma.

**Sinergia importante:** esse "serviço de mídia" que o Pilar B exige é o **mesmo**
que faz a extração de quadros do vídeo (para a descrição por IA), o OCR e o cálculo
do hash. Ou seja, montar essa peça uma vez **destrava vários pilares de uma vez**.

**Avisos que valem para qualquer caminho:** só funciona com **conteúdo público**;
baixar dessas redes é **zona cinzenta nos termos de uso** delas; a responsabilidade
pelo conteúdo transcrito é do usuário final.

### Pilar C — Integridade e fé pública 🟢

É o que transforma "um texto" em **prova**. Ao captar o conteúdo, o sistema registra
automaticamente:

- **Hash SHA-256** do arquivo captado (vídeo/imagem) — impressão digital única. Se um
  bit mudar, o hash muda. A ata pode então **atestar que aquele arquivo é exatamente
  aquele**, sem alteração.
- **URL / endereço** acessado.
- **Data e hora do acesso**, com fuso (America/Sao_Paulo).
- **Metadados visíveis**: perfil/autor, data da publicação, legenda, número de
  curtidas/comentários no momento do acesso.
- **(Opcional)** carimbo de tempo confiável, se quiser reforço adicional.

**Onde roda:** pura lógica dentro do Worker — **custo ~zero, na sua stack**. É de
longe o melhor retorno por esforço, e é o detalhe que dá robustez probatória à ata.

### Pilar D — Gerador de minuta da ata notarial 🟡

O que fecha o ciclo. Junta tudo — metadados + transcrição + OCR + descrição + hash —
e monta um **rascunho da ata no padrão cartorário**, com a estrutura clássica:

1. **Preâmbulo** — quem, onde, quando, a pedido de quem.
2. **Narração fiel dos fatos verificados** — o acesso, o endereço, o que foi
   constatado (em terceira pessoa, tempo próprio do ato).
3. **Descrição do conteúdo** — imagem/vídeo descritos + texto por OCR.
4. **Transcrição em anexo** — com locutor e tempo.
5. **Declaração de integridade** — o(s) hash(es) e a data/hora do acesso.
6. **Encerramento**.

Saída em **DOCX/PDF com o cabeçalho da serventia** e as capturas anexadas. Você já
domina esse padrão de "gerar documento cartorário" na sua análise de matrícula — a
mesma lógica se reaproveita.

> ⚠️ **Limite jurídico inegociável:** a IA entrega **rascunho de auxílio**. Quem
> verifica o conteúdo, confere a fidelidade e **dá fé é o tabelião**. O sistema
> **nunca** atesta nem lavra sozinho — ele agiliza a redação, não substitui o ato
> notarial. Deixar isso explícito na tela e no rodapé do rascunho protege a serventia.

---

## 3. Ordem de implementação recomendada

Como você aprovou os quatro, sugiro construir em **três fases**, começando pelo que dá
valor imediato com menor risco:

**Fase 1 — "Ata de imagem" funcionando (rápido, na sua stack)**
Pilares **A** (OCR + descrição de imagem enviada) **+ C** (hash + metadados +
data/hora). Juntos já permitem lavrar ata de uma **imagem/print** de ponta a ponta,
sem depender de baixar nada de rede social. Baixo custo, baixo risco, tudo dentro da
Cloudflare.

**Fase 2 — O serviço de mídia (destrava o vídeo)**
Montar a peça que baixa de redes sociais e extrai quadros — habilita o Pilar **B**
(transcrição de vídeo) e ainda melhora o **A** (descrição de frames) e o **C** (hash
do arquivo baixado). Aqui entra a decisão do caminho (baixador próprio × API × o
meio-termo).

**Fase 3 — Gerador da minuta (amarra tudo)**
Pilar **D**: com os pilares anteriores produzindo conteúdo, o gerador junta tudo no
rascunho da ata em DOCX/PDF. Faz mais sentido por último, porque depende do que os
outros entregam.

---

## 4. Encaixe na arquitetura atual

| Peça | Já existe? | O que muda |
|---|---|---|
| Interface (upload/tela) | Sim (`build_html.py`) | +campo de imagem, +campo de link social, +tela de "montar ata" |
| Worker `serventia-voz-worker` | Sim | +rotas: `/api/ocr`, `/api/descrever-imagem`, `/api/hash`, `/api/ata` |
| Transkriptor | Sim | Reaproveitado no Pilar B |
| Auphonic | Sim | Reaproveitado (melhoria do áudio antes de transcrever) |
| D1 / KV | Sim | +tabela de **protocolos** (agrupa evidências de uma ata) |
| **Serviço de mídia** | **Não** | **Nova peça** (yt-dlp + ffmpeg + Tesseract + hash) |
| **Cloudflare R2** | Planejado (fase 3) | Guarda arquivos captados + hash por protocolo |
| Cobrança por minutos | Sim | Estender: cobrar OCR/descrição/ata por unidade ou incluir no pacote |

---

## 5. Privacidade, LGPD e sigilo

Aplicando o raciocínio do seu documento de privacidade a este novo escopo:

- **Conteúdo público de rede social** tem carga de LGPD menor (o dado já é público) e
  o ato notarial tem base legal própria — mas a **guarda** do que você capta continua
  sob as regras de sigilo da serventia.
- **OCR e descrição por IA na Cloudflare** mantêm o conteúdo **na sua stack**, sem
  transferência internacional — a opção mais segura, já validada por você.
- O **Transkriptor** (Pilar B) segue com a ressalva do seu documento: política vaga;
  para conteúdo público de ata é aceitável, mas evite mandar por ele material
  sigiloso. Para áudio sensível, o caminho local/Cloudflare continua sendo o indicado.
- **Retenção mínima e guarda na sua stack (R2/D1)**, não no fornecedor — como já
  previsto no seu checklist.

> Este documento não é parecer jurídico. Antes do uso real, validar o fluxo e os
> textos-padrão da ata com assessoria jurídica e com as normas da corregedoria local.

---

## 6. Custos (ordem de grandeza)

| Item | Custo aproximado |
|---|---|
| OCR (Tesseract) | Grátis |
| Descrição por IA (Cloudflare Workers AI) | Centavos por imagem; há franquia mensal |
| Hash + metadados | ~Zero (roda no Worker) |
| Transcrição de vídeo | O mesmo Transkriptor de hoje (Caminho 1) **ou** US$5–47/mês (API) |
| Serviço de mídia (container) | ~R$0 se usar scale-to-zero na franquia; ou ~US$5/mês numa VPS |
| Gerador de DOCX/PDF | Grátis (biblioteca) |

---

## 7. Decisões em aberto / próximos passos

1. **Caminho do Pilar B** (vídeo): baixador próprio, API pronta ou o meio-termo? —
   decidir antes da Fase 2.
2. **Modelo de cobrança** dos novos recursos (OCR, descrição, ata): por unidade,
   incluído no pacote, ou por "protocolo de ata"?
3. **Textos-padrão da ata**: você fornece um modelo da sua serventia para eu calibrar
   o gerador (Fase 3)?
4. **Começar pela Fase 1** (OCR + descrição + hash da imagem enviada) — é o primeiro
   entregável concreto e não depende de nenhuma decisão pendente.

---

*Documento de planejamento — nenhuma linha de código escrita ainda. Próximo passo
sugerido: aprovar a Fase 1 para eu montar o primeiro protótipo de "ata de imagem".*
