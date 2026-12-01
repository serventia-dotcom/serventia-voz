# Configurar o e-mail com a marca Serventia.ai (Resend)

O worker já está pronto para enviar um **comprovante de compra** por e-mail, com o
visual da Serventia.ai (logo roxo + cores), assim que um pagamento Pix é aprovado.

O envio é **opcional e seguro**: se a chave do Resend não estiver configurada, o
sistema simplesmente **não envia e-mail** e nada quebra. Você pode publicar tudo
primeiro e ligar o e-mail depois.

---

## Passo 1 — Criar a conta no Resend
1. Acesse **https://resend.com** e crie uma conta (o plano gratuito já dá
   **3.000 e-mails/mês**, mais que suficiente para começar).
2. Faça login no painel.

> Eu não crio contas nem digito senhas por você — esse passo é seu.

## Passo 2 — Verificar o domínio serventia.ai
Para o e-mail sair de **contato@serventia.ai** sem cair em spam, o domínio
precisa ser verificado (isso vale para qualquer provedor, não é exigência só do
Resend).

1. No painel do Resend, vá em **Domains → Add Domain** e informe `serventia.ai`.
2. O Resend vai mostrar alguns registros **DNS** (tipo TXT/CNAME) para **SPF** e
   **DKIM**.
3. Entre no painel onde o `serventia.ai` está registrado (Registro.br, Cloudflare,
   GoDaddy, etc.) e **adicione esses registros** exatamente como o Resend pediu.
4. Volte ao Resend e clique em **Verify**. Pode levar de alguns minutos a algumas
   horas para propagar.

> Se você ainda não tem acesso ao DNS do domínio, pode pular por enquanto: deixe o
> worker sem a chave (não envia e-mail) e volte a este passo quando o domínio
> estiver pronto.

## Passo 3 — Pegar a API Key do Resend
1. No painel do Resend, vá em **API Keys → Create API Key**.
2. Copie a chave (começa com `re_...`). **Guarde bem — ela aparece só uma vez.**

## Passo 4 — Guardar a chave como segredo no Worker
No PowerShell, dentro da pasta `backend`, rode:

```
wrangler secret put RESEND_API_KEY
```

Quando pedir, **cole a chave `re_...`** e dê Enter.

> Assim como as outras chaves, ela fica protegida no servidor — nunca no navegador,
> nunca no código.

## Passo 5 — Publicar o worker atualizado
```
wrangler deploy
```

Pronto. A partir daí, todo pagamento aprovado dispara o comprovante por e-mail.

---

## Ajustes finos (opcionais)
No topo do `worker.js` existe um bloco `MARCA = { ... }`. Você pode ajustar:

- **remetente** — o endereço/nome que aparece no "De:". Precisa usar o domínio
  verificado. Ex.: `"Serventia.ai <contato@serventia.ai>"`.
- **site** — para onde o botão "Transcrever agora" leva.
- **logo** — a URL da imagem do logo no e-mail. Aponte para onde o site estiver
  publicado (ex.: `https://serventia.ai/icon-192.png`).

## E o aviso de "transcrição concluída"?
Deixei **desligado de propósito**: seu fluxo já mostra o resultado na tela, e em
cartório é melhor evitar mandar conteúdo sensível por e-mail (privacidade/LGPD).
Se um dia quiser ligar, é só me pedir — é uma função a mais, no mesmo modelo.
