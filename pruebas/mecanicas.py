import os
from pathlib import Path
AQUI=Path(__file__).resolve().parent; RAIZ=AQUI.parent.as_posix(); os.makedirs(AQUI/'capturas',exist_ok=True); os.chdir(AQUI/'capturas')
import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    g=await b.new_page(viewport={'width':1280,'height':720}); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(AQUI.parent.joinpath('index.html').as_uri()); await g.evaluate("verVista('pvp');elegirModo('personal')")
    print('\n'.join(await g.evaluate('''()=>{const o=[];const real=G.modo;G.modo='pausa';humanos=['k1','k2'];OP.total=4;TECLAS.k1.dash=['KeyL'];   // el juego ya no trae tecla de impulso
     const K=(c,v)=>{abajo[c]=v}; const run=n=>{for(let i=0;i<n;i++)paso()};
     const set=(d,ax=-50)=>{for(const k in abajo)abajo[k]=false;iniciar(false);G.intro=0;G.armas=[];G.faltan=-9999;G.F.length=2;const [a,b]=G.F;a.x=a.px=ax;b.x=b.px=ax+d;a.cara=1;b.cara=-1;a.y=b.y=0;run(5);return [a,b]};
     const tap=(c,n=2)=>{K(c,true);run(n);K(c,false)};
     let [a,b]=set(100);tap('KeyJ');run(25);o.push('golpe neutro -> hp '+b.hp+' (90)');
     [a,b]=set(100);K('Slash',true);run(20);tap('KeyJ');run(20);o.push('guardia misma altura -> hp '+b.hp+' arma a '+a.arma+' (100,true)');
     [a,b]=set(100);K('Slash',true);run(20);K('KeyW',true);run(12);K('KeyD',true);tap('KeyJ');K('KeyD',false);run(20);o.push('ataque alto vs guardia media -> '+b.hp+' (100)');
     [a,b]=set(100);tap('KeyJ');run(1);K('Slash',true);run(20);o.push('parada perfecta -> hp '+b.hp+' arma a '+a.arma+' paradas '+b.paradas+' (100,false,1)');
     [a,b]=set(100);tap('KeyJ');K('Period',true);run(20);o.push('choque -> '+a.hp+','+b.hp);
     [a,b]=set(100);K('KeyW',true);K('ArrowUp',true);run(15);K('ArrowUp',true);K('KeyW',false);run(15);K('KeyW',true);run(8);o.push('barrido -> arma b '+b.arma+' (true)');
     [a,b]=set(400);K('KeyK',true);run(5);tap('KeyJ');run(30);o.push('lanzar -> hp '+b.hp+' arma a '+a.arma+' (90,false)');
     [a,b]=set(110);K('KeyS',true);run(3);tap('Space');run(24);o.push('rueda a traves -> a.x '+(a.x|0)+' b.x '+(b.x|0)+' hp '+a.hp);
     [a,b]=set(900,-440);a.y=-142;run(5);K('KeyS',true);tap('Space');run(40);o.push('bajar plataforma -> y '+a.y+' (0)');
     [a,b]=set(60);a.x=b.x;a.y=-200;a.suelo=false;run(1);K('KeyS',true);tap('KeyJ');run(18);o.push('picada -> hp '+b.hp+' (90) vy '+a.vy.toFixed(1));
     [a,b]=set(900,-300);const y=a.y;let m=0;K('Space',true);for(let i=0;i<40;i++){paso();m=Math.min(m,a.y)};o.push('altura salto '+(m|0));
     [a,b]=set(300);K('KeyD',true);let i=0;for(;i<100&&a.hp===100&&b.hp===100;i++)paso();run(20);o.push('correr hacia hoja misma altura: '+a.hp+','+b.hp+' (100,100)');
     [a,b]=set(300);K('ArrowUp',true);K('KeyD',true);run(60);o.push('correr hacia hoja alta: '+a.hp+','+b.hp+' (100,100)');
     [a,b]=set(100);let n=0;while(b.vidas===3&&n<40){a.x=a.px=0;b.x=b.px=95;a.y=b.y=0;a.vx=b.vx=0;b.inv=0;b.est=a.est='libre';a.stop=b.stop=0;run(1);tap('KeyJ');run(26);n++}o.push('golpes para matar '+n+' (10)');
     const arr=(g,dy)=>{[a,b]=set(0);b.x=a.x+20;b.y=dy;b.suelo=false;b.vy=0;if(g){K('Slash',true);if(g>1)K('ArrowDown',true);run(1);b.gT=30;b.y=dy;b.vy=0}K('KeyW',true);tap('KeyJ');let mn=0;for(let i=0;i<22;i++){paso();mn=Math.min(mn,b.y)}return b.hp+' ymin '+(mn|0)};
     [a,b]=set(900);K('KeyK',true);run(5);K('KeyA',true);run(4);const i1=a.cara;K('KeyA',false);run(4);const i2=a.cara;K('KeyD',true);run(3);o.push('guardia gira: '+[i1,i2,a.cara,a.guardia]+' (-1,-1,1,true)');
     [a,b]=set(100);K('KeyK',true);run(20);K('KeyA',true);run(2);K('KeyA',false);tap('Period');run(20);o.push('cubierto de espaldas: '+a.hp+' (90)');
     [a,b]=set(900);a.y=-520;a.suelo=false;a.vy=0;run(1);K('KeyS',true);tap('KeyJ');K('KeyS',false);const vs=[];while(!a.suelo&&vs.length<80){paso();vs.push(a.vy.toFixed(0))}o.push('picada vel: '+vs.join(' ')+' y '+a.y);
     [a,b]=set(900);a.y=-520;a.suelo=false;a.vy=0;let nn=0;while(!a.suelo){paso();nn++}o.push('caida normal cuadros '+nn);
     [a,b]=set(900,-300);let mm=0;K('Space',true);run(14);K('Space',false);run(2);K('Space',true);for(let i=0;i<30;i++){paso();mm=Math.min(mm,a.y)}o.push('doble salto altura '+(mm|0));K('Space',false);run(3);K('Space',true);run(3);o.push('sin triple salto: vy '+a.vy.toFixed(1)+' suelo '+a.suelo);
     [a,b]=set(100);K('Slash',true);run(20);tap('KeyJ');run(18);K('Period',true);run(3);o.push('tras parar, cubrir+pegar lanza: arma b '+b.arma+' (false)');
     const lz=(desarm,just)=>{[a,b]=set(400);b.arma=!desarm;G.armas=[];if(!just)K('Slash',true);K('KeyK',true);run(12);tap('KeyJ');if(just){while(G.armas[0]&&G.armas[0].x<b.x-110)paso();K('Slash',true);}run(just?12:30);return 'hp '+b.hp+' arma '+b.arma};
     o.push('lanzada vs guardia: '+lz(0,0));o.push('lanzada vs sin arma a tiempo: '+lz(1,1));o.push('lanzada vs sin arma tarde: '+lz(1,0));
     [a,b]=set(60);b.arma=false;tap('KeyJ');run(1);K('Slash',true);run(12);o.push('robo: a '+a.arma+' b '+b.arma+' hp '+b.hp);
     [a,b]=set(55);a.arma=false;tap('KeyJ');run(20);o.push('puno hp '+b.hp+' (95)');
     const cg=(d,fn)=>{[a,b]=set(d,-700);if(fn)fn();K('KeyW',true);K('KeyD',true);K('KeyJ',true);let mx=0,c=0,n=0;for(;n<130;n++){paso();if(a.est==='carga'){c++;mx=Math.max(mx,a.vx)}}return 'cuadros '+c+' vmax '+mx.toFixed(1)+' a '+a.hp+(a.arma?' armado':' sin arma')+' b '+b.hp+' est '+a.est};
     o.push('carga vs parado (90): '+cg(400));o.push('carga vs guardia alta (100): '+cg(400,()=>{K('Slash',true);K('ArrowUp',true)}));o.push('carga vs agachado (100): '+cg(400,()=>K('ArrowDown',true)));
     o.push('carga vs guardia media (100): '+cg(400,()=>K('Slash',true)));
     [a,b]=set(1300,-700);K('KeyW',true);K('KeyD',true);K('KeyJ',true);run(25);const e1=a.est;K('KeyJ',false);run(2);const e2=a.est;run(14);o.push('soltar corta: '+[e1,e2,a.est]);
     [a,b]=set(900,-440);tap('KeyW',1);K('KeyW',true);K('KeyJ',true);run(30);o.push('quieto + mantener = golpe arriba, sin carga: '+a.est);
     const pl=(h)=>{[a,b]=set(900,-440);a.y=-330;a.suelo=false;run(1);K('KeyS',true);tap('KeyJ');if(h)K('Space',true);run(30);return a.y};o.push('picada sobre plataforma: '+pl(0)+' | manteniendo saltar: '+pl(1)+' (-142 | 0)');
     [a,b]=set(300,-300);a.x=-845;a.y=20;a.suelo=false;a.coyote=0;a.saltos=0;K('KeyD',true);run(12);const pp=a.pared;K('Space',true);run(2);o.push('pared '+pp+' -> vx '+a.vx.toFixed(1)+' vy '+a.vy.toFixed(1)+' saltos '+a.saltos);
     [a,b]=set(100);K('Slash',true);run(20);K('KeyS',true);run(6);tap('KeyJ');run(20);o.push('ataque bajo vs guardia media: '+b.hp+' (100)');
     [a,b]=set(60);a.x=b.x;a.y=-200;a.suelo=false;K('Slash',true);run(12);a.y=-200;a.vy=0;run(1);K('KeyS',true);tap('KeyJ');run(18);o.push('picada vs guardia: '+b.hp+' (100)');
     [a,b]=set(900);K('Slash',true);let hh=0;while(!b.agot&&hh<900){paso();hh++}o.push('sostener guardia: '+hh+' cuadros, est '+b.est);run(80);o.push('sigue presionado, sin guardia: '+b.guardia+' es '+(b.es|0));K('Slash',false);run(3);K('Slash',true);run(3);o.push('soltar y volver: '+b.guardia);
     [a,b]=set(100);K('Slash',true);run(12);let gg=0,rot=0;while(!rot&&gg<12){a.x=a.px=0;b.x=b.px=95;a.vx=b.vx=0;b.est=a.est='libre';a.stop=b.stop=0;tap('KeyJ');for(let i=0;i<24;i++){paso();if(b.queb)rot=1}gg++}o.push('golpes parados para romper: '+gg+' hp '+b.hp+' est '+b.est);K('Slash',false);b.x=a.x+95;a.est='libre';tap('KeyJ');run(15);o.push('castigo hp '+b.hp+' (90)');
     [a,b]=set(100);tap('KeyJ');run(1);K('Slash',true);run(10);o.push('parada perfecta energia '+(b.es|0));K('Slash',false);run(130);o.push('recarga '+(b.es|0));
     const al=(k)=>{let best=0,cu=0,lib=0;for(let d=80;d<340;d+=2){[a,b]=set(d);b.inv=0;if(k)K('KeyS',true);run(4);K('KeyJ',true);let i=0,h=0;for(;i<60;i++){paso();if(b.hp<100&&!h)h=i+1;if(!lib&&i>3&&a.est==='libre'&&d>300)lib=i+1}K('KeyJ',false);if(h){best=d;if(!cu)cu=h}}return 'alcance '+best+' pega en '+cu+' libre en '+lib};
     o.push('normal: '+al(0));o.push('agachado: '+al(1));
     const ds=(fn)=>{[a,b]=set(1500,-700);return fn()};
     o.push('impulso: '+ds(()=>{const x=a.x;tap('KeyL');run(9);return (a.x-x|0)+' est '+a.est+' vx '+a.vx.toFixed(1)}));
     o.push('doble toque: '+ds(()=>{tap('KeyD',3);run(3);K('KeyD',true);run(2);return a.est}));
     o.push('un toque no: '+ds(()=>{tap('KeyD',3);run(25);K('KeyD',true);run(2);return a.est}));
     o.push('impulso aereo: '+ds(()=>{K('Space',true);run(10);const y=a.y;tap('KeyL');run(6);const e=a.est,dy=a.y-y;run(40-20);tap('KeyL',1);return e+' dy '+dy.toFixed(1)+' segundo en el aire: '+a.est}));
     o.push('impulso + salto: '+ds(()=>{const x=a.x;K('KeyD',true);tap('KeyL',2);run(3);K('Space',true);run(1);while(!a.suelo)paso();return 'avanza '+(a.x-x|0)}));
     o.push('impulso + golpe: '+(()=>{[a,b]=set(230,-300);tap('KeyL',2);run(3);tap('KeyJ');run(14);return 'hp '+b.hp})());
     o.push('acertar y saltar: '+(()=>{[a,b]=set(80);K('KeyJ',true);run(9);K('KeyJ',false);K('Space',true);let n=0;while(a.suelo&&n<40){paso();n++}return 'en '+n+' cuadros'})());
     o.push('correr vel: '+ds(()=>{K('KeyD',true);let n=0;while(a.vx<8.3&&n<60){paso();n++}return a.vx.toFixed(1)+' en '+n}));
     o.push('carga larga: '+(()=>{[a,b]=set(300,-2300);b.y=-900;b.fuera=true;K('KeyW',true);K('KeyD',true);K('KeyJ',true);let c=0,x=a.x,m=0;for(let i=0;i<500&&!a.muerto;i++){if(sueloBajo(a.x+70,a.y)===null)K('Space',true);else if(a.suelo)K('Space',false);paso();if(a.est==='carga'){c++;m=a.x}}return c+' cuadros, de '+(x|0)+' a '+(m|0)})());
     o.push('carga: soltar '+(()=>{[a,b]=set(1500,-700);K('KeyW',true);K('KeyD',true);K('KeyJ',true);run(80);const e=a.est;K('KeyJ',false);run(2);return e+' -> '+a.est})());
     o.push('lanzada infinita: '+(()=>{[a,b]=set(1300,-700);a.y=0;K('KeyK',true);run(3);tap('KeyJ');let n=0;while(b.hp===100&&n<200){paso();n++}return 'pega a 1300 en '+n+' hp '+b.hp})());
     o.push('soltarla en el aire: '+(()=>{[a,b]=set(1300,-700);K('KeyK',true);run(3);tap('KeyJ');run(24);K('KeyJ',true);run(2);const w=G.armas[0],e=w.est;run(60);return e+' -> '+w.est+' x '+(w.x|0)+' hp b '+b.hp+' est a '+a.est})());
     o.push('espadas al inicio: '+(()=>{let L=[];for(let k=0;k<20;k++){iniciar(false);L.push(G.armas.length+(G.armas.every(w=>G.arena.plats.some(p=>p.y===w.y&&w.x>p.x&&w.x<p.x+p.w))?'':'MAL'))}OP.arena=0;iniciar(false);G.armas.length=2;G.F.forEach(f=>f.dev='k1');for(let i=0;i<1100;i++)paso();return L.join(' ')+' | repuestas '+G.armas.length})());
     o.push('arriba vs aire: '+arr(0,-110)); o.push('arriba vs guardia media: '+arr(1,-110)); o.push('arriba vs guardia baja: '+arr(2,-110));
     [a,b]=set(0,-440);b.y=-142;b.x=a.x+15;run(10);K('KeyW',true);tap('KeyJ');run(22);o.push('desde el piso a la plataforma: '+b.hp+' (90)');
     [a,b]=set(100);K('KeyW',true);tap('KeyJ');run(20);o.push('arriba a 100 de distancia no pega: '+b.hp);
     [a,b]=set(10);b.y=-190;b.suelo=false;K('ArrowDown',true);tap('Period');run(6);K('KeyW',true);tap('KeyJ');run(20);o.push('picada vs arriba: '+a.hp+','+b.hp);
     return o}''')))
    await g.evaluate("for(const k in abajo)abajo[k]=false;humanos=['k1'];OP.total=8;OP.vidas=1;G.modo='menu';jugar()")
    await g.wait_for_timeout(600);await g.keyboard.press('Escape');await g.wait_for_timeout(200)
    print(await g.evaluate("G.modo")); await g.keyboard.press('Enter'); print(await g.evaluate("G.modo+' '+calidad"))
    for i in range(500): 
      await g.evaluate("for(let i=0;i<60&&!G.fin;i++)paso()")
      if i==8: await g.wait_for_timeout(100); await g.screenshot(path='p.png')
      if await g.evaluate("G.fin"): break
    await g.wait_for_timeout(600); await g.screenshot(path='k.png'); await g.wait_for_timeout(4500); await g.screenshot(path='f.png'); print(await g.evaluate("G.modo"))
    await g.evaluate("OP.vidas=3;menu()"); await g.set_viewport_size({'width':700,'height':600}); await g.wait_for_timeout(200); await g.screenshot(path='s.png')
    await b.close()
asyncio.run(main())
