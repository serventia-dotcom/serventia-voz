# Serventia Voz

Transcrição de áudio e vídeo para cartórios, com pré-minuta de ata notarial.

- Site (Cloudflare Pages): https://serventia-voz.pages.dev/ — pasta `site/`
- Servidor (Cloudflare Worker): `backend/worker.js` — banco D1 `serventia-voz-db`
- O `index.html` é **gerado** por `python build_html.py` (marca em `brand.py`). Não edite à mão.

## Publicar
- Site: `wrangler pages deploy site --project-name serventia-voz`
- Servidor (dentro de `backend/`): `wrangler deploy`

Segredos (Mercado Pago, Transkriptor, Auphonic, Resend) ficam só no Cloudflare
(`wrangler secret put NOME`), nunca neste repositório.
