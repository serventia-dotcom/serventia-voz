# Serventia Áudio e Vídeo — Avaliação de Privacidade e Sigilo

**Complemento ao Documento de Arquitetura**
Versão 1.0 — 28/07/2026 · SERVENTIA.AI

> ⚠️ **Aviso:** este documento reúne informações técnicas e um enquadramento geral
> da LGPD para apoiar a sua decisão. **Não é parecer jurídico.** Para uma operação de
> serventia extrajudicial, o ideal é validar a solução final com assessoria jurídica
> especializada em proteção de dados.

---

## 1. Por que isso é crítico no seu caso

Você lida com dados de **serventia extrajudicial**. Duas obrigações se somam:

- **Dever de sigilo** — os atos e informações da serventia têm proteção legal de
  confidencialidade (Lei 8.935/1994).
- **LGPD** — nomes, CPF, dados de imóveis, teor de conversas: tudo isso é **dado
  pessoal**. Alguns podem ser **dados sensíveis** (saúde, biometria etc.).

Quando você envia um áudio para um serviço de transcrição, você está **entregando
esse conteúdo a um terceiro**. Na linguagem da LGPD:

- **Você (a serventia) é a CONTROLADORA** — decide o que fazer com os dados.
- **O serviço de transcrição é o OPERADOR** — trata os dados em seu nome.

Isso significa que **a responsabilidade continua sendo sua**, mesmo que o
vazamento aconteça no fornecedor. Por isso a escolha do motor não é só técnica —
é uma decisão de conformidade.

E há um agravante: quase todos esses serviços ficam **nos Estados Unidos**. Mandar
dados pessoais para fora do Brasil é **transferência internacional de dados**, que
desde **agosto/2025** exige um mecanismo formal (as **cláusulas-padrão contratuais
da ANPD**, conforme a Resolução CD/ANPD nº 19/2024).

---

## 2. O que cada motor faz com os seus dados

Verificado em julho/2026 nas políticas públicas de cada fornecedor. Sempre confirme
antes de contratar, pois políticas mudam.

| Motor | Onde roda | Guarda seus arquivos? | Usa para treinar IA? | Retenção zero? | Alerta principal |
|---|---|---|---|---|---|
| **Transcrição local (Whisper no seu equipamento)** | **No seu PC/servidor** | **Nada sai** | Não | N/A (nada sai) | Exige montagem técnica e uma máquina boa |
| **Cloudflare Workers AI (Whisper)** | Nuvem Cloudflare | **Não armazena por padrão** | **Não** (só com consentimento explícito) | Sim, por padrão | Não faz diarização nem resumo sozinho |
| **OpenAI (GPT-4o Transcribe)** | EUA | Logs por até 30 dias, depois apaga | **Não**, por padrão (desde 2023) | Sim, mediante aprovação | Transferência internacional; residência nos EUA |
| **AssemblyAI** | EUA | Áudio apagado em 24–48h; **transcrição pode ficar indefinida** se você não definir um prazo (TTL) | **Sim, por padrão** — precisa **pedir opt-out** por e-mail | Só p/ streaming/BAA, não claramente p/ o uso comum | **Contrato proíbe "dados sensíveis"**; treino é opt-out; grátis não pode optar |
| **Transkriptor.ai** | Não informado | Política **não especifica** local, prazo nem uso p/ treino | **Não informado** | Não informado | **Política vaga** — produto de consumo, sem garantias claras para dado regulado |

**Leitura dos alertas:**

- **Cloudflare** tem a melhor postura entre os serviços de nuvem: **não guarda e não
  treina** com o seu conteúdo, e já está na sua conta. O problema é técnico (sem
  diarização/resumo prontos), não de privacidade.
- **AssemblyAI** — atenção redobrada: por padrão ele **usa seu áudio para melhorar os
  modelos** a menos que você peça opt-out (e o **plano grátis não pode optar**);
  a transcrição pode ficar **guardada por tempo indeterminado** se você não configurar
  um prazo; e o contrato deles **não permite "dados sensíveis"**. Dá para usar com
  segurança, mas **só com configuração correta e contrato**.
- **OpenAI** tem uma base razoável (não treina com API, apaga em 30 dias), mas os
  dados **saem para os EUA**.
- **Transkriptor** — que no documento anterior era a opção "mais rápida" — é
  justamente a **mais fraca em privacidade**: a política não diz onde guarda, por
  quanto tempo, nem se usa para treinar. Para áudio pessoal comum, tudo bem. **Para
  dado de cartório, não recomendo.**

---

## 3. Enquadramento na LGPD (visão geral)

Quatro pontos práticos que se aplicam a qualquer motor de nuvem que você escolher:

1. **Contrato de operador (DPA).** Você precisa de um contrato com o fornecedor
   definindo que ele trata os dados só para transcrever, com segurança e sem uso
   próprio. Sem isso, você está exposta.
2. **Transferência internacional.** Se o serviço fica no exterior (EUA), é preciso
   um mecanismo válido — normalmente as **cláusulas-padrão contratuais da ANPD**.
   Verifique se o fornecedor as oferece/aceita.
3. **Minimização e finalidade.** Só transcreva o que for necessário. Evite mandar
   áudios com dados sensíveis quando não for indispensável.
