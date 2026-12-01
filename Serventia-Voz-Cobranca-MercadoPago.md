# Serventia Áudio e Vídeo — Cobrança e Pagamento

**Modelo de cobrança + integração com o Mercado Pago**
Versão 1.0 — 03/08/2026 · SERVENTIA.AI

> ⚠️ Este documento é um plano técnico e comercial para apoiar sua decisão. Não é
> aconselhamento financeiro. Eu construo toda a integração, mas **quem cria a conta
> no Mercado Pago e cuida dos dados bancários é você** — não manipulo credenciais
> financeiras.

---

## 1. O que já foi decidido

- **Objetivo:** cobrar quem usa o sistema (monetizar a transcrição).
- **Gateway:** Mercado Pago.
- **Onde:** no sistema de transcrição (separado), não na plataforma Serventia.ai.
- **Modelo:** você pediu ajuda para decidir — é o tema da seção 2.

---

## 2. Qual modelo de cobrança usar?

Comparei os três modelos pensando no seu caso: uma ferramenta de transcrição para
serventias, com uso que **varia** (às vezes muito, às vezes pouco).

| Modelo | Como funciona | Prós | Contras |
|---|---|---|---|
| **Assinatura mensal** | Plano fixo por mês (ex.: R$X por Y minutos) | Receita previsível; cobrança automática | Barreira de entrada (compromisso mensal); quem usa pouco desiste; Pix recorrente ainda é limitado |
| **Pagamento por uso** | Cobra por minuto **depois** de usar | Justo, paga só o que usa | Complexo e arriscado: cobra depois (risco de calote); Mercado Pago não tem medição nativa |
| **Créditos pré-pagos** ⭐ | Compra um **pacote de minutos** antes e vai consumindo | Sem compromisso; paga adiantado (zero calote); casa com "minutos"; Pix à vista (barato) | Usuário precisa recarregar quando acabar |

### ⭐ Recomendação: **créditos pré-pagos (pacotes de minutos), pagos via Pix**

É o que melhor encaixa numa ferramenta de transcrição, por quatro motivos:

1. **Mesma lógica que o usuário já entende** — "comprei 300 minutos, uso quando
   precisar" (é o modelo do próprio Transkriptor, só que pré-pago).
2. **Pagamento à vista via Pix** — no Mercado Pago o **Pix é baratíssimo** (perto de
   zero de taxa), então sua margem fica ótima. Nada de mensalidade recorrente para
   configurar.
3. **Zero inadimplência** — o usuário paga **antes** de consumir. Você nunca fica no
   prejuízo.
4. **Sem barreira de entrada** — quem usa pouco compra um pacote pequeno; quem usa
   muito compra um grande. Ninguém é forçado a uma assinatura.

> **Evolução natural:** comece com créditos pré-pagos. Se mais adiante você tiver
> clientes que transcrevem muito e todo mês, aí sim adiciona um **plano de assinatura**
> (o Mercado Pago tem "Assinaturas" para isso) como opção extra — sem jogar fora nada
> do que construímos.

---

## 3. Como definir o preço (você decide os valores)

O sistema fica com **margem alta** porque seu custo por minuto é baixo:

- **Groq (motor grátis):** custo ~R$ 0.
- **Transkriptor (seu plano Pró):** ~2.400 min/mês já pagos → custo por minuto na
  casa de **poucos centavos**.

Um jeito simples de precificar os pacotes (números **ilustrativos** — você ajusta):

| Pacote | Minutos | Preço sugerido (exemplo) | Preço por minuto |
|---|---|---|---|
| Avulso | 60 min | R$ 19,90 | ~R$ 0,33 |
| Padrão | 300 min | R$ 79,90 | ~R$ 0,27 |
| Serventia | 1.000 min | R$ 199,90 | ~R$ 0,20 |

A lógica: quanto maior o pacote, menor o preço por minuto (incentiva comprar mais).
Mesmo no menor preço por minuto, a margem sobre o seu custo é confortável. **Os
valores finais são sua decisão comercial.**

