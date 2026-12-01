# Subir e testar o backend (pagamento + transcrição)

Guia passo a passo para colocar o backend no ar na **Cloudflare** e testar uma
compra **Pix real** de valor baixo. Você faz isso uma vez.

> O backend faz duas coisas: **vende minutos** (Pix via Mercado Pago) e **transcreve**
> (via Transkriptor), descontando os minutos do saldo. As chaves ficam seguras no
> servidor, nunca no navegador.

---

## Pré-requisitos

- **Node.js** instalado (você já tem, do app de transcrição).
- Conta na **Cloudflare** (a mesma da plataforma Serventia.ai).
- Conta no **Mercado Pago** com **Pix ativo** (conta verificada).
- A ferramenta **wrangler**. Se não tiver, no PowerShell:
  ```powershell
  npm install -g wrangler
  ```

---

## Passo 1 — Credenciais do Mercado Pago

1. Acesse **https://www.mercadopago.com.br/developers** → *Suas integrações* →
   crie uma aplicação.
2. Em **Credenciais de produção**, copie o **Access Token** (começa com `APP_USR-...`).
   ⚠️ É secreto — não cole em lugar público.

---

## Passo 2 — Entrar na Cloudflare

Abra o PowerShell **dentro da pasta `backend`** e rode:

```powershell
wrangler login
```

Isso abre o navegador para você autorizar. (Não me passe suas credenciais da
Cloudflare — esse login é só seu.)

---

## Passo 3 — Criar o banco de dados (D1)

```powershell
wrangler d1 create serventia-voz-db
```

O comando devolve um **database_id**. Abra o arquivo **`wrangler.jsonc`** e cole esse
id no lugar de `COLE_AQUI_O_DATABASE_ID`. Salve.

Agora crie as tabelas:

```powershell
wrangler d1 execute serventia-voz-db --remote --file=./schema.sql
```

---

## Passo 4 — Configurar as chaves secretas

```powershell
wrangler secret put MP_ACCESS_TOKEN
```
Cole o Access Token do Mercado Pago quando pedir.

```powershell
wrangler secret put TRANSKRIPTOR_API_KEY
```
Cole a chave do Transkriptor.

---

## Passo 5 — Publicar o Worker

```powershell
wrangler deploy
```

Ao terminar, ele mostra a **URL do seu Worker**, algo como:
`https://serventia-voz-worker.SEU-USUARIO.workers.dev`

**Copie essa URL.**

---

## Passo 6 — Ligar o site (HTML) ao backend

1. Abra o **`index.html`** no Bloco de Notas.
2. Encontre a linha `const SERVENTIA_API = "";`
3. Cole a URL do Worker entre as aspas:
   ```js
   const SERVENTIA_API = "https://serventia-voz-worker.SEU-USUARIO.workers.dev";
   ```
4. Salve.

---

## Passo 7 — Testar a compra (Pix real de R$ 1)

Para não gastar, faça um teste barato:

1. **Antes do deploy**, no arquivo `worker.js`, mude temporariamente o valor de um
   pacote para 1 real — ex.: em `avulso`, troque `valor: 19.90` por `valor: 1.00`.
   Rode `wrangler deploy` de novo.
2. Abra o `index.html` no navegador, digite **seu e-mail** e clique em **Comprar** no
   pacote de teste.
3. Aparece o **QR Code do Pix** + o código copia-e-cola. Pague com o app do seu banco.
4. Assim que o Mercado Pago aprovar (cai na hora), clique em
   **"Já paguei — atualizar meu saldo"**. Seus minutos aparecem no topo. ✅
5. Depois do teste, **volte o preço** do pacote ao valor normal e faça `wrangler deploy`.

> **Alternativa sem gastar:** use as **credenciais de teste** (sandbox) do Mercado Pago
> em vez das de produção, com um usuário de teste. Se preferir esse caminho, me avise
> que eu te explico.

---

## Passo 8 — Testar a transcrição com desconto de minutos

1. Com saldo na conta, envie um áudio (ou link do YouTube) e clique em **Transcrever**.
2. O texto aparece com tempos e locutores (Transkriptor), e o **saldo diminui** os
   minutos usados.
3. Se o saldo zerar, o sistema pede para comprar mais um pacote.

---

## Observações importantes

- **Webhook:** o sistema já envia o endereço do webhook em cada cobrança
  (`/api/webhook`). Em algumas contas, o Mercado Pago pede para você também cadastrar
  esse endereço no painel (*Webhooks/Notificações*) → use
  `https://SUA-URL-DO-WORKER/api/webhook`.
- **Transcrição no site** usa o **Transkriptor** (funciona no servidor). O **Groq**
  continua no app em Python (ele precisa do ffmpeg, que não roda no Worker).
- **Login:** por enquanto o saldo é identificado só pelo **e-mail** — simples, para
  validar. Antes de abrir ao público, colocamos um login de verdade.

Qualquer passo que travar, copie a mensagem do PowerShell e me mande — eu destravo.
