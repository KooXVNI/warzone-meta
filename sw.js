// Warzone Meta: funcționare offline.
// Pagina și datele (meta, patch-uri) se iau întâi de pe internet, ca să vină mereu ultima versiune;
// fără internet se folosește ultima copie salvată.
const CACHE = 'wzmeta-v3';
const CORE = ['./', 'index.html', 'manifest.webmanifest', 'data/meta.json', 'data/patches.json', 'data/crazy.json', 'data/camos.json',
  'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Iconițele: din memorie.
  if (url.pathname.endsWith('.png')) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
    return;
  }

  // Restul (pagina, datele): întâi de pe internet, altfel din memorie.
  const key = req.mode === 'navigate' ? 'index.html' : url.pathname.replace(/^.*?\/(data\/[^/]+|[^/]+)$/, '$1');
  e.respondWith(fetch(req).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
    return r;
  }).catch(() => caches.match(key).then(hit => hit || caches.match(req))));
});
