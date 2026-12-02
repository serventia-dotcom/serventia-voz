// Service Worker — Serventia Áudio e Vídeo (PWA)
// Recebe os arquivos compartilhados pelo celular (um áudio, ou a conversa inteira exportada do WhatsApp)
// e guarda para o app pegar.

const CACHE = 'serventia-voz-v3';
const ATIVOS = ['index.html', 'manifest.json', 'jszip.min.js', 'icon-192.png', 'icon-512.png', 'icon-maskable.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ATIVOS)).catch(() => {}));
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== CACHE && k !== 'compartilhado') await caches.delete(k);
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  // 1) Recebimento do arquivo compartilhado (Share Target)
  if (event.request.method === 'POST' && url.pathname.endsWith('/compartilhar')) {
    event.respondWith((async () => {
      try {
        const form = await event.request.formData();
        const files = form.getAll('arquivo').filter((f) => f && typeof f !== 'string');
        const cache = await caches.open('compartilhado');
        for (let i = 0; i < files.length; i++) {
          const file = files[i];
          await cache.put('/__compartilhado/' + i, new Response(file, {
            headers: {
              'Content-Type': file.type || 'application/octet-stream',
              'X-Nome': encodeURIComponent(file.name || ('arquivo-' + (i + 1))),
            },
          }));
        }
        await cache.put('/__compartilhado/lista', new Response(JSON.stringify({ n: files.length }),
          { headers: { 'Content-Type': 'application/json' } }));
      } catch (e) { /* ignora */ }
      return Response.redirect(new URL('index.html?compartilhado=1', self.location).href, 303);
    })());
    return;
  }

  // 2) Estáticos do próprio site: rede primeiro, cache como reserva.
  //    (Não intercepta chamadas ao Worker, que é outro domínio.)
  if (event.request.method === 'GET' && url.origin === self.location.origin) {
    event.respondWith(
      fetch(event.request).catch(() =>
        caches.match(event.request).then((r) => r || caches.match('index.html'))
      )
    );
  }
});
