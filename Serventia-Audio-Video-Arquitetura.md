# Serventia Áudio e Vídeo — Documento de Arquitetura

**Sistema de transcrição de áudio e voz**
Versão 1.0 — 28/07/2026 · Autor do projeto: SERVENTIA.AI (Professor Gilberto Netto)

---

## 1. Visão geral

O **Serventia Áudio e Vídeo** é um sistema em que o usuário envia um arquivo de
áudio (normalmente uma mensagem de voz do WhatsApp) ou o link de um vídeo do
YouTube, e o sistema devolve a **transcrição em texto**.

Nesta primeira fase decidimos: **planejar a arquitetura antes de escrever código**,
e a hospedagem definitiva (integrar à plataforma Serventia.AI ou manter separado)
será decidida **depois do protótipo**.

---

## 2. O que o sistema precisa entregar

Você definiu que a transcrição deve ir além do texto puro. São quatro entregas:

| Entrega | O que é | Peso técnico |
|---|---|---|
| **Texto corrido** | O texto limpo, pronto para copiar | Básico — todo motor faz |
| **Timestamps** | Cada trecho com o minuto em que foi falado | Fácil — quase todos fazem |
| **Quem fala (diarização)** | Separar "Locutor 1", "Locutor 2" numa conversa | **Exigente — nem todo motor faz** |
| **Resumo por IA** | Um resumo automático dos pontos principais | Médio — alguns fazem nativo, outros exigem passo extra |

E duas **fontes de entrada**:

- **Áudio do WhatsApp** — arquivos no formato `.opus` / `.ogg` (Opus). Todos os
  motores avaliados aceitam esse formato.
- **Vídeo do YouTube** — a partir de um **link**. Isso é o ponto mais delicado da
  arquitetura (explicado na seção 6).

---

## 3. Os dois desafios centrais

Antes de comparar preços, é importante entender **por que a escolha do motor não é
trivial**. Dois requisitos seus filtram bastante o mercado:

### 3.1 Diarização ("quem fala")

Transcrever é uma coisa; **saber quem falou cada trecho é outra**. O modelo Whisper
"puro" (o mais famoso e barato) **não faz diarização sozinho**. Para ter "Locutor 1
/ Locutor 2" você precisa de um motor que já traga esse recurso embutido, ou de um
segundo passo técnico. Isso elimina algumas opções baratas.

### 3.2 YouTube não entra direto em qualquer lugar

Um vídeo do YouTube **não é um arquivo** — é um link. Para transcrever, o áudio
precisa ser baixado/extraído antes. Existem dois caminhos:

- Usar um serviço que **aceita o link do YouTube diretamente** (ex.: Transkriptor).
- Ou **extrair o áudio nós mesmos** (com uma ferramenta chamada `yt-dlp` + `ffmpeg`)
  e enviar o arquivo para o motor.

⚠️ **Detalhe importante para a sua stack:** o `yt-dlp` **não roda dentro de um
Cloudflare Worker** (Workers não executam programas desse tipo). Ou seja, se
quisermos YouTube com um motor que não aceita link, a extração terá que acontecer
**fora do Worker** — no seu computador, ou num pequeno servidor/contêiner à parte.

---

## 4. Comparação dos motores de transcrição

Preços e recursos verificados em julho/2026 (podem mudar — sempre confira antes de
contratar). Valores em dólar.

| Motor | Diarização | Timestamps | Resumo IA | Aceita link YouTube | Português | Custo de transcrição | API para desenvolvedor |
|---|---|---|---|---|---|---|---|
| **Transkriptor.ai** | ✅ Sim | ✅ Sim | ✅ Sim (nativo) | ✅ **Sim, direto** | ✅ Sim (100+ idiomas) | Assinatura: grátis 30 min/dia · Pro US$ 19,99/mês (2.400 min) | ✅ Sim (add-on) |
| **AssemblyAI** | ✅ Sim | ✅ Sim | ✅ Sim (LeMUR) | ❌ Não (precisa extrair áudio) | ✅ Sim (Universal-2, 99 idiomas) | ~US$ 0,15/hora base; ~US$ 0,54/hora com todos os extras | ✅ Sim (excelente) |
| **Deepgram** | ✅ Sim | ✅ Sim | ✅ Sim (por tokens) | ❌ Não | ✅ Sim (Nova-3, 30+ idiomas) | US$ 0,40/hora (~US$ 0,0066/min) | ✅ Sim |
| **OpenAI — GPT-4o Transcribe** | ✅ Sim (recurso novo¹) | ✅ Sim | ⚠️ Passo extra (chamada ao GPT) | ❌ Não | ✅ Sim | US$ 0,006/min (US$ 0,36/hora) | ✅ Sim |
| **Cloudflare Workers AI (Whisper)** | ❌ **Não** | ✅ Sim (VTT) | ❌ Passo extra | ❌ Não | ✅ Sim | **US$ 0,00051/min** (baratíssimo) | ✅ Já na sua conta |

