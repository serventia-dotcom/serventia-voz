# Testar o pagamento em sandbox (sem dinheiro real)

Objetivo: provar o fluxo inteiro — **comprar → Pix criado → aprovação → minutos
creditados → e-mail de comprovante** — usando o ambiente de **teste** do Mercado
Pago, sem mexer com dinheiro de verdade.

Há dois caminhos. Faça o **Caminho A** (aprovação automática). Se o Pix de sandbox
não aprovar sozinho, use o **Caminho B** (simular aprovação), que prova exatamente
a mesma lógica do webhook.

---

## Antes de tudo: credenciais de TESTE do Mercado Pago
1. Acesse **https://www.mercadopago.com.br/developers/panel** e entre na sua
   aplicação.
2. Vá em **Credenciais de teste** e copie o **Access Token de teste**.
3. Guarde-o como segredo do Worker (na pasta `backend`, no PowerShell):
   ```
   wrangler secret put MP_ACCESS_TOKEN
   ```
   Cole o Access Token **de teste** e Enter.

> Importante: use o token de TESTE agora. O erro "Unauthorized use of live
> credentials" que apareceu antes acontece justamente quando se mistura token de
> produção com ambiente de teste.

---

## Caminho A — Aprovação automática (recomendado)

1. Ligue o modo de teste (faz o Pix aprovar sozinho):
   ```
   wrangler secret put MP_TESTE
   ```
   Digite **1** e Enter.

2. Publique:
   ```
   wrangler deploy
   ```

3. No site, informe um e-mail seu, escolha um pacote e clique em comprar.
   - O Pix é criado e, por estar em teste com o gatilho "APRO", o Mercado Pago
     aprova automaticamente em alguns segundos e chama o nosso webhook.
   - O webhook credita os minutos naquele e-mail e envia o comprovante (se o
     Resend estiver configurado).

4. Confira o saldo:
   ```
   wrangler d1 execute serventia-voz-db --remote --command "SELECT email, minutos FROM usuarios;"
   ```
   E as compras:
   ```
   wrangler d1 execute serventia-voz-db --remote --command "SELECT payment_id, email, minutos, valor, status FROM compras ORDER BY criado_em DESC LIMIT 5;"
   ```
   A compra deve estar como **paga** e os minutos creditados.

---

## Caminho B — Simular a aprovação (se o Pix de sandbox não aprovar sozinho)

Isso roda **o mesmo código do webhook** (credita + e-mail), sem depender do
Mercado Pago aprovar o Pix. Serve para provar a lógica de crédito e o e-mail.

1. Defina uma senha para o endpoint de simulação:
   ```
   wrangler secret put ADMIN_TOKEN
   ```
   Digite uma senha forte qualquer (ex.: uma frase longa) e Enter. Guarde-a.

2. Publique:
   ```
   wrangler deploy
   ```

3. Faça uma compra normalmente no site (gera o Pix e registra a compra como
   `pendente`). Pegue o `payment_id` da compra mais recente:
   ```
   wrangler d1 execute serventia-voz-db --remote --command "SELECT payment_id, email, status FROM compras ORDER BY criado_em DESC LIMIT 1;"
   ```

4. Simule a aprovação chamando o endpoint (troque a URL do worker, a senha e o
   payment_id). No PowerShell:
   ```
   curl -X POST "https://serventia-voz-worker.serventias-ia.workers.dev/api/simular-pagamento" `
     -H "x-admin-token: SUA_SENHA_ADMIN" `
     -H "Content-Type: application/json" `
     -d "{\"payment_id\":\"O_PAYMENT_ID_AQUI\"}"
   ```
   A resposta traz `creditado: true` com o e-mail, os minutos e o novo saldo.

5. Confira o saldo com os mesmos comandos do Caminho A.

---

## Ao terminar os testes — voltar para PRODUÇÃO
Quando o teste passar e você quiser cobrar de verdade:

1. Troque o token pelo **de produção**:
   ```
   wrangler secret put MP_ACCESS_TOKEN
   ```
   (cole o Access Token de **produção**).

2. **Desligue o modo de teste** (senão o Pix real seria marcado como aprovado sem
   pagamento). Rode:
   ```
   wrangler secret delete MP_TESTE
   ```

3. Recomendado: remova também o endpoint de simulação apagando o segredo:
   ```
   wrangler secret delete ADMIN_TOKEN
   ```
   (sem `ADMIN_TOKEN`, o endpoint `/api/simular-pagamento` responde "não
   autorizado" e não faz nada.)

4. Publique:
   ```
   wrangler deploy
   ```

5. Faça **uma compra real pequena** (o pacote avulso) com o seu próprio celular
   para confirmar que o Pix cai na sua conta e os minutos são creditados. Esse é o
   teste definitivo de produção.
