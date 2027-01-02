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
    print(await g.evaluate("""()=>{const o=[];G.modo='pausa';humanos=['k1','k2'];OP.total=4;OP.arena=0;
     const K=(c,v)=>{abajo[c]=v},run=n=>{for(let i=0;i<n;i++)paso()};
     const set=(d,ax=-300,n=2)=>{for(const k in abajo)abajo[k]=false;iniciar(false);G.intro=0;G.armas=[];G.faltan=-9999;TECLAS.k9={izq:[],der:[],arr:[],aba:[],salto:[],atq:[],cub:[],dash:[]};G.F.forEach((f,i)=>{if(i>1)f.dev='k9';if(i>=n)f.fuera=true});const [a,b]=G.F;a.x=a.px=ax;b.x=b.px=ax+d;a.cara=1;b.cara=-1;a.y=b.y=0;run(5);return G.F};
     const tap=(c)=>{K(c,true);run(2);K(c,false)};
     let [a,v]=set(100);a.hp=30;darDon(a,'rayo');o.push('1 reliquia hp '+a.hp+'/'+hpMax(a));darDon(a,'huracan');darDon(a,'huracan');o.push('3 reliquias hp '+a.hp+' '+a.dones);
     a.inv=0;herir(a,v,10,1,a.x,-40);o.push('golpe con hp extra -> '+a.hp+' vx '+a.vx.toFixed(1));
     G.reg.muere=0;a.hp=5;a.inv=0;herir(a,v,10,1,a.x,-40);run(100);G.reg.muere=1;o.push('muere con la opción Caen: suelta '+G.rel.length+' '+G.rel.map(r=>r.k)+' vidas '+a.vidas);run(60);o.push('reaparece hp '+a.hp+' dones '+a.dones.length);
     v.x=G.rel[0].x;v.y=G.rel[0].y;run(3);o.push('otro la toma: '+v.dones+' hp '+v.hp);
     const emp=k=>{[a,v]=set(100);if(k)darDon(a,k);const x=v.x;tap('KeyJ');run(70);return (v.x-x|0)+' hp '+v.hp};
     o.push('empuje normal '+emp(null)+' | huracan '+emp('huracan')+' | gigante '+emp('gigante'));
     [a,v]=set(260);darDon(a,'huracan');let x=v.x;tap('KeyJ');run(50);o.push('rafaga a 260 sin tocar: '+(v.x-x|0)+' hp '+v.hp);
     let F=set(100,-300,4);[a,v]=F;F[2].x=F[2].px=-20;F[3].x=F[3].px=300;F[2].y=F[3].y=0;darDon(a,'meteoro');tap('KeyJ');run(12);o.push('meteoro '+F.map(f=>f.hp));
     F=set(100,-300,4);[a,v]=F;F[2].x=F[2].px=100;F[3].x=F[3].px=350;F[2].y=F[3].y=0;darDon(a,'rayo');tap('KeyJ');run(12);o.push('rayo '+F.map(f=>f.hp));
     [a,v]=set(500);darDon(a,'lluvia');tap('KeyJ');run(6);const nn=G.armas.length;run(40);o.push('lluvia espadas '+nn+' a 500: '+v.hp);
     [a,v]=set(600);darDon(a,'tiempo');G.t=PULSO*3-2;run(6);K('ArrowRight',true);x=v.x;run(40);o.push('tiempo: v avanza '+(v.x-x|0)+' lento '+v.lento);run(300);o.push('  despues lento '+v.lento);
     [a,v]=set(600);darDon(a,'caos');G.t=PULSO*3-2;run(6);K('ArrowRight',true);run(14);o.push('caos vx '+v.vx.toFixed(1));
     F=set(90,700,2);[a,v]=F;darDon(a,'gigante');a.y=-300;a.suelo=false;a.vy=8;let mn=0;for(let i=0;i<60;i++){paso();mn=Math.min(mn,v.y)}o.push('pisoton: hp '+v.hp+' salta '+(mn|0));
     [a,v]=set(1500,-700);darDon(a,'laser');tap('KeyJ');run(8);o.push('laser a 1500: '+v.hp);
     [a,v]=set(1500,-700);v.cara=-1;darDon(a,'laser');K('Slash',true);run(12);tap('KeyJ');run(8);o.push('laser cubierto: '+v.hp+' es '+(v.es|0));
     [a,v]=set(600);darDon(a,'iman');x=v.x;tap('KeyJ');run(20);o.push('iman: jalo '+(v.x-x|0));
     [a,v]=set(350);darDon(a,'huracan');tap('KeyJ');let my=0;for(let i=0;i<90;i++){paso();my=Math.min(my,v.y)}o.push('tornado a 350: hp '+v.hp+' altura '+(my|0));
     [a,v]=set(700,-600);darDon(a,'meteoro');tap('KeyJ');run(70);o.push('meteoro a 700: hp '+v.hp+' fen '+G.fen.length);
     F=set(100,-300,4);F.forEach(f=>f.fuera=false);F[2].hp=40;darDon(F[3],'rayo');G.F[1].inv=0;morir(F[1],1);o.push('una vida menos: '+F.map(f=>f.hp+'/'+hpMax(f)));run(80);o.push('reaparece con '+F[1].hp);morir(F[1],1);o.push('dos: '+F.map(f=>f.hp+'/'+hpMax(f)));iniciar(false);o.push('nueva partida '+G.F.map(f=>f.hp));
     const fila=(xs)=>{F=set(100,-700,4);F.forEach((f,i)=>{if(i){f.x=f.px=-700+xs[i-1];f.y=f.py=0;f.cara=-1}});return F};
     const hist=()=>G.textos.filter(t=>/ (BOL|TREN|TERR|BRO)/.test(t.s)).map(t=>t.s);
     F=fila([140,190,240]);K('KeyS',true);run(4);tap('KeyJ');let ms=new Set();for(let i=0;i<110;i++){paso();hist().forEach(z=>ms.add(z))}o.push('AGACHADO a 3: '+[...ms]+' | hp '+F.map(f=>f.hp)+' x '+F.map(f=>f.x|0));
     F=fila([150,560,0]);F[3].x=F[3].px=210;F[2].x=F[2].px=-500;K('KeyS',true);run(4);tap('KeyJ');ms=new Set();for(let i=0;i<110;i++){paso();hist().forEach(z=>ms.add(z))}o.push('  boliche a otro lejos: '+[...ms]+' hp '+F.map(f=>f.hp));
     F=fila([300,420,560]);K('KeyW',true);K('KeyD',true);K('KeyJ',true);ms=new Set();let pr=0;for(let i=0;i<75;i++){paso();pr=Math.max(pr,F[0].presos.length);hist().forEach(z=>ms.add(z))}K('KeyJ',false);run(60);o.push('CARGA a 3: '+[...ms]+' presos '+pr+' hp '+F.map(f=>f.hp));
     F=fila([300,520,800]);K('KeyK',true);run(3);tap('KeyJ');K('KeyK',false);ms=new Set();let nb=0;for(;nb<400&&!(F[0].arma&&nb>20);nb++){paso();hist().forEach(z=>ms.add(z))}o.push('LANZADA a 3: '+[...ms]+' hp '+F.map(f=>f.hp)+' regreso en '+nb+' arma '+F[0].arma);
     F=fila([300,2600,2650]);K('KeyK',true);run(3);tap('KeyJ');K('KeyK',false);run(60);o.push('lanzada a 1: hp '+F[1].hp+' sigue '+G.armas.map(w=>w.est+(w.x|0)));
     F=fila([-10,14,300]);F[0].y=-250;F[0].suelo=false;K('KeyS',true);tap('KeyJ');ms=new Set();for(let i=0;i<90;i++){paso();hist().forEach(z=>ms.add(z))}o.push('PICADA a 2 y uno a 300: '+[...ms]+' hp '+F.map(f=>f.hp));
     humanos=[];OP.total=8;const T=[];let mx=0,mu=0,ah=0,to=0;const mm={},c={};for(let k=0;k<24;k++){iniciar(false);let i=0;for(;i<40000&&!G.fin;i++){const vv=G.F.map(vivo);paso();G.F.forEach((f,j)=>{if(!isFinite(f.x+f.y+f.hp))throw 'nan';if(vv[j]&&!vivo(f)){to++;if(f.y>CFG.AGUA)ah++}mx=Math.max(mx,f.dones.length);if(f.multi){mm[f.multi]=(mm[f.multi]||0)+1;f.multi=0}})}T.push(i/60|0);const w=G.F.find(f=>!f.fuera);mu+=w?w.dones.length:0}
     o.push('8 bots: '+T.sort((p,q)=>p-q)+' | max reliquias '+mx+' ganador promedio '+(mu/24).toFixed(1)+' multiples '+JSON.stringify(mm)+' ahogados '+ah+'/'+to);
     return o.join('\\n')}"""))
    await g.evaluate("""()=>{humanos=['k1'];OP.total=6;OP.arena=0;iniciar(false);ir('juego');G.intro=0;G.modo='pausa';document.querySelector('#pausa').hidden=true;TECLAS.k9={izq:[],der:[],arr:[],aba:[],salto:[],atq:[],cub:[],dash:[]};G.armas=[];G.faltan=-9999;G.F.forEach((f,i)=>{if(i)f.dev='k9';f.x=f.px=-560+i*210;f.y=f.py=0;f.cara=1});
      const L=['rayo','huracan','meteoro','lluvia','caos'];for(let i=1;i<6;i++)for(let j=0;j<i;j++)darDon(G.F[i],L[(j+i)%5]);G.F[5].dones[0]='gigante';hudDones(G.F[5]);soltarReliquia(-560,0,false,'meteoro',0);
      for(let i=0;i<120;i++)paso();document.querySelector('#aviso').replaceChildren();}"""); await g.wait_for_timeout(200); await g.screenshot(path='q1.png')
    await g.evaluate("""()=>{const F=G.F;F[0].dones=['laser','meteoro','huracan'];F[0].hp=300;F[0].x=-300;F[1].x=-200;F[1].dones=[];F[2].x=60;F[2].y=0;F[2].dones=[];F[3].x=300;F[3].dones=[];F[4].x=520;F.forEach(f=>{f.inv=0;f.px=f.x});for(let i=0;i<20;i++)paso();abajo.KeyJ=true;for(let i=0;i<9;i++)paso();document.querySelector('#aviso').replaceChildren();}"""); await g.wait_for_timeout(100); await g.screenshot(path='q2.png')
    await g.evaluate("abajo.KeyJ=false;G.F.forEach(f=>{f.dones=['rayo','meteoro','huracan','lluvia'];f.vidas=9;f.dev=f.i?null:'k1'});G.modo='juego'")
    print(await g.evaluate("new Promise(r=>{let n=0,t0=performance.now();const f=()=>{n++;const d=performance.now()-t0;d>5000?r('6 con 4 reliquias fps '+(n/d*1000).toFixed(1)):requestAnimationFrame(f)};f()})"))
    await b.close()
asyncio.run(main())