¹ A diarização no GPT-4o Transcribe é recurso recente; vale confirmar na
documentação oficial da OpenAI antes de apostar nela.

**Leitura rápida da tabela:**

- **Cloudflare Whisper** é de longe o **mais barato** e já vive na sua
  infraestrutura — mas **não faz diarização nem resumo sozinho**. Ficaria faltando
  justamente dois dos seus quatro requisitos.
- **Transkriptor** é o único que **aceita o link do YouTube direto** e entrega os
  quatro requisitos "de fábrica" — é o de **menor esforço técnico**.
- **AssemblyAI** é o melhor equilíbrio **preço × qualidade × controle** para quem
  vai programar: uma única API entrega transcrição + diarização + timestamps +
  resumo, por um custo baixo, com ótima documentação.
- **Deepgram** e **OpenAI** são alternativas sólidas, mas sem vantagem decisiva
  sobre as duas acima para o seu caso.

---

## 5. Recomendação

Como você quer **todos os quatro recursos** (texto, timestamps, diarização e
resumo) e vamos primeiro fazer um **protótipo**, faço duas recomendações conforme o
seu apetite técnico:

### 🥇 Opção A — "Caminho mais rápido para funcionar": **Transkriptor.ai**

**Quando escolher:** se a prioridade é ter algo transcrevendo áudio de verdade **o
quanto antes**, com o mínimo de código, e o YouTube funcionando **por link direto**.

- ✅ Entrega os 4 requisitos sem montar nada extra.
- ✅ Aceita WhatsApp (`.opus`) e link do YouTube direto.
- ✅ Tem plano grátis (30 min/dia) — dá para testar sem custo.
- ⚠️ É uma assinatura mensal; a automação por API costuma ser um add-on pago.
- ⚠️ Menos controle fino sobre o resultado (você usa o que eles entregam).

### 🥈 Opção B — "Produto mais robusto e barato em escala": **AssemblyAI**

**Quando escolher:** se você pretende transformar isso num **recurso de verdade da
plataforma Serventia.AI**, com custo baixo por hora e controle total.

- ✅ Uma só API faz transcrição + diarização + timestamps + resumo.
- ✅ Custo muito baixo por hora e ótimo suporte a português.
- ✅ Integra bem com o seu Worker Cloudflare (é só uma chamada de API).
- ⚠️ Para YouTube, precisamos **extrair o áudio antes** (passo fora do Worker).

> **Minha sugestão prática:** começar o **protótipo com Transkriptor** (grátis, rápido,
> YouTube direto) para você *ver o sistema funcionando* já nesta semana; e, em
> paralelo, deixar a arquitetura pronta para **migrar para AssemblyAI** se/quando
> virar um recurso permanente da plataforma. As duas usam o mesmo desenho de fluxo
> abaixo — trocar o motor depois é um ajuste pequeno, não um recomeço.

O **Cloudflare Whisper** fica reservado como opção futura de **redução de custo**
*se* um dia a diarização deixar de ser obrigatória, ou se topar montar o passo extra
de diarização por fora.

---

## 6. Arquitetura proposta (o fluxo)

O sistema é uma "esteira" de 5 etapas. O desenho é o mesmo independentemente do
motor escolhido — o motor entra só na etapa 3.

```
[1] ENTRADA
     ├── Usuário arrasta um áudio (.opus/.ogg/.mp3/.m4a)  ──┐
     └── Usuário cola um link do YouTube  ──────────────────┤
                                                            ▼
[2] PREPARO
     ├── Áudio: valida formato e tamanho
     └── YouTube: extrai o áudio do vídeo
          • Transkriptor → manda o link direto (sem extrair)
          • AssemblyAI  → extrai com yt-dlp+ffmpeg (fora do Worker)
                                                            ▼
[3] TRANSCRIÇÃO (o motor escolhido)
     → texto + timestamps + rótulos de locutor (diarização)
                                                            ▼
[4] PÓS-PROCESSAMENTO
     ├── Monta o texto limpo
     ├── Formata "Locutor 1 [00:12]: ..."
     └── Gera o resumo por IA
                                                            ▼
[5] RESULTADO
     ├── Mostra na tela
     ├── Botão "copiar texto"
     └── Baixar em .txt / .docx / .pdf
     └── (futuro) salvar no histórico do usuário
```

