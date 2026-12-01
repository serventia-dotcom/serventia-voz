# -*- coding: utf-8 -*-
"""
Serventia Áudio e Vídeo — versão de entrada (MVP)
Transcrição de áudios do WhatsApp, vídeos do YouTube e áudios em geral.

Motor: Groq (Whisper large-v3) — gratuito.
Resumo por IA: Groq (Llama) — gratuito.

Como rodar (resumo):
    1) pip install -r requirements.txt
    2) coloque sua chave em um arquivo .env  ->  GROQ_API_KEY=xxxxxxxx
    3) python app.py
    4) abra o endereço que aparecer no navegador (ex.: http://127.0.0.1:7860)

O passo a passo detalhado está em COMO-USAR.md
"""

import os
import re
import math
import tempfile
import subprocess
from pathlib import Path
from datetime import datetime

from docx import Document

import gradio as gr
from dotenv import load_dotenv
from groq import Groq

from brand import LOGO_POSITIVO, AVATAR_BRANCO, AVATAR_ROXO

# ------------------------------------------------------------------
# Configuração
# ------------------------------------------------------------------
load_dotenv()  # lê o arquivo .env

MODELO_TRANSCRICAO = "whisper-large-v3"          # Whisper no Groq
MODELO_RESUMO = "llama-3.3-70b-versatile"        # Llama no Groq (resumo)
IDIOMA = "pt"                                     # português
MAX_TAMANHO_MB = 24                               # limite prático por envio ao Groq
SEGUNDOS_POR_BLOCO = 600                          # divide áudios longos em blocos de 10 min


def _cliente():
    """Cria o cliente Groq, avisando se a chave não estiver configurada."""
    chave = os.getenv("GROQ_API_KEY", "").strip()
    if not chave:
        raise gr.Error(
            "Chave da API não encontrada. Crie um arquivo .env com a linha "
            "GROQ_API_KEY=sua_chave  (veja o COMO-USAR.md)."
        )
    return Groq(api_key=chave)


# ------------------------------------------------------------------
# Preparo de áudio
# ------------------------------------------------------------------
def preparar_audio(caminho_entrada: str) -> str:
    """Converte qualquer áudio/vídeo para MP3 16 kHz mono (leve e ideal p/ transcrição)."""
    saida = os.path.join(tempfile.gettempdir(), "serventia_" + Path(caminho_entrada).stem + ".mp3")
    cmd = [
        "ffmpeg", "-y", "-i", caminho_entrada,
        "-ac", "1", "-ar", "16000", "-b:a", "64k",
        saida,
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return saida


def baixar_youtube(url: str) -> str:
    """Baixa apenas o áudio de um vídeo do YouTube e retorna o caminho do arquivo."""
    import yt_dlp

    pasta = tempfile.mkdtemp(prefix="ytserventia_")
    modelo_saida = os.path.join(pasta, "%(id)s.%(ext)s")
    opcoes = {
        "format": "bestaudio/best",
        "outtmpl": modelo_saida,
        "quiet": True,
        "no_warnings": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "128",
        }],
    }
    with yt_dlp.YoutubeDL(opcoes) as ydl:
        info = ydl.extract_info(url, download=True)
        arquivo = os.path.join(pasta, f"{info['id']}.mp3")
    return arquivo


def duracao_segundos(caminho: str) -> float:
    """Descobre a duração do áudio em segundos usando ffprobe."""
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", caminho,
    ]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        return 0.0


