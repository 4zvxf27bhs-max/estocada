import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    c=await b.new_context(viewport={'width':1280,'height':720}); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(AQUI.parent.joinpath('index.html').as_uri()); await g.evaluate("verVista('pvp');elegirModo('caos')")
    T=g.locator('.tecla'); msg=g.locator('#mapaMsg'); names=T.all_text_contents
    print(await names())
    await T.nth(5).click(); await g.wait_for_timeout(100); await g.screenshot(path='r.png'); await g.keyboard.press('ShiftLeft'); print(await msg.text_content())
    await T.nth(4).click(); await g.keyboard.press('w'); print(await msg.text_content())
    await T.nth(6).click(); await g.keyboard.press('Enter'); print(await msg.text_content()); await g.keyboard.press('Escape')
    await T.nth(6).click(); await g.keyboard.press('p'); print(await msg.text_content(), await names(), await g.evaluate('humanos+G.modo'))
    # control simulado: reasignar ataque al boton 5
    await g.evaluate("window.B=Array.from({length:16},()=>({pressed:false}));navigator.getGamepads=()=>[{buttons:B,axes:[0,0]}]")
    await T.nth(15).click(); await g.evaluate("B[5]={pressed:true}"); await g.wait_for_timeout(100); await g.evaluate("B[5]={pressed:false}")
    print(await msg.text_content(), await g.evaluate('JSON.stringify(PAD)+humanos'))
    await g.reload(); print('tras recargar', await names())
    await g.keyboard.press('Enter'); await g.wait_for_timeout(200)
    print(await g.evaluate("G.intro=0;G.F.length=1;abajo.ShiftLeft=true;for(let i=0;i<4;i++)paso();abajo.ShiftLeft=false;G.F[0].est"))
    await g.keyboard.press('p'); print('P asignada no pausa:',await g.evaluate("G.modo"))
    await g.keyboard.press('Escape'); await g.click('#salir'); await g.click('#mapaRes'); print(await names())
    await b.close()
asyncio.run(main())
