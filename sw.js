const C="monea-v2",F=["./","index.html","style.css","app.js","manifest.json","favicon.png"];
self.oninstall=e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()));
self.onactivate=e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("monea-")&&x!==C).map(x=>caches.delete(x)))));
self.onfetch=e=>{if(e.request.method==="GET")e.respondWith(fetch(e.request).then(r=>{if(r.ok){const x=r.clone();caches.open(C).then(c=>c.put(e.request,x))}return r}).catch(()=>caches.match(e.request)))};
