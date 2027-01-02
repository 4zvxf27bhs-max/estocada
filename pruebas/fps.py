import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    g=await b.new_page(viewport={'width':1280,'height':720}); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(AQUI.parent.joinpath('index.html').as_uri()); await g.evaluate("verVista('pvp');elegirModo('caos')"); await g.click('#jugar'); await g.wait_for_timeout(500)
    print(await g.evaluate("['corte','golpe','puno','choque','bloqueo','parada','desarme','salto','salto2','caer','pisada','rodar','lanzar','clavar','tomar','muerte','agua','aparecer','cuenta','inicio','victoria'].map(n=>{try{Snd.fx(n,0);return 1}catch(e){return n+e}}).join()"))
    print(await g.evaluate("new Promise(r=>{let n=0,t0=performance.now();const f=()=>{n++;const d=performance.now()-t0;d>8000?r('fps '+(n/d*1000).toFixed(1)+' t='+G.t+' calidad '+calidad):requestAnimationFrame(f)};f()})"))
    await b.close()
asyncio.run(main())