---

## 4. Quanto o Mercado Pago cobra de você (taxas, 2026)

| Forma de pagamento | Taxa aproximada | Observação |
|---|---|---|
| **Pix** | ~0% a ~1% | Mais barato — ideal para os pacotes |
| **Cartão de débito** | ~1,0% a 2,0% | Varia com o volume mensal |
| **Cartão de crédito à vista** | ~3,1% a 5,0% | Menor quanto maior o faturamento |
| **Cartão parcelado** | Sobe com o nº de parcelas | Evite muitas parcelas em ticket baixo |

Conclusão prática: **priorize o Pix** no checkout (barato e instantâneo) e ofereça
cartão como alternativa. As taxas exatas aparecem na sua conta do Mercado Pago e
mudam conforme o volume — sempre confira lá antes de fechar os preços.

---

## 5. Como a integração vai funcionar (arquitetura)

Pagamento **exige um backend** (um servidor) — não dá para fazer só com HTML, porque
a chave secreta do Mercado Pago (Access Token) e o controle de créditos **não podem
ficar no navegador**. Esse é o mesmo backend que já íamos montar para o HTML
transcrever de verdade — então ele passa a fazer duas coisas: **transcrever** e
**cobrar/controlar créditos**.

O fluxo, passo a passo:

```
[1] Usuário escolhe um pacote de minutos na tela
                     │
                     ▼
[2] Backend (Cloudflare Worker) cria a cobrança no Mercado Pago
    (com o Access Token secreto) → gera o Pix (QR + copia-e-cola) ou cartão
                     │
                     ▼
[3] Usuário paga (Pix cai na hora)
                     │
                     ▼
[4] Mercado Pago avisa o backend por WEBHOOK: "pagamento aprovado"
                     │
                     ▼
[5] Backend credita os minutos na conta do usuário (banco de dados D1)
                     │
                     ▼
[6] Usuário transcreve; cada transcrição desconta os minutos do saldo.
    O backend chama o Groq/Transkriptor (chaves protegidas no servidor)
```

Peças necessárias:

- **Backend / Cloudflare Worker** — cria cobranças, recebe o webhook, controla saldo,
  chama as APIs de transcrição.
- **Banco de dados (D1)** — guarda usuários, saldo de minutos e histórico de compras.
- **Tela de compra** (no HTML) — mostra os pacotes e o Pix/checkout.
- **Login simples** — para saber de quem é o saldo (pode ser bem enxuto no começo).

> Isso reaproveita exatamente a sua stack Cloudflare (Worker + D1), a mesma da
> plataforma Serventia.ai — mesmo mantendo este sistema "separado".

---

## 6. O que você precisa providenciar

1. **Conta no Mercado Pago** (se ainda não tiver) e ativar como vendedor.
2. No painel de desenvolvedor do Mercado Pago, criar uma **aplicação** e pegar as
   credenciais de **produção**: **Access Token** (secreto) e **Public Key**.
3. Me passar apenas a **Public Key** (ela é pública, sem problema). O **Access Token**
   é secreto — você mesmo cola no ambiente seguro do Worker; **eu não manuseio essa
   credencial**.
4. Definir os **preços dos pacotes** (seção 3).

---

## 7. Próximos passos sugeridos

1. Você confirma o modelo: **créditos pré-pagos via Pix** (minha recomendação) ou
   outro.
2. Você cria/confirma a conta Mercado Pago e gera as credenciais.
3. Eu monto o **backend (Cloudflare Worker)** com: criação de cobrança Pix,
   recebimento do webhook, controle de saldo (D1) e desconto de minutos.
4. Eu monto a **tela de compra de pacotes** no HTML e ligo ao backend.
5. Testamos uma compra real de valor baixo (ex.: R$ 1) para validar ponta a ponta.

---

*Documento de planejamento — nenhuma cobrança foi criada ainda. O próximo passo é
sua decisão sobre o modelo (seção 7, item 1).*
