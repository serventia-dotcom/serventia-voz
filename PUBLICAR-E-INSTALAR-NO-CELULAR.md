# Publicar o app e instalar no celular (com compartilhar do WhatsApp)

Vamos publicar o site na internet (Cloudflare Pages, HTTPS) e instalá-lo como app no
celular. Depois disso, dá para **compartilhar um áudio do WhatsApp direto para o
Serventia Voz**.

---

## Passo 1 — Publicar no Cloudflare Pages

Abra o PowerShell na pasta **raiz** do projeto (⚠️ a `C:\Serventia-ai-voz`, **não** a
`backend`):

```powershell
cd C:\Serventia-ai-voz
wrangler pages deploy site --project-name serventia-voz
```

- Se ele perguntar se quer **criar o projeto**, confirme (**Yes**).
- Se perguntar o nome da **branch de produção**, pode deixar **main** (Enter).

No final aparece a **URL do site**, algo como:
`https://serventia-voz.pages.dev`

**Copie essa URL.**

> Cada vez que a gente mudar o site, é só rodar `wrangler pages deploy site
> --project-name serventia-voz` de novo para atualizar.

---

## Passo 2 — Abrir no computador (teste rápido)

Abra a URL `https://serventia-voz.pages.dev` no navegador do PC. Digite seu e-mail
(ele fica **salvo** no aparelho) e teste uma transcrição, como antes. Deve funcionar
igual — agora publicado na internet.

---

## Passo 3 — Instalar no celular (Android)

1. No **celular**, abra a mesma URL no **Chrome**.
2. Toque no menu (⋮) → **"Instalar aplicativo"** (ou "Adicionar à tela inicial").
3. Pronto — o ícone roxo do Serventia Voz aparece na tela inicial, como um app.
4. Abra o app uma vez e digite seu **e-mail** (fica salvo).

---

## Passo 4 — Compartilhar um áudio do WhatsApp 🎉

1. No WhatsApp, abra a mensagem de voz (ou qualquer áudio).
2. Toque nos três pontos / no ícone de **Compartilhar** → **Encaminhar/Compartilhar
   para outro app**.
3. Na lista de apps, escolha **"Serventia Voz"**.
4. O app abre e **começa a transcrever sozinho** (porque o e-mail já está salvo). Em
   segundos aparece o texto, com os tempos e locutores, pronto para **copiar** ou
   **baixar**. ✨

---

## Observações

- **Android:** o compartilhar funciona muito bem (é o mais usado no Brasil).
- **iPhone (iOS):** o "compartilhar para o app" é limitado no iPhone. No iPhone o
  usuário abre o app e envia o arquivo manualmente (ainda mais fácil que antes,
  porque fica instalado na tela inicial).
- O site publicado conversa com o mesmo backend (Worker) que já configuramos — saldo,
  transcrição e tudo continua igual.
- Enquanto o pagamento real do Mercado Pago não estiver ativo, os créditos você
  gerencia como fizemos no teste (posso te passar o comando para creditar minutos a
  qualquer e-mail).

Qualquer passo que travar, me manda o print do PowerShell que eu destravo. 🚀