### Onde cada peça pode morar

| Peça | Protótipo (agora) | Produção (depois) |
|---|---|---|
| Interface (tela de upload) | Página simples HTML | Cloudflare Pages (como o resto da Serventia.AI) |
| Lógica / chamada ao motor | Script no seu PC ou Worker de teste | Worker `serventia-proxy` |
| Extração de YouTube | Seu PC (Windows + yt-dlp) | Pequeno serviço/contêiner à parte |
| Guardar resultados | Arquivo local | D1 + KV (sua stack atual) |

---

## 7. Como lidar com cada tipo de entrada

### 7.1 Áudio do WhatsApp

As mensagens de voz do WhatsApp são arquivos **`.opus`** (formato OGG/Opus). **Todos
os motores da tabela aceitam** esse formato — não precisa converter. Basta o usuário
exportar o áudio ("⋮ → Exportar" ou baixar do WhatsApp Web) e enviar.

### 7.2 Vídeo do YouTube

- **Com Transkriptor:** cola o link e pronto — o serviço baixa o áudio por conta
  dele.
- **Com AssemblyAI/Deepgram/OpenAI:** o áudio precisa ser baixado antes com
  `yt-dlp` (baixa) + `ffmpeg` (extrai a faixa de áudio). No seu ambiente Windows
  isso roda tranquilo via PowerShell; num produto final, ficaria num serviço
  separado, **nunca dentro do Worker**.

> Observação de uso: a extração deve se limitar a conteúdos que você tem direito de
> usar (vídeos próprios, materiais autorizados, uso pessoal/interno de estudo).

---

## 8. Estimativa de custo (para dimensionar)

Exemplos aproximados, só para ordem de grandeza:

| Cenário | Transkriptor | AssemblyAI (com extras) | Cloudflare Whisper |
|---|---|---|---|
| 1 áudio de 5 min | Dentro do plano grátis/assinatura | ~US$ 0,045 | ~US$ 0,003 |
| 10 horas/mês | Plano Pro US$ 19,99 cobre 40h | ~US$ 5,40 | ~US$ 0,31 (sem diarização) |
| 100 horas/mês | Precisaria plano maior | ~US$ 54 | ~US$ 3,10 (sem diarização) |

O Cloudflare é imbatível em preço, mas lembre: **naquele preço não vem diarização
nem resumo**. AssemblyAI entrega tudo por um custo ainda muito baixo. Transkriptor é
previsível (mensalidade fixa) e simples.

---

## 9. Próximos passos sugeridos (para o protótipo)

1. **Você decide o motor do protótipo** — minha sugestão é começar pelo
   **Transkriptor** (tem plano grátis, dá para validar sem gastar).
2. **Criar a conta e a chave de API** do motor escolhido.
3. Eu monto uma **primeira versão simples**: uma tela onde você envia um áudio de
   teste e vê aparecer o texto + quem fala + resumo.
4. Testamos com um **áudio real do WhatsApp** e com **um link do YouTube**.
5. Com o protótipo aprovado, decidimos a **hospedagem definitiva** (integrar à
   Serventia.AI na Cloudflare ou manter separado).

---

## 10. Perguntas em aberto (para você pensar)

- **Volume esperado:** quantos áudios/horas por mês você imagina transcrever? (Isso
  decide se compensa assinatura fixa ou pagamento por uso.)
- **Quem vai usar:** só você, ou vários usuários da plataforma? (Muda a tela e o
  login.)
- **Privacidade:** os áudios podem conter dados sensíveis de cartório? Se sim,
  precisamos avaliar onde os arquivos ficam guardados e por quanto tempo.
- **Formato de saída preferido:** copiar na tela basta, ou você quer baixar já em
  Word/PDF com um cabeçalho padrão?

---

*Documento de planejamento — nenhuma linha de código foi escrita ainda. O próximo
passo é sua decisão sobre o motor do protótipo (seção 9).*