def dividir_em_blocos(caminho: str, segundos_por_bloco: int = SEGUNDOS_POR_BLOCO):
    """Se o áudio for grande/longo, divide em blocos menores para caber no envio."""
    dur = duracao_segundos(caminho)
    tamanho_mb = os.path.getsize(caminho) / (1024 * 1024)

    # Cabe tranquilo em um envio só
    if tamanho_mb <= MAX_TAMANHO_MB and dur <= segundos_por_bloco:
        return [caminho]

    n_blocos = max(1, math.ceil(dur / segundos_por_bloco))
    blocos = []
    pasta = tempfile.mkdtemp(prefix="blocos_")
    for i in range(n_blocos):
        inicio = i * segundos_por_bloco
        saida = os.path.join(pasta, f"bloco_{i:03d}.mp3")
        cmd = [
            "ffmpeg", "-y", "-i", caminho,
            "-ss", str(inicio), "-t", str(segundos_por_bloco),
            "-ac", "1", "-ar", "16000", "-b:a", "64k",
            saida,
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        if os.path.exists(saida) and os.path.getsize(saida) > 0:
            blocos.append((inicio, saida))
    return blocos


# ------------------------------------------------------------------
# Transcrição e resumo
# ------------------------------------------------------------------
def _mmss(segundos: float) -> str:
    m = int(segundos // 60)
    s = int(segundos % 60)
    return f"{m:02d}:{s:02d}"


def transcrever_arquivo(cliente, caminho: str, deslocamento: float = 0.0, idioma: str = IDIOMA):
    """Transcreve um arquivo e devolve (texto_puro, linhas_com_tempo)."""
    with open(caminho, "rb") as f:
        resposta = cliente.audio.transcriptions.create(
            file=(os.path.basename(caminho), f.read()),
            model=MODELO_TRANSCRICAO,
            language=idioma,
            response_format="verbose_json",
            timestamp_granularities=["segment"],
        )

    texto = getattr(resposta, "text", "") or ""
    linhas_tempo = []
    segmentos = getattr(resposta, "segments", None) or []

    def _campo(seg, nome, padrao):
        # Aceita segmento como dicionário OU como objeto
        if isinstance(seg, dict):
            return seg.get(nome, padrao)
        return getattr(seg, nome, padrao)

    for seg in segmentos:
        inicio = float(_campo(seg, "start", 0.0) or 0.0) + deslocamento
        trecho = (_campo(seg, "text", "") or "").strip()
        if trecho:
            linhas_tempo.append(f"[{_mmss(inicio)}] {trecho}")
    return texto.strip(), linhas_tempo


def gerar_resumo(cliente, texto: str) -> str:
    """Gera um resumo com os pontos principais usando um modelo Llama no Groq."""
    if not texto.strip():
        return ""
    # Protege contra transcrições muito longas (limite prático de contexto)
    if len(texto) > 24000:
        texto = texto[:24000] + "\n[...transcrição truncada para o resumo...]"
    resposta = cliente.chat.completions.create(
        model=MODELO_RESUMO,
        temperature=0.3,
        messages=[
            {"role": "system", "content":
                "Você resume transcrições em português do Brasil de forma objetiva. "
                "Traga: um parágrafo de resumo geral e, em seguida, os pontos principais "
                "em tópicos curtos. Não invente informações que não estejam na transcrição."},
            {"role": "user", "content": f"Resuma a transcrição a seguir:\n\n{texto}"},
        ],
    )
    return resposta.choices[0].message.content.strip()


# ------------------------------------------------------------------
# Fluxo principal (chamado pela interface)
# ------------------------------------------------------------------
def _nome_seguro(texto):
    base = re.sub(r"[^A-Za-z0-9_.-]+", "_", texto).strip("_") or "transcricao"
    return base[:60]


def gerar_txt(nome, texto, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("TRANSCRIÇÃO — Serventia.ai\n")
        f.write(f"Arquivo: {nome}\n")
        f.write("=" * 50 + "\n\n")
        f.write(texto + "\n")


def gerar_docx(nome, texto, caminho):
    doc = Document()
    doc.add_heading("Transcrição — Serventia.ai", level=1)
    doc.add_paragraph(f"Arquivo: {nome}")
    for linha in texto.split("\n"):
        m = re.match(r"^\[(\d\d:\d\d)\]\s*(.*)$", linha)
        p = doc.add_paragraph()
        if m:
            r = p.add_run(f"[{m.group(1)}] ")
            r.bold = True
            p.add_run(m.group(2))
        else:
            p.add_run(linha)
    doc.save(caminho)


def _transcrever_groq(arquivo, url, quer_timestamps, idioma, progress):
    """Motor Groq (Whisper) — gratuito. Baixa/prepara o áudio e transcreve por blocos."""
    cliente = _cliente()
    idioma_groq = (idioma or "pt")[:2]  # Groq usa código de 2 letras (ex.: "pt")

    progress(0.05, desc="Preparando o áudio...")
    if url:
        try:
            bruto = baixar_youtube(url)
        except Exception as e:
            raise gr.Error(f"Não consegui baixar o áudio do YouTube: {e}")
    else:
        bruto = arquivo

    try:
        preparado = preparar_audio(bruto)
    except subprocess.CalledProcessError as e:
        raise gr.Error(f"Falha ao preparar o áudio (ffmpeg): {e.stderr.decode(errors='ignore')[:300]}")

    progress(0.2, desc="Verificando tamanho...")
    blocos = dividir_em_blocos(preparado)

    texto_total, linhas_tempo_total = [], []
    total = len(blocos)
    for i, item in enumerate(blocos):
        progress(0.25 + 0.6 * (i / max(total, 1)), desc=f"Transcrevendo ({i+1}/{total})...")
        deslocamento, caminho_bloco = item if isinstance(item, tuple) else (0.0, item)
        try:
            texto, linhas = transcrever_arquivo(cliente, caminho_bloco, deslocamento, idioma_groq)
        except Exception as e:
            raise gr.Error(f"Erro na transcrição: {e}")
        if texto:
            texto_total.append(texto)
        linhas_tempo_total.extend(linhas)

    texto_final = "\n".join(texto_total).strip()
    texto_com_tempo = "\n".join(linhas_tempo_total).strip()
    if not texto_final:
        raise gr.Error("Não consegui extrair texto do áudio. O arquivo pode estar vazio ou sem fala.")
    return texto_com_tempo if (quer_timestamps and texto_com_tempo) else texto_final


def _chave_transkriptor():
    chave = os.getenv("TRANSKRIPTOR_API_KEY", "").strip()
    if not chave:
        raise gr.Error("Configure a chave TRANSKRIPTOR_API_KEY no arquivo .env "
                       "(pegue em app.transkriptor.com/account).")
    return chave


def _transcrever_transkriptor(arquivo, url, quer_timestamps, idioma, servico, progress):
    """Motor Transkriptor — pago; traz tempos e identificação de quem fala (diarização).
    Retorna (texto, order_id)."""
    import transkriptor
    chave = _chave_transkriptor()
    service_api = "Subtitle" if (servico or "").startswith("Legenda") else "Standard"
    progress(0.15, desc="Enviando ao Transkriptor...")
    try:
        return transkriptor.transcrever(
            chave,
            arquivo=(None if url else arquivo),
            url=(url or None),
            language=(idioma or "pt-BR"),
            service=service_api,
            com_tempo=quer_timestamps,
            on_status=lambda s: progress(0.5, desc=f"Transkriptor: {s}..."),
        )
    except Exception as e:
        raise gr.Error(f"Erro no Transkriptor: {e}")


def processar(arquivo, url_youtube, quer_timestamps, motor, idioma, servico,
              lista_estado, progress=gr.Progress()):
    lista_estado = lista_estado or []
    url = (url_youtube or "").strip()
    if not arquivo and not url:
        raise gr.Error("Envie um arquivo de áudio/vídeo OU cole um link do YouTube.")

    # Escolha do motor
    order_id = None
    if motor and "Transkriptor" in motor:
        saida_texto, order_id = _transcrever_transkriptor(
            arquivo, url, quer_timestamps, idioma, servico, progress)
    else:
        saida_texto = _transcrever_groq(arquivo, url, quer_timestamps, idioma, progress)

    # Nome do arquivo de origem
    if url:
        nome_fonte = "youtube_" + re.sub(r"[^A-Za-z0-9]+", "", url.split("=")[-1])[:20] + ".mp3"
    else:
        nome_fonte = os.path.basename(arquivo)

    # Gerar Word (.docx) e TXT (locais, valem para os dois motores)
    progress(0.95, desc="Gerando Word e TXT...")
    base = _nome_seguro(os.path.splitext(nome_fonte)[0])
    caminho_txt = os.path.join(tempfile.gettempdir(), base + ".txt")
    caminho_docx = os.path.join(tempfile.gettempdir(), base + ".docx")
    gerar_txt(nome_fonte, saida_texto, caminho_txt)
    gerar_docx(nome_fonte, saida_texto, caminho_docx)

    # Atualizar a lista de arquivos transcritos
    lista_estado = [[nome_fonte, datetime.now().strftime("%d/%m/%Y")]] + lista_estado

    return saida_texto, caminho_docx, caminho_txt, lista_estado, lista_estado, order_id


def exportar_transkriptor(formato, com_tempo, order_id):
    """Baixa a transcrição no formato nativo do Transkriptor (docx/pdf/srt/txt)."""
    import transkriptor
    if not order_id:
        raise gr.Error("Primeiro faça uma transcrição com o Transkriptor para poder exportar.")
    chave = _chave_transkriptor()
    try:
        return transkriptor.exportar(chave, order_id, export_type=(formato or "pdf"),
                                     com_locutor=True, com_tempo=bool(com_tempo))
    except Exception as e:
        raise gr.Error(f"Erro ao exportar do Transkriptor: {e}")


def listar_arquivos_transkriptor():
    """Busca a lista de arquivos da conta Transkriptor e devolve para a tabela e o estado."""
    import transkriptor
    chave = _chave_transkriptor()
    try:
        linhas = transkriptor.listar_arquivos(chave)
    except Exception as e:
        raise gr.Error(f"Erro ao listar arquivos do Transkriptor: {e}")
    return linhas, linhas


# ------------------------------------------------------------------
# Interface (Gradio)
# ------------------------------------------------------------------
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

:root{
  --roxo:#833178; --roxo-esc:#5C2154; --roxo-vivo:#A6459A;
  --lilas:#C9A2CE; --cinza:#4A4A4C; --bg:#F7F2F8;
}
*{ font-family:'Poppins',sans-serif !important; }
.gradio-container{ max-width:1080px !important; margin:0 auto !important;
  background:var(--bg) !important; padding:0 0 40px 0 !important; }
footer{ display:none !important; }

/* ---------- NAV ---------- */
#nav{ display:flex; align-items:center; justify-content:space-between;
  padding:18px 26px; background:#fff; border-radius:0 0 22px 22px;
  box-shadow:0 6px 22px rgba(92,33,84,.06); margin-bottom:26px; }
#nav img{ height:34px; }
#nav .tag{ background:linear-gradient(135deg,var(--roxo),var(--roxo-vivo));
  color:#fff; font-size:12px; font-weight:600; padding:7px 14px; border-radius:999px; }

/* ---------- HERO ---------- */
#hero{ position:relative; overflow:hidden; text-align:center; color:#fff;
  padding:46px 30px 54px; border-radius:26px; margin:0 14px 26px;
  background:linear-gradient(135deg,var(--roxo-esc) 0%,var(--roxo) 45%,var(--roxo-vivo) 100%); }
#hero::after{ content:""; position:absolute; right:-60px; top:-60px; width:260px; height:260px;
  background:radial-gradient(circle,rgba(255,255,255,.14),transparent 70%); }
