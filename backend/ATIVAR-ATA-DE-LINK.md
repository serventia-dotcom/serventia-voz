# Ativar a "Ata de vídeo de rede social ou página" (por link)

O que a função faz: o escrevente cola um link (Instagram, TikTok, YouTube, Facebook, X,
Kwai ou qualquer página). O servidor abre o link num navegador da nuvem, tira a foto da
página inteira, guarda o texto e o código-fonte, registra data e hora pelo relógio do
servidor e calcula o hash SHA-256 de cada peça. Se houver vídeo:

- YouTube, Google Drive, Dropbox, OneDrive: transcreve direto pelo link (Transkriptor).
- Instagram, TikTok, Facebook e outros: o servidor procura o arquivo do vídeo na página
  (e na versão "incorporável" da postagem), baixa, o navegador calcula o hash e transcreve.
- Se o site não liberar o vídeo: o escrevente baixa no celular (ou grava a tela) e envia
  o arquivo na mesma tela. Ele entra na mesma ata, com hash.

Custo para o cliente: 1 minuto do saldo por captura (MIN_POR_CAPTURA em worker.js) +
a duração do vídeo transcrito, como nos áudios.

## O que muda na publicação do Worker (uma vez só)

1. O Worker agora usa o navegador do Cloudflare (Browser Rendering). Já está no
   `wrangler.jsonc` (`"browser": { "binding": "BROWSER" }` e `nodejs_compat`).
   No plano gratuito do Workers são 10 minutos de navegador por dia (cada captura usa
   uns 10 a 20 segundos, ou seja, umas 30 a 60 capturas por dia). No plano pago
   (US$ 5/mês) são 10 horas por mês incluídas.
2. Antes de publicar, instale a biblioteca do navegador, na pasta `backend`:

       npm.cmd install
       npx.cmd wrangler deploy

Não precisa de chave nova nem de mudança no banco de dados.

## Limites conhecidos

- Conteúdo que só abre com login (perfil fechado, grupo, stories, direct) não aparece.
- Instagram e TikTok mudam o site com frequência; quando o vídeo não for achado, o
  caminho é enviar o arquivo.
- Páginas muito longas: a foto vai até 12.000 pixels de altura.
