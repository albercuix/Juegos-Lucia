// Juegos de Lucía: funciona sin conexión
const CACHE='juegos-0d85423050';
const FILES=["./", "index.html", "jugar.html", "manifest.webmanifest", "fonts/fonts.css", "fonts/Andika-400.woff2", "fonts/Andika-700.woff2", "fonts/Baloo2-500.woff2", "fonts/Baloo2-700.woff2", "fonts/Baloo2-800.woff2", "fonts/Fredoka-500.woff2", "fonts/Fredoka-600.woff2", "fonts/Fredoka-700.woff2", "fonts/LilitaOne-400.woff2", "fonts/Nunito-600.woff2", "fonts/Nunito-800.woff2", "fonts/Nunito-900.woff2", "icons/apple-touch-icon.png", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "juegos/aprender-a-leer/index.html", "img/aprender-a-leer.jpg", "juegos/sumas/index.html", "img/sumas.jpg", "juegos/tren/index.html", "img/tren.jpg", "juegos/avion-lucia/index.html", "img/avion-lucia.jpg", "juegos/gatitos/index.html", "img/gatitos.jpg", "juegos/entretenimiento/index.html", "img/entretenimiento.jpg", "juegos/aviones/index.html", "img/aviones.jpg", "juegos/colorear/index.html", "img/colorear.jpg", "games.js"];
self.addEventListener('install',e=>{
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch',e=>{
  const r=e.request;
  if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>hit||fetch(r).then(res=>{
    if(res.ok){const copy=res.clone();caches.open(CACHE).then(c=>c.put(r,copy))}
    return res;
  }).catch(()=>r.mode==='navigate'?caches.match('index.html'):Response.error())));
});
