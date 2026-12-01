# Como usar — Serventia Áudio e Vídeo (versão de entrada)

Este é o guia passo a passo para rodar a aplicação no seu **Windows**. Fiz para
quem não programa — é só seguir na ordem. Você faz isso **uma vez**; depois é só
dar dois cliques para abrir.

---

## O que este programa faz

Você envia um **áudio do WhatsApp**, um **link do YouTube** ou **qualquer áudio**,
e ele devolve:

- a **transcrição em texto**,
- com **marcação de tempo** (minuto de cada trecho),
- e um **resumo por IA** dos pontos principais,
- com botão para **baixar em .txt**.

O motor de transcrição é o **Groq (Whisper)** — **gratuito** e sem cartão de crédito.

---

## Passo 1 — Instalar os dois programas de base

Abra o **PowerShell** (aperte o botão Iniciar, digite `PowerShell`, clique para abrir)
e cole os dois comandos abaixo, um de cada vez, apertando Enter:

```powershell
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

- O **Python** é o que roda o programa.
- O **FFmpeg** é o que lê os áudios e baixa o som dos vídeos do YouTube.

> Se aparecer uma pergunta de confirmação, aceite. Ao terminar, **feche e abra o
> PowerShell de novo** (para ele reconhecer os programas recém-instalados).

Para conferir se deu certo, cole:

```powershell
python --version
ffmpeg -version
```

Se aparecer um número de versão em cada, está tudo certo.

---

## Passo 2 — Pegar sua chave gratuita da Groq

1. Acesse **https://console.groq.com** e crie uma conta (pode entrar com o Google).
2. No menu lateral, clique em **API Keys**.
3. Clique em **Create API Key**, dê um nome (ex.: `serventia`) e **copie a chave**
   que aparecer. Ela começa com `gsk_...`
4. ⚠️ Guarde essa chave — ela só aparece uma vez.

Não precisa cartão de crédito. O plano gratuito processa cerca de **2 horas de
áudio por hora** — mais que suficiente para começar.

---

## Passo 3 — Configurar a chave no programa

1. Na pasta do programa, você verá um arquivo chamado **`.env.example`**.
2. Faça uma **cópia** dele e renomeie a cópia para **`.env`** (só isso, sem nome
   antes do ponto).
3. Abra o `.env` no Bloco de Notas e troque `cole_sua_chave_aqui` pela chave que
   você copiou. Deve ficar assim:

   ```
   GROQ_API_KEY=gsk_suachavecompleta
   ```

4. Salve e feche.

---

## Passo 4 — Abrir a aplicação

Dê **dois cliques** no arquivo **`iniciar.bat`**.

- Na primeira vez, ele instala as peças que faltam (demora um ou dois minutos).
- Depois, o **navegador abre sozinho** com a aplicação (endereço parecido com
  `http://127.0.0.1:7860`).
- Para **encerrar**, feche a janela preta do PowerShell.

> Se o `iniciar.bat` não funcionar, abra o PowerShell **dentro da pasta** e rode:
> ```powershell
> pip install -r requirements.txt
> python app.py
> ```

---

## Passo 5 — Usar

1. **Enviar arquivo**: arraste o áudio do WhatsApp (`.opus`) ou qualquer áudio/vídeo.
   **OU**
2. **Link do YouTube**: cole o endereço do vídeo.
3. Escolha o **Motor de transcrição** (veja abaixo) e marque **marcação de tempo**.
4. Clique em **Transcrever agora** e aguarde.
5. O texto aparece na tela com o tempo de cada fala. Baixe em **Word (.docx)** ou
   **TXT**. Cada arquivo transcrito entra na lista **"Arquivos transcritos"**.

---

## Os dois motores de transcrição

Na tela, no campo **"Motor de transcrição"**, você escolhe:

### 🟢 Groq (grátis)
Transcreve com o Whisper. É **gratuito** e rápido. Bom para o dia a dia.
Precisa da chave `GROQ_API_KEY` no `.env` (Passo 2).
Não separa quem fala.

### 🟣 Transkriptor (quem fala + tempos)
Motor **pago** (seu plano Pró já cobre). Vantagens: **identifica quem fala**
("Locutor 1 / Locutor 2"), aceita **link do YouTube direto** e tem
**exportação nativa** em PDF, SRT, DOCX e TXT.

Para usar:
1. Pegue a chave em **https://app.transkriptor.com/account** (campo "Chave de API"
   → botão **Copiar**).
2. No arquivo **`.env`**, cole na linha `TRANSKRIPTOR_API_KEY=...`
3. Na tela, selecione **"Transkriptor"** no motor.
4. Em **"Opções do Transkriptor"** você pode escolher o **idioma** e o serviço
   (**Transcrição** ou **Legenda/SRT**).
5. Depois de transcrever, use **"Exportar do Transkriptor"** para baixar em
   **PDF, SRT, DOCX ou TXT** (com locutores e tempos).
6. O botão **"Buscar meus arquivos no Transkriptor"** traz para a lista os arquivos
   já transcritos na sua conta.

---

## Limites e observações

- **Privacidade:** os dois motores **enviam o áudio para a nuvem**. Por isso,
  **não use com áudios sigilosos de cartório** por enquanto — para esses, vamos
  montar a **versão local** (o áudio não sai da sua máquina), conforme o documento
  de privacidade do projeto.
- No **Groq**, áudios longos são divididos automaticamente em blocos de 10 minutos.
- O **vocabulário customizado** do Transkriptor (para termos jurídicos) só funciona
  em inglês na API, por isso não foi incluído no português.

---

## Próximos passos do projeto

1. Você testa com um áudio real nos dois motores e me diz o que achou.
2. Preparamos a **versão local** para os áudios sigilosos.
3. Decidimos se integramos à plataforma **Serventia.AI** (Cloudflare) ou mantemos
   como ferramenta separada.

Qualquer erro que aparecer, copie a mensagem e me mande — eu ajusto.
