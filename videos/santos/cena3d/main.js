import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {FXAAShader} from 'three/addons/shaders/FXAAShader.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {c01,ez,mix,seg,ui,box,std,cyl} from './lib.js';import * as O from './santos.js';import {prepara} from './novo.js';import TT from './tempos.js';
const W=1920,H=1080,rd=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rd.setSize(W,H);rd.localClippingEnabled=true;rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;rd.toneMapping=THREE.ACESFilmicToneMapping;document.body.prepend(rd.domElement);
const cam=new THREE.PerspectiveCamera(35,W/H,.5,1900),rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:0}),comp=new EffectComposer(rd,rt),rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const ao=new GTAOPass(rp.scene,cam,W,H);ao.updateGtaoMaterial({radius:1.6,distanceExponent:1.3,thickness:1.2,scale:1.3,samples:9});comp.addPass(ao);{const f=function(){const c=this._visibilityCache;this.scene.traverse(o=>{if((o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))&&o.visible){o.visible=false;c.push(o)}})};if(ao._overrideVisibility)ao._overrideVisibility=f;else ao.overrideVisibility=function(){const c=this._visibilityCache;this.scene.traverse(o=>{c.set(o,o.visible);if(o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))o.visible=false})}}rd.domElement.style.filter='saturate(1.2) contrast(1.04)';const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.22,.5,.92);comp.addPass(bl);comp.addPass(new OutputPass());{const fx=new ShaderPass(FXAAShader);fx.material.uniforms.resolution.value.set(1/W,1/H);comp.addPass(fx)}ao.setSize(720,405);
const V=(...a)=>new THREE.Vector3(...a);
// ── tempos por palavra ──
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9 -]/g,''),WW=TT.w.map(([w,t])=>[nz(w),t]);
const at=(p,b=1)=>{const q=nz(p).split(' '),t0=TT.inicio[b-1]-.05;for(let i=0;i<WW.length;i++)if(WW[i][1]>=t0&&q.every((x,j)=>WW[i+j]&&WW[i+j][0]===x))return WW[i][1];throw Error('sem palavra: '+p)};
const B=n=>TT.inicio[n-1],FIM=TT.fim+4;window.FIM=FIM;
// ── cenas ──
const lz={};const G=(k,f)=>lz[k]||(lz[k]=f());
const LT=()=>G('lo',O.lote),OR=()=>G('or',O.orla),EP=()=>G('ep',O.esponja),CO=()=>G('co',O.colchao),SA=()=>G('sa',O.sala),PT=()=>G('pt',O.perto),PI=()=>G('pi',O.pilha),QU=()=>G('qu',O.quadro),PS=()=>G('ps',O.pisa);
// ── interface ──
ui('vin','').style.opacity=1;const L={};const el=(id,cls,h,col)=>{let e=L[id];if(!e){e=L[id]=ui(cls,h);e._h=h;if(col)e.style.setProperty('--c',col)}if(e._h!==h){e.innerHTML=h;e._h=h}return e};
const fio=(t,a,b,d=.28)=>Math.min(seg(t,a,a+d),1-seg(t,b-d,b)),pv=V();
const put=(e,x,y,o)=>{e.style.left=x+'px';e.style.top=y+'px';e.style.opacity=o};
const pin=(id,h,col,x,y,z,t,a,b,dx=0,dy=0)=>{const o=fio(t,a,b);const e=el(id,'lb',h,col);if(o<=0)return;pv.set(x,y,z).project(cam);put(e,(pv.x*.5+.5)*W+dx,(-pv.y*.5+.5)*H+dy,o)};
const txt=(id,cls,h,x,y,t,a,b,col)=>{const o=fio(t,a,b);const e=el(id,cls,h,col);if(o>0)put(e,x,y,o);return e};
const stp=(id,h,t,a,b)=>{const e=el(id,'st',h);e.style.opacity=fio(t,a,b,.2)},ilu=(t,a,b)=>{el('ilu','src','Ilustração fora de escala').style.opacity=.8*fio(t,a,b)};
const dim=(id,x,y0,y1,k,o)=>{const e=el(id,'dim','');pv.set(x,y0,0).project(cam);const a=(-pv.y*.5+.5)*H,l=(pv.x*.5+.5)*W;pv.set(x,y1,0).project(cam);put(e,l,a,o);e.style.height=Math.max(0,((-pv.y*.5+.5)*H-a)*ez(k))+'px'};
const pop=(e,q)=>{e.style.transform=`translate(-50%,-50%) scale(${mix(1.5,1,ez(q))})`};
const look=(p,q,f=35)=>{cam.fov=f;cam.position.copy(p);cam.lookAt(q);cam.updateProjectionMatrix();cam.updateMatrixWorld()},lk=(a,b,k)=>a.clone().lerp(b,k);
// keys: [t,pos,alvo]
const trk=(t,ks,f=35)=>{let i=0;while(i<ks.length-2&&t>ks[i+1][0])i++;const a=ks[i],b=ks[i+1]||a,k=ez(seg(t,a[0],b[0]));look(lk(V(...a[1]),V(...b[1]),k),lk(V(...a[2]),V(...b[2]),k),f)};
let S,sh=0,bs=.22,ex=1;
const reset=()=>{for(const k in L)L[k].style.opacity=0;sh=0;bs=.12;ex=1};
const T=[],shot=(t0,f)=>T.push([t0,f]);
const us=(m,...a)=>{S=m.S;m.upd(...a);return m};const lw=(m,...a)=>us(m(),...a);
const kf=(t,...p)=>{let i=0;if(t<=p[0][0])return p[0][1];while(i<p.length-1&&t>p[i+1][0])i++;if(i==p.length-1)return p[i][1];return mix(p[i][1],p[i+1][1],ez(seg(t,p[i][0],p[i+1][0])))};