#hero img{ height:66px; margin-bottom:14px; filter:drop-shadow(0 6px 14px rgba(0,0,0,.25)); }
#hero h1{ font-size:38px; font-weight:800; margin:6px 0 10px; line-height:1.15;
  letter-spacing:-.5px; color:#fff !important; }
#hero h1 .real{ color:var(--lilas) !important; }
#hero p{ font-size:17px; color:#fff !important; opacity:.94; max-width:620px;
  margin:0 auto 20px; font-weight:400; }
#hero .chips{ display:flex; gap:10px; justify-content:center; flex-wrap:wrap; }
#hero .chip{ background:rgba(255,255,255,.16); backdrop-filter:blur(4px);
  border:1px solid rgba(255,255,255,.25); color:#fff; font-size:13px; font-weight:500;
  padding:8px 15px; border-radius:999px; }

/* ---------- CARTÕES ---------- */
.painel{ background:#fff !important; border-radius:22px !important;
  box-shadow:0 8px 28px rgba(92,33,84,.08) !important; border:none !important;
  padding:22px !important; margin:0 14px !important; }
.painel .titulo{ font-weight:700; color:var(--roxo); font-size:15px;
  margin-bottom:4px; display:flex; align-items:center; gap:8px; }
.painel .titulo .num{ background:var(--roxo); color:#fff; width:22px; height:22px;
  border-radius:50%; display:inline-flex; align-items:center; justify-content:center; font-size:12px; }

