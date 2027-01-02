import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows'])
    c=await b.new_context(viewport={'width':1280,'height':720}); await c.add_init_script(path=str(AQUI/'sala_simulada.js'))
    A=await c.new_page(); B=await c.new_page(); D=await c.new_page()
    for n,g in (('A',A),('B',B),('D',D)):
      g.on('pageerror',lambda e,n=n:print('ERR',n,e)); await g.goto('http://localhost:8123/index.html'); await g.evaluate("verVista('pvp');elegirModo('caos')")
    await A.wait_for_timeout(800)
    await A.fill('#nick','Brayan'); await A.click('text=Crear sala'); await A.wait_for_timeout(400)
    await B.screenshot(path='n0.png')
    await B.fill('#nick','Luis'); await B.click('text=Entrar con'); await D.fill('#nick','ana<b>'); await D.click('text=Entrar con'); await A.wait_for_timeout(500)
    print('A:',await A.text_content('#lineaTx')); print('B:',await B.text_content('#lineaTx')); print('humanos',await A.evaluate("humanos.map(nomDev)+''"))
    await A.screenshot(path='n1.png')
    await A.evaluate("OP.total=4"); await A.click('#jugar'); await A.wait_for_timeout(2600)
    print('B empezo',await B.evaluate("[G.modo,G.cliente,red.yo,G.F.map(f=>f.nom)]+''"),'| D',await D.evaluate("[G.modo,red.yo]+''"))
    # aislar: bots fuera
    await A.evaluate("G.F[3].x=-2300;G.F[3].dev='k9';TECLAS.k9={izq:[],der:[],arr:[],aba:[],salto:[],atq:[],cub:[],dash:[]};G.F[1].x=-300;G.F[1].y=0;G.F[0].x=-60;G.F[0].y=0;G.F[0].cara=-1;G.F[2].x=700"); await A.wait_for_timeout(700)
    dif="(async()=>1)"
    async def pos(): 
      a=await A.evaluate("[G.F[1].x,G.F[1].y,G.F[1].est,G.F[0].hp,G.F[1].hp]"); q=await B.evaluate("[G.F[1].x,G.F[1].y,G.F[1].est,G.F[0].hp,G.F[1].hp]"); return a,q
    print('quieto',await pos())
    await B.keyboard.down('a'); await B.wait_for_timeout(500); print('corriendo',await pos()); await B.keyboard.up('a'); await B.wait_for_timeout(600); print('paro',await pos())
    await B.keyboard.down('d'); await B.wait_for_timeout(330); await B.keyboard.up('d'); await B.keyboard.press('Space'); await B.wait_for_timeout(900); print('salto',await pos())
    await A.evaluate("G.F[0].x=G.F[1].x+100;G.F[0].y=0;G.F[1].cara=1;G.F[0].inv=0"); await B.wait_for_timeout(500); await B.evaluate("G.F[1].cara=1"); 
    await B.keyboard.press('j',delay=15); await B.wait_for_timeout(700); print('B pega a A (90):',await pos())
    await A.evaluate("G.F[0].x=G.F[1].x+90;G.F[0].cara=-1;G.F[1].inv=0"); await A.wait_for_timeout(300); await A.keyboard.press('j',delay=30); await A.wait_for_timeout(180); e=await pos(); await A.wait_for_timeout(700); print('A pega a B:',e,await pos())
    x0=(await pos())[0][0]
    await B.evaluate("TECLAS.k1.dash=['KeyL']"); await B.keyboard.press('l',delay=15); await B.wait_for_timeout(600); print('impulso red, host movio',(await pos())[0][0]-x0, await pos())
    # combate libre medido
    await A.evaluate("G.F[3].dev=null")
    for k in range(14):
      for key in ('d','j','a','Space','k','j'):
        await B.keyboard.down(key); await B.wait_for_timeout(70); 
      for key in ('d','a','Space','k','j'): await B.keyboard.up(key)
    await B.screenshot(path='n2.png'); await A.screenshot(path='n3.png')
    await A.evaluate("G.F.forEach(f=>{f.vidas=3;f.fuera=false;if(f.muerto)f.muerto=1});"); await A.wait_for_timeout(400); await A.evaluate("for(const k of ['gigante','lluvia','rayo','laser'])darDon(G.F[1],k);darDon(G.F[0],'huracan');darDon(G.F[0],'meteoro');anunciarReliquia();anunciarReliquia()"); await B.wait_for_timeout(700)
    print('reliquias en B:',await B.evaluate("G.F.map(f=>f.dones.length+':'+f.hp)+' anun '+G.anun.map(q=>q.k)+' partes HUD '+document.querySelectorAll('.dones b').length"),'| A',await A.evaluate("G.F.map(f=>f.dones.length+':'+f.hp)+''")); await B.screenshot(path='n5.png')
    for k in range(10):
      await B.keyboard.press('j',delay=40); await A.keyboard.press('j',delay=40); await B.wait_for_timeout(120)
    await A.evaluate("G.F.forEach(f=>{f.dones=[]});G.F[0].x=-500;G.F[0].y=0;G.F[0].cara=1;G.F[0].hp=99;[1,2,3].forEach((i)=>{const f=G.F[i];if(f.muerto||f.fuera){f.fuera=false;f.muerto=0;f.vidas=2}f.hp=99;f.x=-500+130+i*45;f.y=0;f.inv=0;f.est='libre'})"); await A.wait_for_timeout(250); await A.keyboard.down('s'); await A.wait_for_timeout(120); await A.keyboard.press('j',delay=40); await A.wait_for_timeout(420); print('boliche en linea A',await A.evaluate("G.F.map(f=>[f.x|0,f.hp].join(':'))+''"),'B',await B.evaluate("G.F.map(f=>[f.x|0,f.hp].join(':'))+' textos '+G.textos.map(t=>t.s)")); await A.keyboard.up('s')
    await A.keyboard.press('j',delay=40); await B.wait_for_timeout(330); print('fen en B',await B.evaluate('G.fen.length'),'armas',await B.evaluate('G.armas.length')); await B.screenshot(path='n6.png')
    print('hp A',await A.evaluate("G.perd+','+G.elim+' '+G.F.map(f=>f.hp+'/'+hpMax(f))"),'| B',await B.evaluate("G.perd+','+G.elim+' '+G.F.map(f=>f.hp+'/'+hpMax(f))"))
    print('max bytes',await A.evaluate('MX'),'envios A',await A.evaluate('NS'),'B',await B.evaluate('NS'))
    print('fps B',await B.evaluate("new Promise(r=>{let n=0,t0=performance.now();const f=()=>{n++;const d=performance.now()-t0;d>2000?r(n/d*1000|0):requestAnimationFrame(f)};f()})"))
    await A.evaluate("G.F.slice(1).forEach(f=>{f.vidas=1});G.F[2].hp=1;"); await D.close(); await A.wait_for_timeout(500); print('D se fue, dev:',await A.evaluate("G.F.map(f=>f.dev)+''"))
    await A.evaluate("for(const f of G.F.slice(1)){f.vidas=1;morir(f,1)}"); await A.wait_for_timeout(4500)
    print('fin',await A.evaluate("G.modo+' '+$('#ganador').textContent"),'|',await B.evaluate("G.modo+' '+$('#ganador').textContent+' revancha oculta '+$('#revancha').hidden")); await B.screenshot(path='n4.png')
    await A.click('#revancha'); await A.wait_for_timeout(1000); print('revancha B',await B.evaluate("G.modo+' '+G.F.length"))
    await A.close(); await B.wait_for_timeout(700); print('anfitrion se fue:',await B.evaluate("G.modo+' '+red.rol+' '+$('#lineaTx').textContent"))
    await b.close()
import subprocess,sys,time
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','--directory',str(AQUI.parent)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
try: asyncio.run(main())
finally: srv.terminate()