4. **Retenção mínima.** Configure para o fornecedor **apagar o quanto antes** e não
   guarde cópias além do necessário. Guarde só o resultado que você realmente precisa.

Além disso, para dados de serventia, o **sigilo** recomenda preferir arquiteturas em
que os dados **não saem do seu controle** — o que nos leva à seção 4.

---

## 4. Níveis de arquitetura, do mais seguro ao menos seguro

Reorganizei as opções **pela ótica da privacidade** (é diferente da ordem por
custo/facilidade do documento anterior):

### 🟢 Nível 1 — Máxima proteção: transcrição **local** (no seu equipamento)
O motor Whisper (open-source) roda **na própria máquina da serventia**. O áudio
**nunca sai** do seu controle. A diarização também pode ser feita localmente (com
uma ferramenta open-source chamada `pyannote`).
- ✅ Sigilo preservado: nada vai para terceiros; sem transferência internacional.
- ✅ Sem custo por minuto.
- ⚠️ Exige montagem técnica e uma máquina razoável (idealmente com placa de vídeo).
- ⚠️ O resumo por IA, se quiser, pode ser feito por um modelo local ou por um passo
  separado com dado já anonimizado.
- **Melhor escolha quando o áudio contém dado sensível de cartório.**

### 🟡 Nível 2 — Bom equilíbrio: **Cloudflare Workers AI (Whisper)**
Fica na sua stack Cloudflare, **não armazena e não treina** com seu conteúdo.
- ✅ Boa postura de privacidade; já é seu fornecedor (contrato único).
- ⚠️ Não faz diarização/resumo sozinho — precisaria complementar.
- Bom para áudios de **sensibilidade baixa/média**.

### 🟠 Nível 3 — Aceitável **com salvaguardas**: OpenAI ou AssemblyAI
Só com: **contrato/DPA assinado**, **opt-out de treino** confirmado, **prazo de
retenção mínimo (TTL)** configurado, e **cláusulas de transferência internacional**.
- ✅ Recursos completos (diarização, timestamps, resumo) prontos.
- ⚠️ Dados saem para os EUA; exige disciplina de configuração e contrato.
- Evitar para os áudios mais sensíveis.

### 🔴 Nível 4 — Evitar para dado de cartório: **Transkriptor**
Política de privacidade vaga demais para conteúdo regulado. Ótimo para áudio pessoal,
inadequado para sigilo de serventia.

---

## 5. Recomendação revisada

Como a privacidade agora é requisito, **revejo a sugestão do documento anterior**:

- **Para áudios com dado sensível de cartório → Nível 1 (transcrição local).**
  É a única forma de garantir que o conteúdo não sai do seu controle. Vale o esforço
  técnico extra.
- **Para áudios de baixa sensibilidade (ex.: um vídeo público do YouTube, um recado
  operacional) → Nível 2 (Cloudflare)** já na sua stack, ou Nível 3 com salvaguardas
  se precisar de diarização/resumo prontos.
- **Ideia prática:** o sistema pode ter uma **pergunta na tela de upload** —
  "este áudio contém dados sigilosos?" — e **rotear automaticamente**: sigiloso →
  transcrição local; não-sigiloso → nuvem. Assim você tem o melhor dos dois mundos:
  facilidade quando pode, e sigilo garantido quando precisa.

> Isso significa que o protótipo mais alinhado ao seu contexto provavelmente **não** é
> o Transkriptor, e sim **começar testando o Whisper local** com um áudio de exemplo,
> para você medir a qualidade e a velocidade na sua máquina.

---

## 6. Checklist prático de mitigação (para qualquer nuvem que você use)

- [ ] Assinar o **DPA / contrato de operador** com o fornecedor.
- [ ] Confirmar e ativar o **opt-out de uso para treino de IA**.
- [ ] Configurar **retenção mínima** (apagar áudio e transcrição o quanto antes).
- [ ] Verificar **cláusulas-padrão da ANPD** para a transferência internacional.
- [ ] **Minimizar**: não enviar áudio sensível quando não for indispensável.
- [ ] Guardar os resultados **na sua própria stack** (D1/KV), não no fornecedor.
- [ ] Registrar tudo no seu **mapeamento de dados / RIPD**, se aplicável.
- [ ] Nunca usar **plano grátis** para dado real (costuma não permitir opt-out).

---

## 7. Próximos passos sugeridos

1. **Você me diz o perfil dos áudios:** eles vão conter, na maioria, dado sigiloso de
   cartório, ou são mais operacionais/públicos? (Isso decide entre Nível 1 e Nível 2/3.)
2. Se houver dado sensível, eu preparo um **protótipo de transcrição local** (Whisper
   no seu Windows) e testamos com um áudio de exemplo — sem nada sair da sua máquina.
3. Em paralelo, posso deixar pronto o caminho de nuvem (Cloudflare) para os áudios não
   sensíveis.
4. Antes de qualquer uso real, revisar o contrato/DPA com assessoria jurídica.

---

*Este documento complementa o "Serventia-Audio-Video-Arquitetura.md". Nenhuma decisão
de fornecedor foi tomada — a próxima informação que preciso de você é o perfil de
sensibilidade dos áudios (seção 7).*
