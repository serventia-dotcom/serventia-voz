// Service Worker — Serventia Áudio e Vídeo (PWA)
// Recebe o áudio compartilhado do WhatsApp/celular e guarda para o app pegar.

const CACHE = 'serventia-voz-v1';
const ATIVOS = ['index.html', 'manifest.json', 'icon-192.png', 'icon-512.png', 'icon-maskable.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ATIVOS)).catch(() => {}));
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(self.clients.claim());
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  // 1) Recebimento do arquivo compartilhado (Share Target)
  if (event.request.method === 'POST' && url.pathname.endsWith('/compartilhar')) {
    event.respondWith((async () => {
      try {
        const form = await event.request.formData();
        const file = form.get('arquivo');
        if (file) {
          const cache = await caches.open('compartilhado');
          await cache.put('/__ultimo_audio', new Response(file, {
            headers: {
              'Content-Type': file.type || 'application/octet-stream',
              'X-Nome': encodeURIComponent(file.name || 'audio_whatsapp.ogg'),
            },
          }));
        }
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
