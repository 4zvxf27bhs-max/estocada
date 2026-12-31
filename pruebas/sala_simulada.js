{let L=0;const H=new Map();let q=0;window.requestAnimationFrame=f=>{const n=performance.now(),w=Math.max(0,L+1000/60-n);L=Math.max(n,L+1000/60);return setTimeout(()=>f(performance.now()),w)};}
// sala simulada: BroadcastChannel con retraso, envíos agrupados a 30/s y límite de 4 KB
(()=>{const LAT=()=>(+localStorage.lat||45)+Math.random()*20,id=Math.random().toString(36).slice(2,12),bc=new BroadcastChannel('sala');let mine={},peers=new Map(),hs=[],dirty=false,sucio=false,last=0,snap=[];window.MX=0;window.NS=0;
const mk=(p,pr,me)=>Object.freeze({peer:p,by:null,isMe:me,sameTab:me,kind:'viewer',guest:!me,presence:Object.freeze(pr),updatedAt:Date.now()});
const pub=()=>{snap=Object.freeze([mk(id,{...mine},true),...peers.values()]);if(!sucio){sucio=true;setTimeout(()=>{sucio=false;hs.forEach(h=>h({peers:snap,joined:[],left:[],updated:[]}))},8)}};
const send=()=>{const j=JSON.stringify(mine);MX=Math.max(MX,j.length);NS++;setTimeout(()=>bc.postMessage({p:id,j}),LAT())};
bc.onmessage=e=>{const d=e.data;if(d.bye){peers.delete(d.p);pub();return;}if(!peers.has(d.p))send();const o=peers.get(d.p);if(o&&d.n<o.n)return;peers.set(d.p,mk(d.p,JSON.parse(d.j),false));pub()};
setInterval(()=>{if(dirty){dirty=false;send()}},33);addEventListener('pagehide',()=>bc.postMessage({p:id,bye:1}));
window.claude={use:async n=>n!=='room'?null:(setTimeout(()=>{send();pub()},50),{peers:()=>snap,onPeers:h=>{hs.push(h);pub();return()=>{}},connected:()=>true,presence:async p=>{const m={...mine};for(const k in p)p[k]===null?delete m[k]:m[k]=p[k];if(JSON.stringify(m).length>4096)throw{code:'invalid_argument'};mine=JSON.parse(JSON.stringify(m));dirty=true;pub()}})};})();