const Y='#ffcb2e',AZ='#3cc7ee',RD='#ff5a36';
const clock=(id,h,x,y,t,a,b)=>{const e=txt(id,'num',h,x,y,t,a,b);e.style.color=Y;return e};
const hln=(id,p1,p2,h,k,o,dy=60,col='#fff')=>{const a=V(...p1).project(cam),b=V(...p2).project(cam),x0=(a.x*.5+.5)*W,y0=(-a.y*.5+.5)*H,x1=(b.x*.5+.5)*W,y1=(-b.y*.5+.5)*H,L=Math.hypot(x1-x0,y1-y0),an=Math.atan2(y1-y0,x1-x0);const e=el(id,'hl','');e.style.background=col;e.style.width=L*k+'px';e.style.left=(x0+x1)/2-L*k/2+'px';e.style.top=(y0+y1)/2-3+'px';e.style.transform=`rotate(${an}rad)`;e.style.opacity=o;const q=el(id+'t','num',h);put(q,(x0+x1)/2,(y0+y1)/2+dy,o*c01(k*2-1));q.style.fontSize='76px';q.style.color=col};
const Yw=2.5; // topo do caixão boiando
const mar=(cx,cz,L=88,B=12)=>(d,i)=>{const u=(d[0]+NOW*.5)%1,sd=i%2?1:-1;return i%3==0?[cx-L/2-u*34,.05,cz+d[1]*(B+u*16),(1-u)*(.5+d[3])]:[cx+(d[0]-.5)*L,.05,cz+sd*(B/2+.3+u*1.6),(1-u)*(.35+d[3]*.5)]};let NOW=0;
const rbz=(cx,cz)=>[[cx+64,cz-9,.12,1,[cx+43,Yw,cz-4]],[cx+64,cz+9,-.12,1,[cx+43,Yw,cz+4]],[cx-10,cz+13,1.35,.9],[cx-30,cz-13,-1.4,.9],[cx-54,cz,0,1]];
const BSh=o=>({...o});
const pz=(k,a,b)=>[mix(a[0],b[0],k),mix(a[1],b[1],k)];

