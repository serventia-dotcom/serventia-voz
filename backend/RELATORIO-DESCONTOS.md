# Relatório de descontos por associação (uso do desenvolvedor)

Cada compra guarda o **código** usado, a **associação** que concedeu o desconto e o
**CNS** informado. Esses dados NÃO aparecem no sistema para o usuário — ficam só no
banco, para você consultar quando quiser.

Rode os comandos abaixo no PowerShell, dentro da pasta `backend`.

## Resumo por associação (só compras pagas)
```
wrangler d1 execute serventia-voz-db --remote --command "SELECT associacao, cupom, COUNT(*) AS vendas, SUM(valor) AS total_reais FROM compras WHERE status='paga' AND associacao IS NOT NULL GROUP BY associacao, cupom ORDER BY total_reais DESC;"
```

## Todas as compras com desconto (detalhado)
```
wrangler d1 execute serventia-voz-db --remote --command "SELECT criado_em, email, cns, cupom, associacao, pacote, periodo, valor, status FROM compras WHERE cupom IS NOT NULL ORDER BY criado_em DESC;"
```

## Total geral de descontos concedidos (pagas)
```
wrangler d1 execute serventia-voz-db --remote --command "SELECT COUNT(*) AS vendas_com_desconto, SUM(valor) AS total_reais FROM compras WHERE status='paga' AND cupom IS NOT NULL;"
```

## Como adicionar novos códigos / associações
No `worker.js`, no topo, edite o objeto `CUPONS`:
```js
const CUPONS = {
  CNBMINAS10: { desconto: 0.10, associacao: "CNB-Minas" },
  CNBMINAS20: { desconto: 0.20, associacao: "CNB-Minas" },
  // Exemplo de outra associação:
  // OABMG15:  { desconto: 0.15, associacao: "OAB-MG" },
};
```
Depois rode `wrangler deploy`. Os códigos continuam **secretos** — só quem tem o
código consegue o desconto; o site nunca lista os códigos existentes.
