# -*- coding: utf-8 -*-
"""
Integração com a API do Transkriptor (https://developer.transkriptor.com).
Base: https://api.tor.app/developer   |   Auth: Authorization: Bearer {api_key}
Chave da API em: https://app.transkriptor.com/account

Recursos usados:
  • Transcrição de arquivo local (upload presigned) e por URL (YouTube/Drive/Dropbox)
  • Idioma (BCP-47, ex.: pt-BR) e Serviço (Standard = transcrição, Subtitle = legenda)
  • Resultado com tempos (StartTime, ms) e locutor (Speaker: SPK_1...)
  • Listar os arquivos da conta (Get Files)
  • Exportação nativa: DOCX, PDF, SRT, TXT (com locutores e tempos)
"""

import os
import time
import tempfile
import requests

BASE = "https://api.tor.app/developer"


def _headers(api_key):
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def _pegar_order_id(dados):
    return dados.get("order_id") or dados.get("orderId") or dados.get("id")


# ------------------------------------------------------------------ upload
def _obter_upload_url(api_key, file_name):
    r = requests.post(f"{BASE}/transcription/local_file/get_upload_url",
                      headers=_headers(api_key), json={"file_name": file_name}, timeout=30)
    r.raise_for_status()
    d = r.json()
    return d["upload_url"], d["public_url"]


def _enviar_arquivo(upload_url, caminho):
    with open(caminho, "rb") as f:
        r = requests.put(upload_url, data=f, timeout=600)
    r.raise_for_status()


def _iniciar_local(api_key, public_url, language, service):
    r = requests.post(f"{BASE}/transcription/local_file/initiate_transcription",
                      headers=_headers(api_key),
                      json={"url": public_url, "language": language, "service": service},
                      timeout=30)
    r.raise_for_status()
    return _pegar_order_id(r.json())


def _iniciar_url(api_key, url, language, service):
    r = requests.post(f"{BASE}/transcription/url",
                      headers=_headers(api_key),
                      json={"url": url, "language": language, "service": service},
                      timeout=30)
    r.raise_for_status()
    return _pegar_order_id(r.json())


# ------------------------------------------------------------------ resultado
def _obter_conteudo(api_key, order_id):
    r = requests.get(f"{BASE}/files/{order_id}/content",
                     headers=_headers(api_key), timeout=30)
    r.raise_for_status()
    return r.json()


def _mmss(ms):
    s = int((ms or 0) / 1000)
    return f"{s // 60:02d}:{s % 60:02d}"


def formatar(content, com_tempo=True):
    """Transforma os segmentos do Transkriptor em texto com tempo e locutor."""
    linhas = []
    mapa_locutor = {}
    for seg in content or []:
        spk = seg.get("Speaker") or ""
        if spk and spk not in mapa_locutor:
            mapa_locutor[spk] = f"Locutor {len(mapa_locutor) + 1}"
        rotulo = mapa_locutor.get(spk, "")
        tempo = f"[{_mmss(seg.get('StartTime', 0))}] " if com_tempo else ""
        prefixo = f"{rotulo}: " if rotulo else ""
        texto = (seg.get("text") or "").strip()
        if texto:
            linhas.append(f"{tempo}{prefixo}{texto}")
    return "\n".join(linhas).strip()


# ------------------------------------------------------------------ principal
def transcrever(api_key, arquivo=None, url=None, language="pt-BR", service="Standard",
                com_tempo=True, timeout=900, intervalo=6, on_status=None):
    """Transcreve um arquivo local OU um link. Retorna (texto, order_id)."""
    if url:
        order_id = _iniciar_url(api_key, url, language, service)
    elif arquivo:
        upload_url, public_url = _obter_upload_url(api_key, os.path.basename(arquivo))
        _enviar_arquivo(upload_url, arquivo)
        order_id = _iniciar_local(api_key, public_url, language, service)
    else:
        raise ValueError("Informe um arquivo ou uma URL.")

    if not order_id:
        raise RuntimeError("O Transkriptor não retornou um identificador (order_id).")

    inicio = time.time()
    while time.time() - inicio < timeout:
        dados = _obter_conteudo(api_key, order_id)
        status = (dados.get("status") or "").lower()
        if status == "completed":
            texto = formatar(dados.get("content", []), com_tempo)
            if not texto:
                raise RuntimeError("Transcrição concluída, mas sem texto (áudio sem fala?).")
            return texto, order_id
        if status in ("failed", "error", "cancelled"):
            raise RuntimeError(f"O Transkriptor não conseguiu transcrever (status: {status}).")
        if on_status:
            on_status(status or "processando")
        time.sleep(intervalo)

    raise TimeoutError("Tempo esgotado esperando o Transkriptor concluir a transcrição.")


# ------------------------------------------------------------------ listar arquivos da conta
def listar_arquivos(api_key):
    """Lista os arquivos da conta Transkriptor. Retorna linhas [nome, data]."""
    r = requests.get(f"{BASE}/files", headers=_headers(api_key), timeout=30)
    r.raise_for_status()
    dados = r.json()
    itens = dados if isinstance(dados, list) else (
        dados.get("files") or dados.get("data") or dados.get("results") or [])
    linhas = []
    for it in itens:
        if not isinstance(it, dict):
            continue
        nome = (it.get("file_name") or it.get("name") or it.get("title")
                or it.get("fileName") or "(sem nome)")
        data = (it.get("created_at") or it.get("createdAt") or it.get("date")
                or it.get("created") or "")
        linhas.append([nome, str(data)[:10]])
    return linhas


# ------------------------------------------------------------------ exportação nativa
def exportar(api_key, order_id, export_type="pdf", com_locutor=True, com_tempo=True,
             destino=None):
    """Exporta a transcrição no formato nativo do Transkriptor (docx, pdf, srt, txt).
    Retorna o caminho do arquivo baixado."""
    payload = {
        "export_type": export_type,
        "include_speaker_names": com_locutor,
        "include_timestamps": com_tempo,
        "merge_same_speaker_segments": True,
        "is_single_paragraph": False,
        "paragraph_size": 4,
    }
    r = requests.post(f"{BASE}/files/{order_id}/content/export",
                      headers=_headers(api_key), json=payload, timeout=60)
    r.raise_for_status()
    dados = r.json()

    destino = destino or os.path.join(tempfile.gettempdir(),
                                      f"transkriptor_{order_id}.{export_type}")
    url = dados.get("presignedUrl") or dados.get("presigned_url") or dados.get("url")
    if url:
        binario = requests.get(url, timeout=180)
        binario.raise_for_status()
        with open(destino, "wb") as f:
            f.write(binario.content)
    else:
        conteudo = dados.get("content") or ""
        with open(destino, "w", encoding="utf-8") as f:
            f.write(conteudo)
    return destino
