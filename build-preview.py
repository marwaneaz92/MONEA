# Builds preview.html: the real app inlined into one file.
import base64
r=lambda f:open(f,encoding="utf-8").read()
h=r("index.html").replace('<link rel="manifest" href="manifest.json">','').replace('<link rel="stylesheet" href="style.css">','<style>'+r("style.css")+':root{color-scheme:light}</style>')
h=h.replace('</title>','</title><meta name="claude:search" content="MONEA is a personal budget app. Record income, expenses, savings, loans and monthly bills, with history, backup and twelve languages.">')
h=h.replace('src="favicon.png"','src="data:image/png;base64,'+base64.b64encode(open("favicon.png","rb").read()).decode()+'"')
h=h.replace('<script src="app.js"></script>','<script>'+r("app.js").replace('"serviceWorker" in navigator&&!window.Capacitor','false')+'</script>')
open("preview.html","w",encoding="utf-8").write(h)
