# Virar para PRODUÇÃO (uso real, Pix de verdade)

Aqui você troca o ambiente de **teste** pelo de **uso real**. A partir daqui, os
pagamentos são Pix de verdade, caindo na sua conta Mercado Pago.

> ⚠️ O passo mais importante é **DESLIGAR o modo de teste** (`MP_TESTE`). Se ele
> ficar ligado em produção, um Pix real seria marcado como pago **sem ninguém
> pagar**. O checklist abaixo cuida disso.

Todos os comandos são rodados no PowerShell, dentro da pasta `backend`.

---

## Passo 1 — Access Token de PRODUÇÃO
1. Acesse **https://www.mercadopago.com.br/developers/panel** e entre na sua
   aplicação.
2. Vá em **Credenciais de produção** e copie o **Access Token de produção**
   (começa com `APP_USR-...`).
3. Grave como segredo (substitui o de teste):
   ```
   wrangler secret put MP_ACCESS_TOKEN
   ```
   Cole o Access Token **de produção** e Enter.

## Passo 2 — DESLIGAR o modo de teste (crítico)
```
wrangler secret delete MP_TESTE
```
> Se aparecer que a variável não existe, tudo bem — significa que já está
> desligada.

## Passo 3 — Desativar a simulação de aprovação (segurança)
```
wrangler secret delete ADMIN_TOKEN
```
Sem `ADMIN_TOKEN`, o endpoint `/api/simular-pagamento` passa a responder "não
autorizado" e não credita nada — como deve ser em produção.

## Passo 4 — Publicar
```
wrangler deploy
```

## Passo 5 — CONFERIR que a produção está limpa
Abra no navegador (ou com curl) a URL de status do worker:
```
https://serventia-voz-worker.serventias-ia.workers.dev/api/status
```
A resposta **precisa** estar assim:
```
{
  "modo_teste": false,          <- ESSENCIAL: tem que ser false
  "simulacao_ativa": false,     <- ideal false em produção
  "email_ativo": true,          <- true se você configurou o Resend
  "pagamento_configurado": true
}
```
Se `modo_teste` estiver `true`, **pare** e refaça o Passo 2 + Passo 4.

## Passo 6 — Teste real definitivo (uma compra pequena)
Com o seu próprio celular, no site:
1. Informe seu e-mail, escolha o pacote **avulso** (o mais barato) e gere o Pix.
2. **Pague o Pix de verdade** pelo app do seu banco.
3. Em alguns segundos, confira:
   - o comprovante deve chegar no seu e-mail (se o Resend estiver ativo);
   - o saldo deve subir:
     ```
     wrangler d1 execute serventia-voz-db --remote --command "SELECT email, minutos FROM usuarios;"
     ```
   - a compra deve constar como **paga**:
     ```
     wrangler d1 execute serventia-voz-db --remote --command "SELECT payment_id, email, valor, status FROM compras ORDER BY criado_em DESC LIMIT 3;"
     ```
   - e o valor deve aparecer como recebido na sua conta Mercado Pago.

Se tudo isso bateu, o pagamento está **no ar, em produção**. 🎉

---

## Observações
- **Webhook:** não precisa cadastrar nada no painel. O worker informa a URL de
  notificação em cada cobrança (`notification_url`), então o Mercado Pago avisa
  automaticamente quando o Pix é pago.
- **Reembolso/erro:** se algum pagamento não creditar, me chame com o
  `payment_id` que eu te ajudo a investigar (o worker consulta o status real no
  Mercado Pago no webhook).
- **Desconto CNB:** continua valendo em produção — o desconto de associado é
  calculado no servidor a partir do CNS informado.
