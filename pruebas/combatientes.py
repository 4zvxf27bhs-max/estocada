import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    g=await b.new_page(viewport={'width':1280,'height':720}); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(AQUI.parent.joinpath('index.html').as_uri()); await g.evaluate("verVista('pvp');elegirModo('caos')")
    for hs in ("[]","['k1']","['k1','k2']"):
      for n in range(1,9):
        await g.evaluate(f"menu();humanos={hs};plazas()"); await g.click(f'.seg[data-op=total] button:nth-child({n})')
        if hs=="['k1']" and n==1: await g.wait_for_timeout(200); await g.screenshot(path='m.png')
        await g.click('#jugar')
        print(hs,n,'->',await g.evaluate("""()=>{const r=G.F.length+(G.practica?' solo/práctica':'');G.modo='pausa';let i=0;if(!G.practica){humanos=[];G.F.forEach(f=>f.dev=null);G.intro=0;for(;i<40000&&!G.fin;i++)paso();}else for(;i<300;i++)paso();G.modo='menu';return r+(G.fin?' termina '+(i/60|0)+'s':'')}"""))
    await b.close()
asyncio.run(main())