const u=(t,a,b)=>ez(seg(t,a,b)),num=(id,h,x,y,t,a,b,c=Y)=>{const e=txt(id,'num',h,x,y,t,a,b);e.style.color=c;return e};
const A=.05; // inclinação desenhada (um pouco maior que a real)
const PR={vg:1,mc:1,es:1,sap:0,pe:1};
const lay=(t,a,b,x=15)=>{pin('l1','Areia firme',Y,x,-5,1,t,a,b);pin('l2','Argila mole',AZ,x,-17,1,t,a+.3,b);pin('l4','Mais argila',AZ,x,-39,1,t,a+.6,b);pin('l5','Solo firme','#ff9a4a',x,-60,1,t,a+.9,b)};
// ═════════ 1
shot(0,t=>{lw(LT,t,{...PR,ab:1,ang:A*(1-.15*u(t,0,6)),y:.55*u(t,0,6),ex:.55*u(t,0,6),c2:0});trk(t,[[0,[-13,5,24],[0,6,0]],[2.2,[-16,11,46],[0,13,0]],[6.1,[-26,28,98],[0,25,0]]],42);num('a1','17 andares',1500,300,t,.9,3.1);num('a2','Com gente dentro',1380,300,t,4.3,6)});
shot(6.05,t=>{lw(LT,t,{...PR,ab:1,ang:A*.85,y:.5,ex:.5});trk(t,[[6,[-3,17,17],[-1,16,-1]],[8.7,[2,31,17],[0,31,-1]]],40)});
shot(8.7,t=>{const d=.25+.55*u(t,9,15.5);lw(PT,t,{dl:d,dr:d,pe:1,mao:1,se:1,st:1});trk(t,[[8.7,[-9,4.5,15],[-1,2.6,0]],[15.6,[5,3.2,13],[0,2.9,0]]],44);num('mm',`+ ${Math.floor(mix(0,9,seg(t,10.8,15.4)))} mm`,960,170,t,10.8,15.5)});
shot(15.6,t=>{lw(LT,t,{ang:A,pm:u(t,16,17.4),it:0,n2:0});trk(t,[[15.6,[-46,14,112],[0,26,0]],[19,[-34,12,100],[-2,25,0]]],40);if(t>17.5)hln('h2',[-8.75,.3,1.4],[-6,.3,1.4],'2 metros',u(t,17.5,18),fio(t,17.5,18.95),70,RD)});
shot(18.9,t=>{lw(LT,t,{ang:A,ef:u(t,18.9,21)});trk(t,[[18.9,[-38,-4,92],[-2,-6,0]],[22.9,[-30,-12,104],[-2,-10,0]]],44);num('nf','Não funcionou',1400,300,t,21.1,22.9,RD)});
shot(22.9,t=>{const k=u(t,26.3,27.4);lw(PT,t,{dl:.5,dr:.5+.5*k,fi:k,se:1});trk(t,[[22.9,[-10,6,17],[0,3.4,0]],[27.9,[3,5,15],[0,4,2]]],44);num('pq','Milhares de toneladas',960,170,t,24.6,26.9)});
shot(27.9,t=>{lw(OR,t,{a0:.06,k:1.25});trk(t,[[27.9,[-120,34,70],[-20,20,-26]],[32.4,[-40,30,96],[10,20,-26]]],44);num('n3','Mais de 300 prédios tortos',960,160,t,29.2,32.3)});
shot(32.4,t=>{lw(LT,t,{ang:A,nv:-A*.9,ag:1,n2:.03});trk(t,[[32.4,[-18,24,110],[-8,20,0]],[35.7,[-12,-28,104],[-6,-28,0]]],42)});
// ═════════ 2
shot(35.68,t=>{const y=-.5-9.6*u(t,36,43.6);lw(LT,t,{p:0,pz:[0,{y}],fu:[0,{y:y-.4,la:0}],pd:.2,pe:0,n2:0,nv:0});trk(t,[[35.7,[22,9,34],[9,4,0]],[40,[2,1,36],[9,-2,0]],[46,[-2,-2,40],[8,-4,0]]],46);pin('ar','Areia firme',Y,0,-5,1,t,38.6,45.9);num('10m','10 metros',520,300,t,40.4,45.9)});
shot(45.95,t=>{lw(OR,t,{nas:seg(t,46.3,52),k:0});trk(t,[[45.9,[-90,16,84],[0,18,-26]],[52.7,[20,46,104],[0,20,-26]]],46);num('dec','Anos 40 a 70',960,160,t,47.6,52.4)});
shot(52.6,t=>{lw(LT,t,{nv:0,n2:0});trk(t,[[52.6,[-14,4,30],[0,0,0]],[57.3,[-10,.5,25],[0,-.6,0]]],40);const k=u(t,52.8,53.6);dim('d2',-8.4,0,-2,k,fio(t,52.8,57.3));num('d2t','Menos de 2 m',500,690,t,53.2,57.3)});
shot(57.3,t=>{lw(LT,t,{nv:0,n2:0});trk(t,[[57.3,[-16,6,46],[0,2,0]],[61.8,[-34,26,124],[0,22,0]]],42);const k=u(t,59.4,60.6);dim('d55',-9,55,0,k,fio(t,59.4,61.9));num('d55t','55 m',700,330,t,59.9,61.9)});
shot(61.9,t=>{lw(LT,t,{nv:0,n2:0,ag:t>67});trk(t,[[61.9,[-30,14,112],[0,8,0]],[66.6,[-18,-10,84],[0,-14,0]],[73,[-6,-16,76],[2,-17,0]],[76,[-8,-30,128],[2,-34,0]],[81.6,[10,-24,146],[2,-30,0]]],42);pin('l1','Areia firme',Y,15,-5,1,t,62.6,78.6);pin('l2','Argila mole e encharcada',AZ,15,-17,1,t,67.2,78.6);pin('l5','Solo firme: 50 m','#ff9a4a',20,-58,1,t,74.4,78.6);pin('l6','Rocha: mais de 70 m',RD,20,-80,1,t,76.6,78.6);num('tp','Só uma tampa',960,170,t,79.5,81.5)});
// ═════════ 3
shot(81.55,t=>{lw(EP,t,u(t,85.6,91));trk(t,[[81.5,[-16,9,22],[0,3.4,0]],[86.4,[-9,8,20],[0,3.2,0]],[91.3,[9,6.5,18],[0,2.5,0]]],40)});
shot(91.25,t=>{const k=u(t,94,98);lw(LT,t,{y:-1.5*k,b1:u(t,92.5,95),ag:1});trk(t,[[91.2,[-28,4,96],[0,-4,0]],[101.9,[22,-4,88],[0,-6,0]]],42);ilu(t,94,101.9);num('mc5','0,5 cm por ano',1430,230,t,98.5,100.5);num('mc6','Às vezes 1,5 cm',1430,230,t,100.55,101.9,RD)});
shot(101.9,t=>{lw(LT,t,{p:0,ob:seg(t,101.9,105.5),oy:.9*u(t,104,107),sap:0,pe:9,nv:0});trk(t,[[101.9,[-26,8,36],[0,5,-4]],[107.4,[-16,10,32],[0,5,-4]]],44)});
shot(107.4,t=>{lw(LT,t,{p:0,ob:1,ro:t>107.9,oy:.25,pe:9,nv:0});sh=.05*(1-seg(t,107.9,109));trk(t,[[107.4,[2,3,9],[5,2.2,.6]],[113.6,[8.5,2.8,7.5],[5,2,.6]]],40);num('rp','O pilar quebrava',960,170,t,108.3,110.6,RD);num('rf','Pilares mais fortes?',960,170,t,111,113.5)});
shot(113.6,t=>{lw(LT,t,{p:0,ob:1,oy:.6,pe:9,nv:0,ag:1,b1:u(t,114.5,117)});trk(t,[[113.6,[-16,4,36],[0,3,0]],[118.6,[-8,-14,70],[0,-13,0]]],42);num('ec','O problema era o chão',960,170,t,115.9,118.5)});
shot(118.6,t=>{const k=u(t,119.5,125.8);lw(LT,t,{y:-2*k,ang:A*u(t,126.8,128.6),nv:0,ny:-2*k,b1:1,b2:1});trk(t,[[118.6,[-40,14,104],[-8,14,0]],[126.4,[-26,16,104],[-8,16,0]],[129.5,[-14,18,92],[-4,18,0]]],42);ilu(t,120,129.4);num('ig','Por igual, ninguém percebe',960,140,t,123.6,126.3);num('pqe','Por que entortaram?',960,140,t,126.7,129.3,RD)});
// ═════════ 4
shot(129.45,t=>{const v=t>134;const k=u(t,141.6,146);lw(LT,t,{y:-.8*u(t,130.4,133),b1:u(t,130.3,133),...(v?{nv:-A*1.1*k,ny:-.8*u(t,135,137)-.0,b2:u(t,135,137)}:{}),ang:A*1.1*k,ag:t>136?1:0});trk(t,[[129.4,[20,12,92],[0,10,0]],[134,[6,10,100],[-4,8,0]],[137,[-10,-2,74],[-10,-7,0]],[141.4,[-10,-4,66],[-10,-9,0]],[144,[-10,16,118],[-10,16,0]],[146.1,[-10,18,110],[-10,20,0]]],42);ilu(t,131,146);pin('dd','Peso dos dois',RD,-10,-9,1.5,t,138.6,142.6);pin('am','Afunda mais',RD,-10,-9,1.5,t,142.7,146)});
shot(146,t=>{lw(CO,t,u(t,146.2,147.8));trk(t,[[146,[-4,6,13],[0,3.2,0]],[149.1,[2.5,5,10.5],[0,3.2,0]]],40)});
shot(149.05,t=>{lw(OR,t,{k:1.5,a0:.06});trk(t,[[149,[-140,24,74],[-60,20,-26]],[158.4,[60,32,84],[20,18,-26]]],46);num('319','319 prédios inclinados',960,160,t,153.9,158.3)});
shot(158.4,t=>{lw(OR,t,{k:1.4,a0:.06});trk(t,[[158.4,[20,5,30],[-4,20,-26]],[163.3,[6,6,26],[-12,22,-26]]],50);num('sr','Sem risco imediato',960,160,t,158.9,161,'#fff');num('mx','Mas alguns ainda se mexem',960,160,t,161.3,163.3,RD)});
shot(163.3,t=>{lw(LT,t,{ab:1,ang:A,nv:-A,n2:0});trk(t,[[163.3,[-10,14,28],[-1,18,0]],[167.3,[6,40,30],[-2,38,0]]],42)});
// ═════════ 5
shot(167.22,t=>{lw(SA,t,{a:.075,mo:1,tz:t>169.6,mx:mix(-4.5,-2.4,u(t,168,171)),mr:-.9});trk(t,[[167.2,[3,3.4,17],[0,2.1,0]],[173.9,[-1.5,3,12],[-1.4,2.1,0]]],44);num('tt','Tontura',1400,250,t,170.6,173.8)});
shot(173.9,t=>{lw(SA,t,{a:.075,pt:u(t,174.5,176),mo2:0,ba:0});trk(t,[[173.9,[2,2.8,10],[1,2.1,-3]],[176.6,[1,2.6,8],[.5,2.1,-4]]],46);num('pc','A porta anda sozinha',960,170,t,174.4,176.5)});
shot(176.6,t=>{lw(SA,t,{a:.075,cal:u(t,177.6,178.5),ba:seg(t,176.7,177.6)});trk(t,[[176.6,[-3,2.6,9],[-.2,1.1,1]],[179.2,[-4.5,1.6,7],[-.6,.9,1]]],42)});
shot(179.15,t=>{lw(SA,t,{a:.075,piso:u(t,180,184),mo2:0,mo:1,mx:-4,mr:0});trk(t,[[179.1,[4,4.4,16],[0,1.6,0]],[186.2,[-3,3.4,14.5],[0,1.6,0]]],44);num('pr','Chão reto, prédio torto',960,150,t,182,186)});
shot(186.1,t=>{lw(SA,t,{a:.075,piso:1,mo:1,mo2:1,mx:-1.9,mr:1.57});trk(t,[[186.1,[2,3.2,13],[0,2.1,-2]],[190.8,[.4,2.9,5],[0,2.4,-9]]],46)});
shot(190.75,t=>{lw(LT,t,{ang:A*.75,pm:u(t,193.6,195),it:t>197.2,nv:0,n2:0});trk(t,[[190.7,[30,16,100],[0,24,0]],[196.8,[-26,24,86],[-2,28,0]],[198.5,[-10,5,34],[0,3,0]]],42);num('77','1977',1450,220,t,191.6,193.6);num('120','1,20 m fora do prumo',960,220,t,194.6,197);num('int','Interditado',960,170,t,197.1,198.4,RD)});
shot(198.4,t=>{lw(OR,t,{k:1.3,a0:.06});trk(t,[[198.4,[60,8,60],[0,16,-26]],[205.5,[16,5,38],[0,20,-26]]],46)});
shot(205.5,t=>{lw(LT,t,{ang:A,n2:.03});trk(t,[[205.5,[34,4,64],[4,18,0]],[209.5,[-20,22,104],[6,26,0]]],44);num('nm','Núncio Malzoni',960,150,t,207,209.4)});
// ═════════ 6
shot(209.5,t=>{const q=u(t,214.8,218.6);lw(LT,t,{ang:A*.6*q,n2:.02*q,pm:t>216?u(t,216,217.5):0,y:-.8*q,b1:q});trk(t,[[209.5,[-16,26,118],[8,26,0]],[214.4,[20,20,112],[8,24,0]],[219.2,[-24,22,90],[0,24,0]]],42);num('67','1967',1560,220,t,212.4,214.6);num('71','4 anos depois',1480,220,t,215,218.8)});
shot(219.2,t=>{lw(LT,t,{ang:A*.8,ef:seg(t,222,228)});trk(t,[[219.2,[-30,4,54],[-3,2,0]],[223.5,[-16,-2,40],[-5,-6,0]],[229.4,[-20,-26,104],[-3,-26,0]]],42);num('78','1978',1480,220,t,219.6,221.8);pin('ef','Estacas finas',Y,-7,-20,1,t,224,229.3,-180)});
shot(229.4,t=>{lw(LT,t,{ang:A*(.8+.2*u(t,229.6,232)),ef:1});trk(t,[[229.4,[-26,6,96],[0,18,0]],[232.1,[-22,4,74],[0,12,0]],[236,[-12,1.6,28],[0,1,0]],[239.3,[-10,1.6,27],[0,1,0]]],42);num('nv','O prédio não voltou',960,160,t,229.8,231.9,RD);if(t>233){hln('h7',[-6,-.3,1],[6,-.3,1],'70 cm',u(t,233,234.5),fio(t,233,239.2),120,Y)}});
shot(239.25,t=>{lw(LT,t,{ang:A,pm:u(t,240,241.5),ef:1});trk(t,[[239.2,[-22,8,60],[0,10,0]],[242.3,[-22,46,52],[-3,44,0]]],44);num('2mt','2 metros no topo',1400,230,t,240.9,242.3,RD)});
shot(242.25,t=>{lw(PS,t,u(t,242.3,243.8));trk(t,[[242.2,[-20,16,112],[0,27,0]],[246.2,[12,18,104],[0,28,0]]],42);pin('p1','2 m',Y,-21,60,0,t,243,246.1);pin('p2','Torre de Pisa: 4 m',RD,15,61,0,t,244,246.1)});
shot(246.15,t=>{lw(LT,t,{ang:A,pe:3,n2:.03});trk(t,[[246.1,[-20,3,17],[-4,2.6,0]],[251.9,[-24,3,26],[0,9,0]]],46);num('usp','3 professores da USP',960,160,t,246.9,251.6)});
shot(251.9,t=>{const k=u(t,253.6,256);lw(LT,t,{ang:A,sap:0,y:5*k});trk(t,[[251.9,[-30,10,92],[0,18,0]],[257.1,[-16,4,82],[0,16,0]]],42);ilu(t,253.4,257);num('tc','Tirar o prédio do chão',960,140,t,254,257)});
// ═════════ 7
shot(257.03,t=>{const y=-54.5*seg(t,264.3,277.6)-.4;const on=t>262.2;lw(LT,t,{ang:A,pz:on?[{y},{y}]:0,fu:on?[{y:y-.3,la:1},{y:y-.3,la:1}]:0,pd:t>264?.2:undefined,y:t<261?2.6*Math.sin(3.14*seg(t,257.6,261)):0,sap:t>261});trk(t,[[257,[-24,8,74],[0,14,0]],[261.6,[-30,8,62],[0,8,0]],[264.5,[-30,6,52],[0,4,0]],[268.6,[-14,-6,64],[0,-8,0]],[272,[-6,-20,84],[0,-20,0]],[278.3,[4,-32,118],[0,-34,0]]],44);num('cn','Um chão novo',960,150,t,261.5,264);lay(t,268.8,278.2,18);num('55f','55 metros de fundura',620,200,t,267.4,271,Y)});
shot(278.2,t=>{const a=t<281,y=-54.9;lw(LT,t,{ang:A,fu:[{y,la:1},{y,la:1,cc:t>285.3?mix(-54.8,-.3,u(t,285.3,290)):undefined,cn:t>285.3&&t<290}],c3:t>281.5&&t<285.2});trk(t,[[278.2,[14,-15,22],[9.2,-17,0]],[285.2,[6,-18,24],[9.2,-18,0]],[287,[2,-26,86],[7,-28,0]],[290.2,[6,-20,106],[4,-24,0]]],42);pin('lg','Líquido grosso',Y,9.2,-18,1.7,t,281,285.1,260);pin('ct','Concreto de baixo para cima','#fff',10.4,-40,1.7,t,286,290.1,260)});
shot(290.2,t=>{lw(LT,t,{ang:A,es:1,c1:t>293.3});trk(t,[[290.2,[22,-8,120],[0,-10,0]],[293.3,[-14,-4,96],[0,-6,0]],[298,[-10,4,60],[0,4,0]]],42);pin('pn','Pernas novas',Y,9.2,-20,2,t,290.6,293.2,0);pin('ps','O peso desce aqui',RD,-5,9,2.5,t,294,298,-240)});
// ═════════ 8
shot(298.03,t=>{lw(LT,t,{ang:A*.5,es:1,vg:seg(t,300.6,305.6),pe:1});trk(t,[[298,[-26,9,34],[0,3,-4]],[305.5,[-15,6,22],[0,2,-4]],[312.2,[13,3,24],[0,0,-3]]],46);num('7v','7 vigas de concreto',960,150,t,301.8,305.4);pin('tm','A mesa',Y,0,1.05,0,t,306.6,312,0,0);pin('pe1','As pernas',AZ,9.2,-3,2,t,308.2,312,0)});
shot(312.15,t=>{lw(LT,t,{ang:A*.3,es:1,vg:1,mc:seg(t,312.3,314.6),pe:1});trk(t,[[312.1,[-10,4,15],[0,3,-3]],[314.9,[-3,3,10],[2,2.9,-3]]],48);num('14','14 macacos hidráulicos',960,150,t,312.8,314.9)});
shot(314.85,t=>{const d=.25+.35*(.5-.5*Math.cos((t-314.8)*1.8));lw(PT,t,{dl:d,dr:d,cl:0});trk(t,[[314.8,[-10,3,9],[-4.6,1.7,0]],[319.2,[-7,2.6,8],[-4.6,1.7,0]]],40);num('900','Até 900 toneladas',1300,200,t,317.6,319.2)});
shot(319.15,t=>{lw(PI,t,seg(t,319.2,322.6),.2+.5*u(t,322.3,323.8));trk(t,[[319.1,[-50,20,62],[0,16,0]],[324.1,[38,24,70],[0,18,0]]],44);num('600','= 600 carros',960,120,t,321.3,324)});
shot(324.05,t=>{const k=seg(t,326.4,333);lw(LT,t,{ang:A*.5,es:1,vg:1,mc:1,ex:.04,c1:t<327.5,c2:t>326.4?Math.max(.02,k):0,sap:1});trk(t,[[324,[-14,7,38],[0,5,0]],[329,[14,4,40],[2,3,0]],[333.5,[18,-22,112],[2,-22,0]]],44);pin('ca','Caminho antigo',RD,-5,-4,2.5,t,324.3,327.3,-240);pin('cv','Caminho novo','#38e07a',9.2,-14,2.6,t,329.5,333.4,200)});
shot(333.45,t=>{const k=u(t,334.4,336.4);lw(LT,t,{ang:A*.5,es:1,vg:1,mc:1,sap:t<334.9,y:.25*k,ex:.25*k,pe:1});if(t>334.7)sh=.05*(1-seg(t,334.8,335.6));trk(t,[[333.4,[-13,1,20],[-3,0,0]],[338.5,[-9,2,24],[0,1,0]]],44);num('crt','Ligação cortada',960,160,t,335,338.3,RD)});
shot(338.45,t=>{lw(LT,t,{ang:A*.5,ab:1,es:1,vg:1,mc:1,sap:0,y:.3,ex:.3});trk(t,[[338.4,[-16,4,26],[0,3,0]],[342.5,[-28,20,90],[0,20,0]],[345.7,[-8,22,44],[0,24,0]]],44);num('14m','Apoiado em 14 macacos',960,140,t,340.6,343)});
// ═════════ 9
shot(345.68,t=>{lw(LT,t,{...PR,ang:A,y:.3+.2*u(t,346,350),ex:.4});trk(t,[[345.7,[20,3,24],[0,4,-2]],[350.6,[26,18,70],[0,14,0]]],46);num('2j','2 de janeiro de 2001',960,150,t,346,349.8)});
shot(350.55,t=>{const k=u(t,352.9,354.6);lw(PT,t,{dl:.4,dr:.4+.9*k,fi:k,pe:0,nv:t>355?1:0});trk(t,[[350.5,[-7,6,18],[0,3.6,0]],[357.6,[4,5.4,17],[0,3.6,0]]],44);num('tor','Torto, tudo bem',960,160,t,351,352.8,'#fff');num('trc','Torcido, não',1480,160,t,353,355.3,RD)});
shot(357.5,t=>{lw(PT,t,{dl:.6,dr:.6,cl:1,mo:[1.75,mix(1.5,.06,u(t,359.6,361))]});trk(t,[[357.5,[-3,2.6,18],[0,2.5,0]],[362,[1.5,2.3,15.5],[0,2.4,0]]],40);num('2mm','2 milímetros',960,180,t,358,362)});
shot(362,t=>{const k=u(t,362.2,364.4);lw(PT,t,{dl:.5,dr:.5+.6*k,fi:k});sh=.03*k;trk(t,[[362,[3,6,21],[0,5.2,4]],[365.2,[0,6,16.5],[0,6.2,4]]],42)});
shot(365.2,t=>{const k=u(t,366,372);lw(LT,t,{...PR,ang:A*(1-.6*k),y:.3+.5*k,ex:.5,pe:0});trk(t,[[365.2,[-9,3.6,21],[0,3.5,0]],[372.8,[9,5,26],[0,5,0]]],46);pin('mt','Muito','#38e07a',-7.5,6.5,1.5,t,368.4,372.7,-60);pin('mn','Menos',Y,0,6.5,1.5,t,370.4,372.7);pin('qn','Quase nada',RD,7.5,6.5,1.5,t,371.4,372.7,60)});
shot(372.75,t=>{lw(QU,t,.16*(1-u(t,373.6,376.6)));trk(t,[[372.7,[-5,2.6,27],[0,1.9,0]],[377.8,[5,2.6,24],[0,1.9,0]]],38)});
const cic=(t,a,p)=>{const n=Math.max(0,(t-a)/p),i=Math.floor(n),f=n-i;return{d:.25+.33*(i+ez(c01(f*2.6))),f,i}};
shot(377.75,t=>{const c=cic(t,382.9,t<388?5.2:3),i2=t<388?c:(()=>{const q=cic(t,388,2.95);q.d+=.33;q.i+=1;return q})();const r=i2.f>.66?1:0;const d=t<382.9?.25+.33*u(t,378.6,381):i2.d;const nc=t<382.9?99:99;lw(PT,t,{dl:d,dr:d,pe:1,mao:1,rec:t>383?.12*Math.sin(3.14*c01((i2.f-.62)/.38)):0,fol:i2.f<.4?.3:0});trk(t,[[377.7,[-9,3.4,10],[-4,2.2,0]],[383,[-6,4,11],[-2.4,2.4,0]],[393.5,[2,4.4,13.5],[-1,3,0]]],44);num('pq2','Só alguns centímetros',960,150,t,380.9,382.9);const f=i2.f,w=f<.36?'Empurra':f<.66?'Calça':'Encolhe';if(t>383)num('cy',w,960,150,t,382.9,393.4,f<.36?'#38e07a':f<.66?Y:AZ)});
shot(393.4,t=>{const d=1.2;lw(PT,t,{dl:d,dr:d,se:1,al:t>396});trk(t,[[393.4,[-7,1,9],[-3.6,-.6,1]],[398.8,[1,1.4,10],[-2,-.4,1]]],42);num('sn','Sensores',960,160,t,394,396.6);num('al','Peso demais aqui',960,160,t,396.8,398.7,RD)});
shot(398.75,t=>{const d=.2+1.3*u(t,400.5,405.8);lw(PT,t,{dl:d,dr:d,tf:1});trk(t,[[398.7,[-14,2,11],[-8.6,.9,2]],[406,[-11,2.6,11],[-8,1.6,2]]],42);num('af','Água, luz e telefone',1180,180,t,399,402.6)});
shot(405.9,t=>{const k=u(t,406,420);lw(LT,t,{...PR,ang:A*.85*(1-k)+.0,y:.5+.3*k,ex:.6,pm:1,n2:.03});trk(t,[[405.9,[-34,14,98],[-2,22,0]],[411.4,[-24,44,66],[-2,40,0]],[415.8,[-14,4,30],[-2,4,0]],[418,[-20,16,90],[0,22,0]],[423.2,[16,24,112],[0,27,0]]],42);num('1c','1 cm por dia',1420,210,t,406.2,410.8);num('80','80 centímetros',960,160,t,413.2,415.7);num('6f','6 de fevereiro',960,140,t,416,418.3);num('rt','Reto depois de 30 anos',960,140,t,419.2,423)});
// ═════════ 10
shot(423.24,t=>{lw(LT,t,{ab:1,ang:0,y:0,es:1,vg:1,mc:t>426?1-seg(t,426,427.6):1,ex:0,sap:0,pe:1,n2:.03});trk(t,[[423.2,[-4,30,24],[0,29,0]],[425.6,[-12,12,28],[0,10,0]],[430.5,[-12,3.6,22],[0,2.4,0]]],44);num('nn','Ninguém se mudou',960,150,t,423.5,425.5)});
shot(430.5,t=>{lw(LT,t,{ang:0,es:1,vg:1,n2:.045*(1-u(t,433.3,435.4))});trk(t,[[430.5,[-26,-10,118],[2,-4,0]],[435.8,[22,22,112],[10,26,0]]],42);num('pd','Parou de afundar',960,150,t,430.9,432.8,'#38e07a')});
shot(435.75,t=>{const k=u(t,440.6,443.4);lw(LT,t,{ang:0,es:k,sap:0,pz:0});trk(t,[[435.7,[24,16,90],[0,16,0]],[440.4,[10,6,84],[0,6,0]],[446,[-8,-22,128],[0,-18,0]],[453.7,[-18,-26,120],[0,-24,0]]],44);num('50','50 metros de estaca',640,220,t,443.6,446);lay(t,446.4,453.6,17)});
shot(453.7,t=>{lw(LT,t,{ang:A*1.1*u(t,459.6,461.6),nv:0,n2:0,es:0,sap:1,b1:u(t,457,460)});trk(t,[[453.7,[16,20,100],[0,16,0]],[462.2,[-20,18,96],[0,20,0]]],42);num('ds','Nem os novos escapam',960,140,t,459.4,462,RD)});
shot(462.1,t=>{lw(OR,t,{k:1.3,a0:.06});trk(t,[[462.1,[-70,26,74],[-20,20,-26]],[478,[50,22,70],[16,20,-26]]],46);num('q$','Dinheiro',960,150,t,464.5,466.1);num('m1','Em 2001: R$ 1,5 milhão',960,150,t,467.2,470.2);num('m2','Hoje: R$ 7 a 22 milhões',960,150,t,471.2,474.2,RD);num('m3','+ de R$ 200 mil por apartamento',960,150,t,474.9,477.9,RD)});
shot(478,t=>{lw(LT,t,{ang:A,nv:-A,n2:.04,ag:1});trk(t,[[478,[-20,20,120],[-6,18,0]],[482.5,[-14,6,104],[-6,4,0]],[485.9,[-8,-8,92],[-6,-9,0]]],42);num('tpa','Uma tampa de areia',960,150,t,483.4,485.9)});
shot(485.9,t=>{const F2=508;lw(OR,t,{k:1.25,a0:.06});trk(t,[[485.9,[30,6,46],[-6,18,-26]],[492.5,[-10,24,100],[0,20,-26]],[F2,[-34,40,150],[0,24,-10]]],46);num('65','65 de frente para o mar',960,150,t,486.1,489.3);num('per','Você moraria aqui?',960,170,t,490.3,493.1);
const o=ez(seg(t,494.6,495.6)),o2=ez(seg(t,495.2,496.2)),box=(id,css,k)=>{const e=el(id,'',''),st='position:absolute;box-sizing:border-box;background:rgba(9,14,24,.72);border:8px solid #FFC814;box-shadow:0 18px 60px rgba(0,0,0,.45);';e.style.cssText=st+css+`opacity:${k};transform:scale(${.92+.08*k})`;e.style.display=k>0?'block':'none'};
box('tv','left:150px;top:330px;width:880px;height:495px;border-radius:26px;',o);box('ins','left:1290px;top:390px;width:370px;height:370px;border-radius:50%;',o2);
num('tvt','Próxima obra',590,250,t,494.8,F2+5);num('inst','Inscreva-se',1475,310,t,495.4,F2+5,'#fff');
el('fim','fim','').style.opacity=ez(seg(t,F2-.5,F2))});
T.sort((a,b)=>a[0]-b[0]);window.CORTES=T.map(x=>x[0]);
const _px=new Uint8Array(4);window.PERF={sc:()=>rp.scene,rd,ao,bl,rt:comp.renderTarget1,comp,sync:()=>{const g=rd.getContext();g.bindFramebuffer(g.FRAMEBUFFER,null);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,_px)}};window.renderFrame=t=>{reset();let i=T.length-1;while(i>0&&T[i][0]>t)i--;NOW=t;T[i][1](t);if(sh){cam.position.x+=Math.sin(t*91)*sh;cam.position.y+=Math.cos(t*77)*sh;cam.updateMatrixWorld()}bl.strength=bs;rd.toneMappingExposure=ex;prepara(S,rd);rp.scene=ao.scene=S;comp.render()};
await document.fonts.load('800 40px M');await document.fonts.load('900 40px M');const q=new URLSearchParams(location.search).get('t');renderFrame(q?+q:0);window.READY=true;
