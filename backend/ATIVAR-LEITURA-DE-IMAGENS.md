# Ativar a "Ata de prints e fotos" (leitura de imagens com o Claude)

A tela **Prints e fotos** funciona mesmo sem isto: dá para descrever as imagens à mão
e baixar a pré-minuta com os hashes. A leitura automática pela IA precisa de uma chave
da API do Claude guardada no Worker.

## 1. Criar a chave (só você pode fazer, porque exige login)

1. Abra https://console.anthropic.com e entre (ou crie a conta) com o e-mail da serventia.
2. Em **Billing** (Faturamento), cadastre um cartão e coloque um crédito inicial
   (US$ 5 dá para cerca de 100 a 200 imagens).
3. Em **API Keys**, clique em **Create Key**, dê o nome `serventia-voz` e copie a chave
   (começa com `sk-ant-`). Ela só aparece uma vez.

## 2. Guardar a chave no Worker

No PowerShell, dentro da pasta `backend`:

```
npm install
npx wrangler secret put ANTHROPIC_API_KEY
```

Cole a chave quando o comando pedir e aperte Enter.

## 3. Publicar o Worker

```
npx wrangler deploy
```

Para conferir: abra `https://serventia-voz-worker.serventias-ia.workers.dev/api/status`
e veja `"leitura_imagem_ativa": true`.

## Cobrança do cliente

Cada imagem lida desconta **1 minuto** do saldo (leitura que falha não é cobrada).
Para mudar, crie a variável `MIN_POR_IMAGEM` no painel do Worker (ou
`npx wrangler secret put MIN_POR_IMAGEM`) com o número de minutos por imagem.

## Custo para a serventia

Cada imagem custa cerca de US$ 0,02 a 0,05 na API do Claude (prints compridos, que são
cortados em partes, custam um pouco mais).