/* inputs */
.gradio-container label{ color:var(--cinza) !important; font-weight:500 !important; }
.gradio-container .wrap, .gradio-container input, .gradio-container textarea{ border-radius:14px !important; }
#btn_transcrever{ background:linear-gradient(135deg,var(--roxo),var(--roxo-vivo)) !important;
  color:#fff !important; font-weight:700 !important; font-size:16px !important;
  border:none !important; border-radius:14px !important; padding:14px !important;
  box-shadow:0 8px 20px rgba(131,49,120,.35) !important; transition:transform .12s ease; }
#btn_transcrever:hover{ transform:translateY(-2px); }

/* ---------- RODAPÉ ---------- */
#rodape{ text-align:center; color:var(--cinza); font-size:13px; margin:26px 20px 0; }
#aviso{ background:#fff6fb; border:1px solid #f0d9ec; color:#7a4a72;
  border-radius:16px; padding:14px 18px; margin:20px 14px 0; font-size:13.5px; }
#aviso b{ color:var(--roxo); }
"""

def construir_interface():
    with gr.Blocks(title="Serventia.ai — Áudio e Vídeo", css=CSS) as demo:

        # NAV
        gr.HTML(f"""
        <div id="nav">
          <img src="data:image/png;base64,{LOGO_POSITIVO}" alt="Serventia.ai">
          <span class="tag">⚡ Transcrição com IA</span>
        </div>""")

        # HERO
        gr.HTML(f"""
        <div id="hero">
          <img src="data:image/png;base64,{AVATAR_BRANCO}" alt="Serventia">
          <h1>Áudio e vídeo viram <span class="real">texto com tempo</span></h1>
          <p>Transcreva mensagens do WhatsApp, vídeos do YouTube e qualquer áudio —
             com a marcação de tempo do diálogo e download em Word e TXT. Feito para a sua serventia.</p>
          <div class="chips">
            <span class="chip">🎧 Whisper large-v3</span>
            <span class="chip">⏱️ Tempo do diálogo</span>
            <span class="chip">📄 Download Word &amp; TXT</span>
            <span class="chip">▶️ YouTube &amp; WhatsApp</span>
          </div>
        </div>""")

        with gr.Row(equal_height=False):
            with gr.Column(scale=1):
                with gr.Group(elem_classes="painel"):
                    gr.HTML('<div class="titulo"><span class="num">1</span> Enviar arquivo de áudio ou vídeo</div>')
                    arquivo = gr.File(
                        label="", show_label=False,
                        file_types=[
                            "audio", "video",
                            ".mp3", ".mp4", ".wav", ".aac", ".m4a", ".webm", ".flac", ".opus",
                            ".avi", ".m4v", ".mpeg", ".mov", ".ogv", ".mpg", ".wmv", ".ogm",
                            ".ogg", ".au", ".wma", ".aiff", ".oga", ".amr", ".mkv",
                        ],
                        file_count="single",
                        type="filepath",
                    )
                    gr.HTML('<div style="font-size:11.5px;color:#9a7f9c;margin-top:-6px">'
                            'Formatos aceitos: MP3, MP4, WAV, AAC, M4A, WEBM, FLAC, OPUS, AVI, M4V, '
                            'MPEG, MOV, OGV, MPG, WMV, OGM, OGG, AU, WMA, AIFF, OGA, AMR, MKV.</div>')
                    gr.HTML('<div class="titulo" style="margin-top:14px"><span class="num">2</span> Ou colar um link do YouTube</div>')
                    url = gr.Textbox(
                        label="", show_label=False,
                        placeholder="https://www.youtube.com/watch?v=...",
                    )
                    motor = gr.Radio(
                        label="Motor de transcrição",
                        choices=["Groq (grátis)", "Transkriptor (quem fala + tempos)"],
                        value="Groq (grátis)",
                    )
                    with gr.Row():
                        quer_timestamps = gr.Checkbox(label="Marcação de tempo do diálogo", value=True)

                    with gr.Accordion("Opções do Transkriptor", open=False):
                        idioma = gr.Dropdown(
                            label="Idioma",
                            choices=[
                                ("Português (Brasil)", "pt-BR"),
                                ("Português (Portugal)", "pt-PT"),
                                ("Inglês (EUA)", "en-US"),
                                ("Espanhol (Espanha)", "es-ES"),
                                ("Espanhol (México)", "es-MX"),
                                ("Francês (França)", "fr-FR"),
                                ("Italiano (Itália)", "it-IT"),
                            ],
                            value="pt-BR",
                        )
                        servico = gr.Radio(
                            label="Serviço",
                            choices=["Transcrição", "Legenda (SRT)"],
                            value="Transcrição",
                        )
                        gr.HTML('<div style="font-size:12px;color:#9a7f9c">Estas opções valem quando '
                                'o motor escolhido é o Transkriptor.</div>')

                    botao = gr.Button("Transcrever agora", variant="primary", elem_id="btn_transcrever")

            with gr.Column(scale=1):
                with gr.Group(elem_classes="painel"):
                    gr.HTML('<div class="titulo">📝 Transcrição</div>')
                    saida = gr.Textbox(label="", show_label=False, lines=14,
                                       placeholder="A transcrição, com o tempo de cada fala, aparece aqui...")
                    with gr.Row():
                        download_docx = gr.File(label="⬇ Baixar Word (.docx)")
                        download_txt = gr.File(label="⬇ Baixar TXT")

                    with gr.Accordion("Exportar do Transkriptor (PDF, SRT, DOCX, TXT)", open=False):
                        with gr.Row():
                            formato_exp = gr.Dropdown(
                                label="Formato",
                                choices=["pdf", "docx", "srt", "txt"],
                                value="pdf",
                            )
                            btn_exportar = gr.Button("Baixar do Transkriptor")
                        exp_download = gr.File(label="Arquivo exportado")
                        gr.HTML('<div style="font-size:12px;color:#9a7f9c">Disponível após uma '
                                'transcrição feita com o Transkriptor (usa locutores e tempos).</div>')

        with gr.Group(elem_classes="painel"):
            with gr.Row():
                gr.HTML('<div class="titulo">📁 Arquivos transcritos</div>')
                btn_listar = gr.Button("Buscar meus arquivos no Transkriptor", size="sm")
            tabela = gr.Dataframe(
                headers=["Arquivo", "Data"],
                datatype=["str", "str"],
                interactive=False,
                value=[],
            )

        estado_lista = gr.State([])
        estado_order = gr.State(None)

        botao.click(
            fn=processar,
            inputs=[arquivo, url, quer_timestamps, motor, idioma, servico, estado_lista],
            outputs=[saida, download_docx, download_txt, estado_lista, tabela, estado_order],
        )

        btn_exportar.click(
            fn=exportar_transkriptor,
            inputs=[formato_exp, quer_timestamps, estado_order],
            outputs=[exp_download],
        )

        btn_listar.click(
            fn=listar_arquivos_transkriptor,
            inputs=[],
            outputs=[tabela, estado_lista],
        )

        gr.HTML("""
        <div id="aviso">🔒 <b>Privacidade:</b> esta versão de entrada envia o áudio para um serviço
        na nuvem (Groq). Não use com áudios sigilosos de cartório até ativarmos a versão local —
        veja o documento de privacidade do projeto.</div>""")

        gr.HTML("""
        <div id="rodape">Serventia.ai · Tecnologia para serventias extrajudiciais ·
        <b>Versão de entrada</b></div>""")

    return demo


if __name__ == "__main__":
    app = construir_interface()
    app.launch(inbrowser=True, css=CSS)
