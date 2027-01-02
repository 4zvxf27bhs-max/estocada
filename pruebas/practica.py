import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    g=await b.new_page(viewport={'width':1280,'height':720}); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(AQUI.parent.joinpath('index.html').as_uri()); await g.wait_for_timeout(300); await g.screenshot(path='m.png')
    await g.evaluate("verVista('pvp')"); await g.click('#bModo'); await g.click('[data-modo=practica]'); await g.click('#jugar'); await g.wait_for_timeout(1500)
    print(await g.evaluate("[G.F.length,G.modo,G.F[0].dev]+''"))
    await g.keyboard.press('t'); await g.wait_for_timeout(200)
    print(await g.evaluate("""()=>{const [a,d]=G.F,o=[G.F.length,d.x|0,a.x|0];for(let k=0;k<2;k++){d.hp=10;d.inv=0;herir(d,a,10,1,d.x,d.y-40);for(let i=0;i<100;i++)paso();o.push('diana viva '+vivo(d)+d.hp)}
      a.x=3000;a.y=0;for(let i=0;i<120;i++)paso();o.push('jugador reaparece '+vivo(a)+' modo '+G.modo+' fin '+G.fin);d.x=d.px=a.x+150*a.cara;d.y=d.py=a.y;return o.join(' | ')}"""))
    await g.wait_for_timeout(700); await g.screenshot(path='pr.png')
    await g.keyboard.press('t'); print(await g.evaluate("G.F.length+' hud '+document.querySelectorAll('.pj').length"))
    await g.keyboard.press('Escape'); print(await g.evaluate("G.modo+$('#pista').hidden")); await g.click('#salir'); await g.click('#bModo'); await g.click('[data-modo=normal]'); await g.click('#jugar'); await g.wait_for_timeout(200)
    print(await g.evaluate("[G.F.length,G.practica,G.F[0].vidas,$('#pista').hidden]+''"))
    await b.close()
asyncio.run(main())
