import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {FXAAShader} from 'three/addons/shaders/FXAAShader.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {c01,ez,mix,seg,ui,box,std,cyl} from './lib.js';import * as O from './tunel.js';import {orla} from './santos.js';import {prepara} from './novo.js';import TT from './tempos.js';
const W=1920,H=1080,rd=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rd.setSize(W,H);rd.localClippingEnabled=true;rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;rd.toneMapping=THREE.ACESFilmicToneMapping;document.body.prepend(rd.domElement);
const cam=new THREE.PerspectiveCamera(35,W/H,.5,1900),rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:0}),comp=new EffectComposer(rd,rt),rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const ao=new GTAOPass(rp.scene,cam,W,H);ao.updateGtaoMaterial({radius:1.6,distanceExponent:1.3,thickness:1.2,scale:1.3,samples:9});comp.addPass(ao);{const f=function(){const c=this._visibilityCache;this.scene.traverse(o=>{if((o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))&&o.visible){o.visible=false;c.push(o)}})};if(ao._overrideVisibility)ao._overrideVisibility=f;else ao.overrideVisibility=function(){const c=this._visibilityCache;this.scene.traverse(o=>{c.set(o,o.visible);if(o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))o.visible=false})}}rd.domElement.style.filter='saturate(1.2) contrast(1.04)';comp.addPass(new ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D tDiffuse;varying vec2 vU;void main(){vec4 c=texture2D(tDiffuse,vU);if(!(c.r>=0.&&c.g>=0.&&c.b>=0.&&c.r<1e4&&c.g<1e4&&c.b<1e4))c=texture2D(tDiffuse,vU+vec2(.0016,.0));if(!(c.r>=0.&&c.g>=0.&&c.b>=0.&&c.r<1e4&&c.g<1e4&&c.b<1e4))c=vec4(.35,.32,.26,1.);gl_FragColor=c;}'}));const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.22,.5,.92);comp.addPass(bl);comp.addPass(new OutputPass());{const fx=new ShaderPass(FXAAShader);fx.material.uniforms.resolution.value.set(1/W,1/H);comp.addPass(fx)}ao.setSize(720,405);
const V=(...a)=>new THREE.Vector3(...a);
// ── tempos por palavra ──
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9 -]/g,''),WW=TT.w.map(([w,t])=>[nz(w),t]);
const at=(p,b=1)=>{const q=nz(p).split(' '),t0=TT.inicio[b-1]-.05;for(let i=0;i<WW.length;i++)if(WW[i][1]>=t0&&q.every((x,j)=>WW[i+j]&&WW[i+j][0]===x))return WW[i][1];throw Error('sem palavra: '+p)};
const B=n=>TT.inicio[n-1],FIM=490.5;window.FIM=FIM;
// ── cenas ──
const lz={};const G=(k,f)=>lz[k]||(lz[k]=f());
const CT=()=>G('ct',O.corte),LO=()=>G('lo',O.longo),DO=()=>G('do',O.doca),JU=()=>G('ju',O.junta2),DE=()=>G('de',O.dentro),CA=()=>G('ca',O.canal),PI=()=>G('pi',O.pia),SF=()=>G('sf',O.baiaSF),AN=()=>G('an',O.antigo),QI=()=>G('qi',O.quintal),MQ=()=>G('mq',O.maquete),OR=()=>G('or',orla);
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
const DD=29.08,sh2=(t0,f)=>shot(t0+DD,t=>f(t-DD)),GV='#38e07a';
const LAN=[['Areia',Y],['Argila mole',AZ]];
// ═════════ 1
shot(0,t=>{lw(CA,t,{mx:mix(-26,-14,t/2.2),es:1});trk(t,[[0,[64,10,26],[-20,1,-14]],[2.2,[74,22,40],[-10,0,-14]]],52);num('a1','50 mil toneladas',1400,230,t,.35,2.1)});
shot(2.12,t=>{lw(DO,t,{});trk(t,[[2.1,[-128,26,92],[-18,-8,0]],[4.25,[-104,40,104],[0,-8,0]]],44);num('a2','Feito no seco',960,150,t,2.5,4.15)});
shot(4.2,t=>{lw(CA,t,{mx:mix(-70,-34,seg(t,4.2,6.6)),es:1});trk(t,[[4.2,[40,110,110],[0,0,-16]],[6.6,[78,74,104],[16,0,-16]]],44)});
shot(6.58,t=>{const y=mix(-1,-14,ez(seg(t,6.6,11)));lw(CT,t,{y,pt:1,tp:1,bo:1,nx:150,nz:-130});trk(t,[[6.6,[-34,22,62],[0,-4,-10]],[11,[30,-6,74],[0,-13,-10]]],46);num('a3','Afundado de propósito',960,140,t,7.2,10.8)});
shot(11,t=>{lw(CT,t,{y:-22+6*(1-u(t,11,13.3)),pt:1,tp:1,bo:1});trk(t,[[11,[16,-12,34],[2,-22,-4]],[13.45,[26,-10,46],[0,-22,-4]]],46)});
shot(13.42,t=>{const g=mix(15,1.1,u(t,13.5,19.4));lw(JU,t,{g,bo:1});trk(t,[[13.4,[-26,20,46],[6,6,-4]],[17.8,[-8,13,32],[3,6,-4]],[20.3,[-3,8,19],[1,6,-3]]],46);num('a4','Nem uma gota pode passar',960,140,t,17.3,20.1)});
shot(20.2,t=>{lw(LO,t,{va:1,n:mix(3.2,3.75,seg(t,20.2,22.5))});trk(t,[[20.2,[-60,60,170],[10,-14,0]],[22.5,[-10,40,150],[24,-14,0]]],46)});
shot(22.45,t=>{lw(JU,t,{g:1.4,tp:0,jt:2,ag:.06+.2*seg(t,22.5,25.3)});sh=.03;trk(t,[[22.4,[-16,7,20],[0,5.6,-4]],[25.4,[-9,5.4,15],[0,5,-4]]],50);num('a5','O que segura a água?',960,140,t,22.9,25.2,RD)});
shot(25.3,t=>{const k=u(t,26.2,28.6);lw(JU,t,{g:mix(1.25,.5,k),fs:1,bo:0});sh=.03*seg(t,26.4,27.4)*(1-seg(t,28,28.7));trk(t,[[25.3,[74,14,48],[60,6,-4]],[27.2,[30,12,42],[22,6,-4]],[28.95,[9,8,20],[1,6,-3]]],46);num('a6','A própria água',960,140,t,26.9,28.85,AZ)});
// ═════════ 2
shot(28.95,t=>{lw(CA,t,{fila:1,bz:mix(20,-40,seg(t,29,38.2)),bd:1,es:1});trk(t,[[28.9,[-46,34,140],[0,0,-10]],[33.4,[-70,26,88],[0,2,-34]],[36.1,[-52,22,76],[0,2,-40]]],46);num('b0','Santos',560,760,t,29.3,31,'#fff');num('b1','Guarujá',1180,300,t,29.9,31.4,'#fff');if(t>31.3)hln('b2',[-34,2,49],[-34,2,-87],'400 metros',u(t,31.5,32.6),fio(t,31.5,35.9),-90,Y)});
shot(36.05,t=>{lw(CA,t,{fila:1,pe:1,bz:-46,es:0});trk(t,[[36,[-17,8,66],[-2,5,40]],[38.2,[-13,7.4,63],[-2,5,30]]],46);num('b3','Até 1 hora',1420,220,t,36.7,38.1,RD)});
shot(38.14,t=>{lw(CA,t,{fila:1,bz:mix(-10,20,seg(t,38.1,42.4)),bd:-1,es:1,rt:u(t,40.4,43.6)});trk(t,[[38.1,[30,20,112],[0,2,40]],[40.1,[10,46,150],[-20,0,10]],[42.2,[-180,300,330],[-210,0,-10]],[44.4,[-190,310,320],[-220,0,-10]]],48);num('b4','+ de 40 km pela estrada',960,150,t,41.2,44.3)});
shot(44.37,t=>{lw(CA,t,{fila:1,bz:23,nx:mix(215,-40,seg(t,44.3,50.8)),nr:Math.PI,es:1});trk(t,[[44.3,[-40,16,92],[20,8,0]],[48,[-30,22,110],[0,14,-10]],[50.9,[-20,30,128],[-10,14,-10]]],50);num('b5','35 navios por dia',960,140,t,46.7,50.6)});
shot(50.8,t=>{lw(CA,t,{fila:1,bz:23,an:(t-50.8)*.6});trk(t,[[50.8,[22,9,64],[-2,2,110]],[55,[30,40,40],[0,0,130]]],50);num('b6','21 mil veículos por dia',960,140,t,51,54.8)});
shot(54.97,t=>{lw(AN,t);trk(t,[[54.9,[-15,7,18],[0,5,-20]],[59.3,[8,6,13],[0,4.4,-16]],[66.6,[-4,5,17],[0,4.6,-14]]],50);num('b7','1927',960,150,t,55.6,59.1);num('b8','900 metros',960,150,t,61,63.1);num('b9','Carro, bonde e carroça',960,150,t,63.3,66.4)});
shot(66.57,t=>{lw(LO,t,{po:1,nz:-260});trk(t,[[66.5,[-70,54,210],[20,46,-20]],[69.8,[-20,40,230],[10,46,-20]]],48);num('ba','E uma ponte?',960,140,t,67.5,69.5)});
// ═════════ 3
shot(69.55,t=>{const k=seg(t,69.5,74.4);lw(LO,t,{nz:mix(-300,-112,k)});trk(t,[[69.5,[-52,12,60],[0,10,-120]],[74.5,[-34,26,70],[0,18,-60]]],50);num('c1','O problema: os navios',960,140,t,71.9,74.3)});
shot(74.46,t=>{lw(CA,t,{fila:1,nx:mix(60,20,seg(t,74.4,78.6)),nr:Math.PI,es:1,bz:23});trk(t,[[74.4,[-60,6,64],[-30,18,-20]],[78.6,[-94,14,50],[-20,22,-24]]],52)});
shot(78.52,t=>{lw(LO,t,{po:1,nz:mix(-230,-150,seg(t,78.5,83))});trk(t,[[78.5,[60,30,190],[0,44,-20]],[82.9,[30,50,215],[0,46,-20]]],50);const k=u(t,80.2,81.3);dim('c2',-84,84,0,k,fio(t,80.2,82.8));num('c2t','85 metros',520,520,t,80.5,82.8)});
shot(82.87,t=>{lw(LO,t,{po:1,cp:1});trk(t,[[82.8,[330,86,30],[250,72,-34]],[87.3,[440,76,60],[300,62,-34]]],46);num('c3','Carro precisa de rampa',960,140,t,84.9,87.2)});
shot(87.28,t=>{lw(LO,t,{po:1,cp:1,nz:-170});S.fog.far=4200;S.fog.near=900;trk(t,[[87.2,[260,120,300],[120,40,-34]],[91.4,[40,200,1060],[0,190,-34]],[93.6,[0,200,1090],[0,190,-34]]],48);if(t>91)hln('c4',[-1030,2,-34],[1030,2,-34],'+ de 7 km',u(t,91.1,92.4),fio(t,91.1,93.55),110,RD)});
shot(93.56,t=>{lw(LO,t,{po:1,tl:1,nz:mix(-300,-190,u(t,95.5,99.6))});S.fog.far=1500;S.fog.near=320;trk(t,[[93.5,[-96,30,150],[0,50,-30]],[100.5,[-50,20,120],[0,54,-40]]],50);num('c5','Ponte tem teto',960,140,t,94.6,97.1,RD);num('c6','Navio maior? Não passa',960,140,t,97.7,100.3,RD)});
shot(100.49,t=>{lw(CT,t,{y:-22,lt:1,pd:1,ca:1,nx:mix(90,-40,seg(t,100.4,107.8)),nr:Math.PI});trk(t,[[100.4,[-50,26,120],[0,6,-20]],[103.1,[-30,6,96],[0,-2,-10]],[107.8,[14,-14,56],[0,-20,-4]]],46);num('c7','Por baixo, a conta muda',960,140,t,100.9,102.9);pin('c8','O navio precisa de altura',AZ,0,16,-60,t,103.1,105,0);pin('c9','O carro, não',Y,0,-20,0,t,104.8,107.5,0,-60)});
shot(107.73,t=>{lw(CT,t,{v:0,nx:120});trk(t,[[107.7,[-20,10,110],[0,-4,-10]],[111.5,[0,-26,74],[0,-30,0]]],46);num('ca1','O chão',960,150,t,109.1,111.3,RD)});
// ═════════ 4
shot(111.45,t=>{lw(OR,t,{a0:.06,k:1.25});trk(t,[[111.4,[-70,26,84],[-10,20,-26]],[114.2,[-46,28,90],[0,20,-26]]],46)});
shot(114.13,t=>{lw(CT,t,{v:0,nx:-130});trk(t,[[114.1,[-26,-6,92],[0,-22,0]],[120.8,[18,-20,82],[0,-30,0]]],46);pin('l1','Areia',Y,-26,-18,1,t,114.3,120.5);pin('l2','Argila mole e encharcada',AZ,-10,-40,1,t,116.7,120.5)});
shot(120.7,t=>{const r=u(t,126,129.2);lw(CT,t,{v:0,tb:-46+13*r,so:t>124.4,nx:mix(40,0,seg(t,120,130))});if(r>.5)sh=.05*(1-r);trk(t,[[120.7,[-24,-30,46],[0,-44,0]],[124.4,[-16,-26,78],[0,-36,0]],[130.2,[16,-20,84],[0,-30,0]]],46);num('d1','O tatuzão',960,140,t,121.3,123.9);num('d2','Pouca terra por cima: ele sobe',960,140,t,125.4,129.9,RD)});
shot(130.12,t=>{lw(LO,t,{ra:u(t,130.3,132),fu:u(t,132.2,135.2)});trk(t,[[130.1,[-40,40,300],[0,0,0]],[136.5,[30,70,560],[0,30,0]]],48);num('d3','Mais fundo = rampa maior',960,140,t,132.4,136.3)});
shot(136.41,t=>{lw(CT,t,{v:.5*seg(t,138,142.6),dr:1,bo:0});trk(t,[[136.4,[-54,34,104],[-10,0,-10]],[142.6,[-12,4,96],[-4,-14,-6]]],46);num('d4','Outro caminho: abrir uma vala',960,140,t,138.4,142.4)});
shot(142.55,t=>{lw(CT,t,{y:mix(-4,-22,u(t,142.5,144.6)),pt:1,tp:1,bo:1});trk(t,[[142.5,[26,10,80],[0,-10,-6]],[144.7,[12,0,74],[0,-18,-6]]],46)});
shot(144.65,t=>{lw(QI,t,u(t,144.9,146.2));trk(t,[[144.6,[-9,8,20],[0,0,0]],[146.9,[6,7,18],[0,-.6,0]]],44)});
shot(146.88,t=>{lw(CT,t,{y:-22,ca:1});trk(t,[[146.8,[-10,-20,24],[0,-26,-4]],[149.1,[8,-20,34],[0,-26,-4]]],46);num('d5','6 faixas de carro',960,140,t,147.1,149)});
shot(149.02,t=>{lw(CT,t,{v:.35+.6*seg(t,149,158.6),dr:1,dx:-30,nx:undefined});trk(t,[[149,[-60,46,120],[-6,0,-16]],[153.8,[10,12,96],[0,-10,-10]],[158.8,[40,-4,90],[0,-18,-6]]],46);num('d6','Quase 3 milhões de m³',960,140,t,151.2,153.9);num('d7','+ de mil piscinas de lama',960,140,t,154.2,158.5)});
// ═════════ 5
shot(158.7,t=>{lw(LO,t,{va:1,sp:1,n:6*u(t,161,165.6)});trk(t,[[158.7,[-90,50,190],[-10,-10,0]],[166,[60,44,200],[10,-12,0]]],46);num('e1','Cerca de 200 no mundo',960,140,t,161.4,165.7)});
shot(165.95,t=>{lw(SF,t,{});trk(t,[[165.9,[-120,70,190],[0,4,-30]],[169.5,[-60,10,130],[0,-16,-10]],[173.4,[40,-20,110],[0,-30,-4]]],48);num('e2','São Francisco, EUA',960,140,t,166.8,169.4,'#fff');num('e3','57 pedaços',960,140,t,169.7,173.1)});
shot(173.3,t=>{const k=seg(t,175.3,177.2);lw(SF,t,{cai:k});sh=.9*fio(t,173.8,176.9,.5);trk(t,[[173.3,[-30,44,110],[30,20,-48]],[178.3,[20,40,96],[62,16,-48]]],48);num('e4','1989',960,140,t,173.6,175.2);num('e5','Terremoto',960,140,t,175.25,178.1,RD)});
shot(178.27,t=>{lw(SF,t,{cai:1,tr:t>179.8?mix(-300,45,seg(t,179.8,184.4)):undefined});trk(t,[[178.2,[60,26,140],[50,-8,-20]],[180,[-20,-26,80],[-10,-36,0]],[184.4,[30,-28,76],[20,-37,0]]],48);num('e6','O túnel aguentou',960,140,t,178.5,180,GV);num('e7','Em menos de 12 h: trem passando',960,140,t,180.3,184.2)});
shot(184.26,t=>{lw(CA,t,{mx:mix(-60,-40,seg(t,184,188)),es:1});trk(t,[[184.2,[90,50,110],[10,0,-16]],[187.9,[70,26,92],[10,0,-16]]],46);num('e8','O primeiro do Brasil',960,140,t,184.6,187.6)});
// ═════════ 6 (tempos − DD)
sh2(158.7,t=>{lw(LO,t,{va:1,sp:1,n:6});trk(t,[[158.6,[-120,36,130],[-40,-16,0]],[161,[30,40,190],[0,-16,0]]],46);for(let i=0;i<6;i++)pin('f'+i,''+(i+1),Y,(i-2.5)*42.6,-27,6,t,158.9+i*.22,160.9)});
sh2(160.86,t=>{lw(DO,t,{gu:0});trk(t,[[160.8,[-50,44,130],[0,-6,20]],[163.2,[-96,30,110],[-20,-6,24]],[165.4,[-140,14,80],[-60,-8,20]]],44);if(t<163.4)hln('g1',[-72.5,-3,47],[72.5,-3,47],'145 m',u(t,161.2,162.2),fio(t,161.2,163.2),-80);else{hln('g2',[-73,-3.6,7],[-73,-3.6,47],'40 m',u(t,163.5,164.3),fio(t,163.5,165.3),-80);}});
sh2(165.26,t=>{lw(DO,t,{gu:1});trk(t,[[165.2,[-118,2,62],[-60,-8,30]],[170,[-20,70,150],[0,-8,10]]],46);num('g3','10 m de altura',960,140,t,165.4,167.1);num('g4','1 campo e meio de futebol',960,140,t,167.3,169.9)});
sh2(169.99,t=>{lw(CT,t,{y:-22,ca:1});trk(t,[[169.9,[-4,-17,40],[-2,-26,-4]],[173,[-16,-23,20],[-9,-27,-8]],[176.3,[-10,-24,18],[-7,-27,-8]],[178.5,[0,-25.4,9],[0,-27,-8]],[180.4,[6,-20,32],[0,-26,-4]]],48);num('h1','3 faixas para cada lado',960,140,t,171,173.6);num('h2b','Espaço para bonde',960,140,t,173.8,176);num('h3','Corredor a pé ou de bicicleta',960,140,t,176.6,180)});
sh2(180.3,t=>{lw(DO,t,{b:.08+.62*seg(t,180.3,188),b2:.05+.5*seg(t,181,188)});trk(t,[[180.3,[-120,40,112],[-10,-8,0]],[188,[30,50,120],[6,-8,0]]],46);num('i1','2028, no Guarujá',960,140,t,182.3,186)});
sh2(187.92,t=>{lw(DO,t,{b:.78,b2:.6});trk(t,[[187.9,[96,14,74],[20,-8,0]],[193,[84,8,60],[20,-9,0]]],46);num('i2','Doca seca',960,140,t,188,189.9);num('i3','14 m abaixo do chão',960,140,t,190.1,192.8)});
sh2(192.94,t=>{lw(DO,t,{tp:u(t,195.3,197)});trk(t,[[192.9,[-140,24,70],[-50,-6,20]],[198,[-116,4,58],[-70,-8,26]]],46);num('i4','Pontas tampadas',960,140,t,195.5,197.8)});
sh2(197.93,t=>{lw(DO,t,{});trk(t,[[197.9,[-108,0,54],[-72,-9,28]],[202.4,[-100,20,100],[-20,-8,10]]],46);num('i5','Uma caixa cheia de ar',960,140,t,198.6,202.1)});
sh2(202.31,t=>{lw(JU,t,{g:60,pe:1,bm:1,jt:1});trk(t,[[202.3,[-6,7,17],[-10,5,-3]],[207,[-16,5.4,14],[-12,4.6,-3]]],48);num('i6','Teste: se vazar, que vaze aqui',960,140,t,203.9,206.7)});
sh2(206.88,t=>{lw(DO,t,{jt:1,ag:-13.6+1.6*seg(t,206.9,209.8)});trk(t,[[206.8,[50,10,76],[96,-6,0]],[209.9,[20,16,84],[84,-8,0]]],48)});
// ═════════ 7
sh2(209.78,t=>{const ag=-12+10.3*ez(seg(t,209.8,214));lw(DO,t,{jt:t<213.4,ag});trk(t,[[209.7,[-20,20,100],[30,-6,10]],[214.5,[-70,26,112],[0,-4,10]]],46);num('j1','50 mil toneladas saem do chão',960,140,t,211.2,214.2)});
sh2(214.39,t=>{const k=seg(t,216.5,217.1);lw(PI,t,{y:mix(5.5,-2.5,k*k)+.9*Math.sin(Math.min(1,seg(t,217.1,218.2))*9.4)*(1-seg(t,217.1,218.2))*-.6,es:t>217&&t<218});trk(t,[[214.3,[-8,9,19],[0,.6,0]],[219,[6,7,16],[0,-.4,0]],[220.8,[7,6,15],[0,-.8,0]]],44);num('j2','Panela vazia boia',960,140,t,217.2,220.6)});
sh2(220.79,t=>{const s=u(t,222.2,224.4);lw(PI,t,{y:-2.5-.9*Math.sin(3.14*seg(t,221.6,224.6)),sub:.3*s,up:t>222});trk(t,[[220.8,[2,5,15],[0,-1.4,0]],[225,[-4,5.4,14],[0,-1.4,0]]],42);num('j3','Quanta água ela empurra?',960,140,t,221.9,224.8,AZ)});
sh2(224.91,t=>{const v=t<229.6;lw(CT,t,{y:kf(t,[225,.6],[226.8,-6],[228.6,-6],[230.6,.6]),tp:0,up:1,dn:t>229.9});trk(t,[[224.9,[-34,14,82],[0,-4,-4]],[234.3,[22,8,76],[0,-4,-4]]],46);num('j4','Empurra: 55 mil t de água',960,130,t,226.8,229.7,AZ);num('j5','Pesa: 50 mil t',960,130,t,229.9,232,Y);num('j6','A água segura',960,130,t,232.2,234.2,GV)});
sh2(234.19,t=>{lw(CT,t,{y:.7,tp:1,rb:[[-34,-20,0]]});trk(t,[[234.1,[-28,3,30],[-8,-1,-4]],[239.1,[14,2.4,26],[0,-.6,-4]]],46);num('j7','Só isto fica para fora',960,140,t,236.5,239)});
sh2(239.03,t=>{const k=seg(t,239,248.2);lw(CA,t,{mx:mix(-60,10,k),es:1});trk(t,[[239,[160,16,40],[60,2,-12]],[243.7,[120,40,90],[20,0,-12]],[248.2,[-150,30,70],[-40,0,-12]]],48);num('j8','Um lado puxa, o outro segura',960,140,t,241.1,243.9);num('j9','Não para de repente',960,140,t,245.7,248,RD)});
sh2(248.07,t=>{lw(DO,t,{gt:1,ag:-1.7,sx:mix(20,130,u(t,248,256.4)),sz:0,rb:1,gu:1,b:1});trk(t,[[248,[40,90,150],[70,0,0]],[252.6,[150,60,130],[120,0,0]],[256.6,[230,20,70],[160,0,0]]],48);num('j10','500 metros até o lugar',960,140,t,249.3,252.4);num('j11','Sem pressa',960,140,t,253.9,256.2)});
// ═════════ 8
sh2(256.5,t=>{lw(CT,t,{y:.5,pt:1,tp:1});trk(t,[[256.4,[-60,40,110],[0,0,-30]],[261.4,[-28,16,84],[0,-4,-20]]],46);num('k1','Ninguém pode errar',960,140,t,257.6,259.4,RD)});
sh2(261.34,t=>{lw(LO,t,{va:1,n:.001,nz:-330});trk(t,[[261.3,[-60,60,150],[0,0,-120]],[265.6,[-40,40,160],[0,0,-120]]],48);num('k2','Porto fechado',960,140,t,261.5,265.3,RD)});
sh2(265.52,t=>{lw(LO,t,{va:1,n:mix(.1,5.95,seg(t,265.5,274))});trk(t,[[265.5,[-60,50,180],[-30,-10,0]],[274.1,[40,46,200],[16,-12,0]]],46);num('k3','48 horas por pedaço',960,140,t,265.8,268);num('k4','6 × 48 h = 12 dias',960,140,t,268.3,271.2);num('k5','Em 2029',960,140,t,271.6,273.8)});
sh2(274.03,t=>{lw(CT,t,{le:u(t,275,277.8)});trk(t,[[274,[-30,-8,62],[0,-26,-10]],[278.4,[10,-16,50],[0,-31,-10]]],46);pin('k6','Cama de areia',Y,0,-32.2,1,t,276.2,278.2,0,50)});
sh2(278.3,t=>{const q=seg(t,281,286);lw(CT,t,{y:mix(.5,-.9,q),tq:.04+.9*q,pt:1});trk(t,[[278.3,[-22,2,36],[-8,-6,-4]],[283.7,[14,0,32],[6,-6,-4]],[288.5,[6,4,60],[0,-6,-4]]],46);pin('k7','Tanques',RD,-10.8,-2.6,0,t,279.3,281.4);num('k8','Um tantinho mais pesado',960,130,t,285.7,288.3)});
sh2(288.48,t=>{const r=.05*Math.sin(3.14*seg(t,295.8,298));lw(CT,t,{y:kf(t,[288.5,-1],[299.8,-20.4]),rz:r,tq:.94,pt:1,bo:1});trk(t,[[288.4,[-46,20,96],[0,-4,-10]],[293.3,[20,-6,76],[0,-12,-8]],[297.9,[-12,-14,70],[0,-18,-6]],[300,[-30,-10,86],[0,-16,-6]]],46);num('k9','Cada centímetro medido',960,140,t,291.2,293.6);num('k10','Rápido demais, bate',960,140,t,293.9,295.7,RD);num('k11','Torto, não encaixa',960,140,t,295.95,297.8,RD);if(t>297.9){dim('k12',30,0,-20.4,u(t,298,299),fio(t,298,300));num('k12t','21 metros',1500,420,t,298.5,300)}});
sh2(299.97,t=>{lw(LO,t,{va:1,n:mix(2.62,2.995,u(t,300,304.4))});trk(t,[[299.9,[-40,10,120],[-10,-18,0]],[305,[-30,-12,64],[-21,-24,0]]],46)});
// ═════════ 9
sh2(304.95,t=>{lw(JU,t,{g:mix(9,7.6,seg(t,305,311.8)),bo:1});trk(t,[[304.9,[-14,16,34],[4,6,-4]],[307.5,[-1,9.6,18],[6.4,7,-3]],[311.8,[-2,5,15],[6.4,5.6,-3]]],46);num('l1b','A borracha',960,140,t,307.7,309.6);num('l2b','Dá a volta na boca inteira',960,140,t,309.8,311.7)});
sh2(311.83,t=>{lw(JU,t,{g:mix(7.6,1.2,u(t,311.9,314.6))});sh=.05*fio(t,314.5,315,.15);trk(t,[[311.8,[-6,8,22],[1,6,-3]],[316.6,[3,9,14],[0,8,-3]]],44);num('l3','Só amassa de leve',960,140,t,314.5,316.4)});
sh2(316.52,t=>{lw(JU,t,{g:1.2,ag:1});trk(t,[[316.5,[-9,8,20],[.4,5.6,-2]],[321.7,[6,6.4,18],[.4,5.6,-2]]],46);pin('l4','Água presa',AZ,.6,5.6,2,t,317.4,321.5)});
sh2(321.68,t=>{const a=1-seg(t,321.8,325.6);lw(JU,t,{g:1.2-.15*u(t,324,326),ag:Math.max(.02,a),bm:1,pe:1,ft:t<325.4,jt:1,fs:t>323.9});trk(t,[[321.6,[-20,8,26],[-7,5,-3]],[324,[-8,9,24],[0,5.6,-3]],[326.7,[66,14,46],[62,6,-4]]],46);num('l5b','Água para fora',960,140,t,321.9,323.7,AZ);num('l6','O mar faz o resto',960,140,t,323.95,326.4,AZ)});
sh2(326.66,t=>{lw(JU,t,{g:1,fs:1});trk(t,[[326.6,[70,14,46],[66,6,-4]],[327.6,[70,14,46],[66,6,-4]],[328.7,[36,13,44],[26,6,-4]],[331.2,[-10,9,30],[-4,5.6,-3]]],48);num('l7','Deste lado: nada',960,140,t,328.4,331,'#fff')});
sh2(331.14,t=>{const k=u(t,332.5,338);lw(JU,t,{g:mix(1,.5,k),fl:1,fs:1});sh=.04*seg(t,332.5,333.5)*(1-seg(t,337.5,338));trk(t,[[331.1,[14,12,40],[10,6,-4]],[335.7,[3,10.5,17],[.2,8.6,-2]],[338.1,[1,10.8,9],[.2,9.8,0]]],44);num('l8','~ 10 mil toneladas',960,140,t,331.3,335);num('l8b','Fechou',960,140,t,336.7,338,GV)});
sh2(338.07,t=>{lw(JU,t,{g:.5,fs:1,fl:1});trk(t,[[338,[24,16,50],[16,7,-4]],[344.7,[-6,9,30],[4,6,-4]]],46);num('l9','Mais fundo = mais força',960,140,t,338.2,340.2);num('l10','A água tranca a porta',960,140,t,341.2,344.4,AZ)});
sh2(344.64,t=>{lw(JU,t,{g:.5,om:u(t,345,346.4)});trk(t,[[344.6,[2.6,4.6,9],[.2,3,-2]],[347.3,[-2.4,4.2,8],[.2,2.6,-2]]],46);num('l11','2ª borracha',960,140,t,345.3,347.1,RD)});
sh2(347.24,t=>{const k=1-u(t,347.6,350.4);lw(JU,t,{g:.5,om:1,tp:k<.02?0:k,pe:0,ca:t>350.6,ab:1});trk(t,[[347.2,[-10,8,24],[0,5.4,-4]],[351,[6,7,26],[0,5.4,-4]],[354.3,[14,8,34],[0,5.6,-4]]],46);num('l12','Um corredor só',960,140,t,351,353.9)});
// ═════════ 10
sh2(354.2,t=>{lw(JU,t,{g:8,bo:1});trk(t,[[354.2,[1,8,15],[7,6.6,-2]],[358.8,[0,6,13],[7,5,-2]]],46);num('m1b','No fim de 2026',960,140,t,356.5,358.6)});
sh2(358.71,t=>{lw(JU,t,{g:13,mg:[2.6,mix(5.4,4.4,seg(t,358.7,369.7))]});trk(t,[[358.7,[-22,20,46],[6,8,-4]],[362.6,[0,10,24],[8,6.6,0]],[369.8,[6,7.6,17],[7.4,5.6,0]]],46);num('m2b','Dinamarca – Alemanha',960,140,t,359,361.9,'#fff');num('m3b','Borracha danificada',960,140,t,362.2,364.3,RD);num('m4b','Consertaram no fundo do mar',960,140,t,364.6,369.5)});
sh2(369.71,t=>{lw(CT,t,{y:-21.7+.35*Math.sin(t*2.2),tq:.9,up:t>371.2,bo:1});trk(t,[[369.7,[-26,-6,58],[0,-24,-4]],[374.1,[18,-12,54],[0,-24,-4]]],46);num('m5','Ele ainda quer boiar',960,140,t,371.9,373.9,AZ)});
sh2(374.05,t=>{const k=seg(t,374.4,377.4);lw(CT,t,k<.45?{y:-22,tq:.9*(1-k/.45)}:{y:-22,la:seg(k,.45,1)});trk(t,[[374,[10,-17,34],[4,-27,-4]],[378.9,[-12,-18,28],[-4,-28,-4]]],46);num('m6','Peso de concreto',960,140,t,375.8,378.6)});
sh2(378.78,t=>{lw(CT,t,{y:-22,la:1,dn:0});trk(t,[[378.7,[-10,-20,70],[0,-32,0]],[383.4,[20,-16,84],[0,-30,0]]],46);num('m7','E o chão mole?',960,140,t,379,381.1,RD);num('m8','A lama ajuda',960,140,t,381.3,383.2,GV)});
sh2(383.39,t=>{lw(CT,t,{y:-22,la:1,up:t>387.5});trk(t,[[383.3,[20,-14,62],[0,-26,0]],[392.3,[-24,-10,80],[0,-28,0]]],46);num('m9','Mais leve que a lama que saiu',960,130,t,385.1,391.8)});
sh2(392.24,t=>{lw(CT,t,{y:-22,la:1,lt:u(t,392.4,393.8),pd:seg(t,393.8,396.8)});trk(t,[[392.2,[-30,-8,66],[0,-24,-4]],[396.9,[10,-4,64],[0,-24,-4]]],46);pin('ma1','Areia',Y,-29,-27,1,t,392.6,396.6);pin('ma2','Pedras',RD,24,-19.6,1,t,394.2,396.6)});
sh2(396.83,t=>{const q=seg(t,397.6,399.5);const y=t<399.5?mix(0,-20,q*q):-20+2.4*Math.abs(Math.sin((t-399.5)*3.4))*(1-seg(t,399.5,401.3));lw(CT,t,{y:-22,la:1,lt:1,pd:1,ca:1,nx:mix(70,64,q),nz:-66,an:y,ar:.5*seg(t,399.5,400.4)});sh=.25*fio(t,399.45,400,.12);trk(t,[[396.8,[-24,16,76],[10,-4,-10]],[399.3,[-10,-6,48],[8,-18,-8]],[402.9,[14,-10,48],[4,-22,-6]]],46);num('mb','Bate na pedra, não no teto',960,140,t,399.6,402.6)});
// ═════════ 11
sh2(402.75,t=>{lw(CA,t,{fila:1,bz:mix(20,-10,seg(t,402.7,407.2)),es:1});trk(t,[[402.7,[-60,40,130],[0,0,-20]],[407.3,[-30,30,112],[0,0,-20]]],46);num('n1','Pronto até agora: nada',960,140,t,404.9,407,RD)});
sh2(407.17,t=>{lw(LO,t,{va:1,sp:1,n:6,rp:1,ca:1});trk(t,[[407.1,[-150,40,150],[-60,-14,0]],[414,[60,40,190],[10,-14,0]]],46);num('n2','Contrato: janeiro de 2026',960,140,t,407.3,409.7);num('n3','R$ 6,8 bilhões',960,140,t,409.95,413.6)});
sh2(413.94,t=>{const a=t<416.1,b=t<418.1;lw(LO,t,a?{va:0}:b?{va:1,n:.2+5.7*seg(t,416.1,418.1)}:{va:1,sp:1,n:6,rp:1,ca:1,cob:u(t,418.2,419.4)});trk(t,[[413.9,[-30,46,210],[0,-10,0]],[420.4,[30,50,230],[0,-10,0]]],46);num('n4',a?'2027: começar':b?'2029: afundar':'2031: abrir',960,140,t,414.3,420.1)});
sh2(420.34,t=>{lw(MQ,t,{tu:t<424.3||t>427.6,po:t>=424.3&&t<=427.6,fl:t>425});trk(t,[[420.3,[-11,9,24],[0,1,0]],[427.8,[9,7,20],[0,1,0]],[434.6,[-4,5,15],[0,1,0]]],44);num('o1','Será que agora vai?',960,130,t,420.5,422.4);num('o2','Já foi túnel',960,130,t,422.7,424.2);num('o3','Já foi ponte',960,130,t,424.3,425.3);num('o4','Já foi maquete',960,130,t,425.45,427.7);num('o5','2013: “pronto em 2018”',960,130,t,428,432.1);num('o6','Nada saiu do papel',960,130,t,432.25,434.2,RD)});
sh2(434.3,t=>{lw(LO,t,{va:1,sp:1,n:6,rp:1,ca:1,cob:1,nz:mix(-230,-170,seg(t,434,439))});trk(t,[[434.3,[-240,40,130],[-130,-10,0]],[439.2,[0,26,180],[0,-12,0]]],46);num('o7','De 1 hora para 5 minutos',960,140,t,436.3,439)});
sh2(439.08,t=>{lw(DE,t);trk(t,[[439,[1.2,2.4,6],[0,2.6,-40]],[441.4,[.4,2.2,4],[0,2.6,-40]]],62)});
sh2(441.3,t=>{lw(CT,t,{y:-22,la:1,lt:1,pd:1,ca:1,nx:mix(70,0,seg(t,441.3,445.6)),nr:Math.PI,nz:-60});trk(t,[[441.3,[-14,-22,46],[0,-22,-6]],[445.6,[-40,16,112],[0,2,-20]]],46)});
sh2(445.3,t=>{lw(DE,t);trk(t,[[445.3,[-1,2.3,6],[0,2.6,-40]],[447.7,[.4,2.2,4],[0,2.6,-40]]],62);num('o8','Você teria coragem?',960,230,t,445.4,447.5)});
sh2(447.55,t=>{const F2=FIM-DD;lw(OR,t,{k:1.25,a0:.06});trk(t,[[447.5,[30,6,46],[-6,18,-26]],[452.5,[-10,24,100],[0,20,-26]],[F2,[-34,40,150],[0,24,-10]]],46);
const o=ez(seg(t,449.3,450.2)),o2=ez(seg(t,449.9,450.8)),box=(id,css,k)=>{const e=el(id,'',''),st='position:absolute;box-sizing:border-box;background:rgba(9,14,24,.72);border:8px solid #FFC814;box-shadow:0 18px 60px rgba(0,0,0,.45);';e.style.cssText=st+css+`opacity:${k};transform:scale(${.92+.08*k})`;e.style.display=k>0?'block':'none'};
box('tv','left:150px;top:330px;width:880px;height:495px;border-radius:26px;',o);box('ins','left:1290px;top:390px;width:370px;height:370px;border-radius:50%;',o2);
num('tvt','Próxima obra',590,250,t,449.5,F2+5);num('inst','Inscreva-se',1475,310,t,450.1,F2+5,'#fff');
el('fim','fim','').style.opacity=ez(seg(t,F2-.5,F2))});
T.sort((a,b)=>a[0]-b[0]);window.CORTES=T.map(x=>x[0]);
const _px=new Uint8Array(4);window.PERF={sc:()=>rp.scene,rd,ao,bl,rt:comp.renderTarget1,comp,sync:()=>{const g=rd.getContext();g.bindFramebuffer(g.FRAMEBUFFER,null);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,_px)}};window.renderFrame=t=>{reset();let i=T.length-1;while(i>0&&T[i][0]>t)i--;NOW=t;T[i][1](t);if(sh){cam.position.x+=Math.sin(t*91)*sh;cam.position.y+=Math.cos(t*77)*sh;cam.updateMatrixWorld()}bl.strength=bs;rd.toneMappingExposure=ex;prepara(S,rd);rp.scene=ao.scene=S;comp.render()};
await document.fonts.load('800 40px M');await document.fonts.load('900 40px M');const q=new URLSearchParams(location.search).get('t');renderFrame(q?+q:0);window.READY=true;
