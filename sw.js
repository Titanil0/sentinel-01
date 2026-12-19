/* SENTINEL-01 service worker — cache statique uniquement. */
'use strict';
const CACHE='sentinel-01-v3-11-static';
const ASSETS=['./','./index.html','./manifest.webmanifest','./icon.svg','./privacy.html','./terms.html'];
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(ASSETS)).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',event=>{
  const req=event.request;
  if(req.method!=='GET')return;
  const url=new URL(req.url);
  if(url.origin!==self.location.origin)return;
  event.respondWith(caches.match(req).then(cached=>cached||fetch(req).then(response=>{
    if(response.ok && response.type==='basic'){const copy=response.clone();caches.open(CACHE).then(cache=>cache.put(req,copy));}
    return response;
  }).catch(()=>req.mode==='navigate'?caches.match('./index.html'):new Response('Ressource indisponible hors ligne.',{status:503,headers:{'content-type':'text/plain; charset=utf-8'}}))));
});
