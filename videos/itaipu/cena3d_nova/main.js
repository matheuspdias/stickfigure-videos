import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {FXAAShader} from 'three/addons/shaders/FXAAShader.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {c01,ez,mix,seg,ui,box,std,cyl} from './lib.js';import * as O from './obra3.js';import {vale} from './vale.js';import {seco} from './seco.js';import {prepara} from './novo.js';import TT from './tempos.js';
const W=1920,H=1080,rd=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rd.setSize(W,H);rd.localClippingEnabled=true;rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;rd.toneMapping=THREE.ACESFilmicToneMapping;document.body.prepend(rd.domElement);
const cam=new THREE.PerspectiveCamera(35,W/H,.3,900),rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:0}),comp=new EffectComposer(rd,rt),rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const ao=new GTAOPass(rp.scene,cam,W,H);ao.updateGtaoMaterial({radius:1.6,distanceExponent:1.3,thickness:1.2,scale:1.3,samples:9});comp.addPass(ao);{const f=function(){const c=this._visibilityCache;this.scene.traverse(o=>{if((o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))&&o.visible){o.visible=false;c.push(o)}})};if(ao._overrideVisibility)ao._overrideVisibility=f;else ao.overrideVisibility=function(){const c=this._visibilityCache;this.scene.traverse(o=>{c.set(o,o.visible);if(o.isSprite||o.isPoints||o.isLine||(o.isMesh&&o.material&&(o.material.isMeshBasicMaterial||(o.material.transparent&&o.material.opacity<1))))o.visible=false})}}rd.domElement.style.filter='saturate(1.2) contrast(1.04)';const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.22,.5,.92);comp.addPass(bl);comp.addPass(new OutputPass());{const fx=new ShaderPass(FXAAShader);fx.material.uniforms.resolution.value.set(1/W,1/H);comp.addPass(fx)}ao.setSize(720,405);
const V=(...a)=>new THREE.Vector3(...a);
// ── tempos por palavra ──
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9 -]/g,''),WW=TT.w.map(([w,t])=>[nz(w),t]);
const at=(p,b=1)=>{const q=nz(p).split(' '),t0=TT.inicio[b-1]-.05;for(let i=0;i<WW.length;i++)if(WW[i][1]>=t0&&q.every((x,j)=>WW[i+j]&&WW[i+j][0]===x))return WW[i][1];throw Error('sem palavra: '+p)};
const B=n=>TT.inicio[n-1],FIM=TT.fim+4;window.FIM=FIM;
// ── cenas ──
const lz={};const G=(k,f)=>lz[k]||(lz[k]=f());
const VA=()=>G('va',vale),SE=()=>G('se',seco),TV=()=>G('tv',O.travessa),PI=()=>G('pi',O.piscinas),CN=()=>G('cn',O.canal3),AR=()=>G('ar',O.arco),OV=()=>G('ov',O.ovo),FE=()=>G('fe',O.fecha),MG=()=>G('mg',O.mangueira),BO=()=>G('bo',O.bolacha),CM=()=>G('cm',O.camadas),GE=()=>G('ge',O.gente),CP=()=>G('cp',O.capacetes),PO=()=>G('po',O.portas),EN=()=>G('en',O.enche),FU=()=>G('fu',O.fundo),RE=()=>G('re',O.resgate),QU=()=>G('qu',O.quedas);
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
// ═════════ 1 ═════════
let a1=at('Não é seca',1),a2=at('passava um',1),a3=at('Alguém tirou',1),a4=at('Fizeram isso',1),a5=at('ele voltou',1);
shot(0,t=>{lw(SE,t,{mid:0});trk(t,[[0,[-17,4.6,9],[2,2.6,-10]],[a1,[-13,5,13],[6,3,-10]],[a2+.2,[-12,16,52],[-15,15,-6]],[a3,[-9,24,70],[-6,13,-6]]],46);bs=.08;pin('fd','Fundo do rio Paraná',0,4,3,-4,t,at('fundo do',1)-.1,a1+.2,0,-260)});
shot(a3-.05,t=>{lw(VA,t,{dig:1,cw:1,cof:1,mid:0,tk:'fundo',ctl:1});trk(t,[[a3,[-40,92,92],[0,0,14]],[a4+.5,[-22,82,86],[2,0,14]]],40);pin('rn','O rio foi por aqui',AZ,0,5,44,t,a3+.9,a4+.5,60,120)});
shot(a4+.45,t=>{const q=at('E quando',1);lw(VA,t,{dig:1,cw:1,cof:1,mid:0,ctl:1,dam:kf(t,[a4+.4,0],[q-.1,1]),lvl:t>a5-.6?kf(t,[a5-.6,4.06],[B(2)-.3,18.5]):4,down:t>a5-.6?2.6:4});trk(t,[[a4+.4,[-34,66,96],[0,4,10]],[q,[-62,62,84],[-2,6,8]],[B(2)-.4,[-72,56,74],[-8,8,6]]],42)});
// ═════════ 2 ═════════
let b1=at('Uma barragem',2),b2=at('E a rocha',2),b3=at('Só que o',2),b4=at('São quase',2),b5=at('De dia',2),b6=at('Não dá para',2),b7=at('Sobra uma',2);
shot(B(2)-.35,t=>{lw(TV,t,{w:11,gh:ez(seg(t,b1+.3,b1+1.3))});trk(t,[[B(2)-.3,[-26,24,58],[0,12,-10]],[b2,[-8,18,60],[0,12,-10]],[b3,[2,9,42],[0,4,-4]]],42);pin('rf','Rocha firme',0,0,-3.5,1,t,at('rocha firme',2)+.2,b2,0,30);pin('fr','Fundo do rio',AZ,0,1.2,1,t,at('no fundo',2)-.2,b3,0,60)});
shot(b3-.05,t=>{lw(VA,t,{vr:16});trk(t,[[b3,[-120,30,34],[-60,4,0]],[b4,[-30,24,40],[30,4,0]]],42);txt('v97','num','9.700 m³<small>por segundo, em média</small>',480,210,t,at('nove mil',2)-.1,b4).style.color=Y});
shot(b4-.05,t=>{const n=t-b4+.45;lw(PI,t,Math.min(6,n));sh=.09*Math.exp(-(((n)%1+.5)%1)*7);trk(t,[[b4,[-24,28,34],[0,1,0]],[b6,[-24,36,46],[0,5,0]]],42);txt('pc','num','Quase 4 piscinas<small>a cada segundo</small>',1340,190,t,b4+.4,b6).style.color=Y});
shot(b6-.05,t=>{lw(TV,t,{w:11});trk(t,[[b6,[20,16,44],[0,12,-20]],[b7,[10,13,30],[0,11,-24]]],42)});
shot(b7-.05,t=>{const q=at('ele precisa',2),k=ez(seg(t,b7+.3,q+1.2));const m=lw(VA,t,{});if(!m.gl){m.gl=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[-108,6,8],[-95,9,24],[-80,12,38],[-60,13,44],[0,13,44],[60,13,44],[80,12,38],[95,9,24],[108,6,8]].map(p=>V(...p))),180,1.3,10),new THREE.MeshBasicMaterial({color:0xffcb2e}));m.S.add(m.gl);m.gl.userData.n=m.gl.geometry.index.count}m.gl.visible=true;m.gl.geometry.setDrawRange(0,Math.floor(m.gl.userData.n/60*k)*60);trk(t,[[b7,[-10,112,104],[0,0,18]],[B(3)-.4,[4,122,108],[0,0,19]]],42)});
const semGl=()=>{const m=VA();if(m.gl)m.gl.visible=false};
// ═════════ 3 ═════════
let c1=at('Dois quilômetros',3),c2=at('Cento e cinquenta',3),c3=at('E noventa',3),c4=at('Um prédio',3),c5=at('Foram cinquenta',3),c6=at('Se cada',3),c7=at('Mas tinha',3),c8=at('Como você',3),c9=at('Eles fecharam',3),c10=at('Um arco',3),c11=at('É por isso',3),c12=at('E no meio',3),c13=at('Cada uma',3),c14=at('Guarde',3);
shot(B(3)-.35,t=>{semGl();const m=lw(VA,t,{dig:ez(seg(t,B(3)+.6,c2)),arc:1,tk:t>B(3)+1.6?'canal':0});trk(t,[[B(3)-.3,[-50,84,106],[-4,0,26]],[c1,[-14,104,108],[0,0,24]],[c2,[0,112,110],[0,0,24]]],42);const e=el('l2','num','<span style="display:block;height:6px;background:#fff"></span>');const p1=V(-100,12,62).project(cam),p2=V(100,12,62).project(cam),k=ez(seg(t,c1+.1,c1+1));put(e,((p1.x+p2.x)*.25+.5)*W,(-(p1.y+p2.y)*.25+.5)*H+20,fio(t,c1+.1,c2));e.firstChild.style.width=(p2.x-p1.x)*.5*W*k+'px';txt('l2t','num','2 km',960,(-(p1.y+p2.y)*.25+.5)*H+95,t,c1+.4,c2)});
shot(c2-.05,t=>{lw(CN,t,{k:kf(t,[c2,.18],[c3,.3],[c3+1.4,1]),p:t>c4-.4?seg(t,c4-.4,c4+.7):0});trk(t,[[c2,[-22,22,62],[0,-6,-6]],[c3,[-10,20,64],[0,-10,-6]],[c5,[14,10,56],[2,-15,-8]]],42);const e=el('l150','num','<span style="display:block;height:6px;background:#fff"></span>');const p1=V(-28,.6,0).project(cam),p2=V(28,.6,0).project(cam),k=ez(seg(t,c2+.1,c2+.8));put(e,((p1.x+p2.x)*.25+.5)*W,(-(p1.y+p2.y)*.25+.5)*H-24,fio(t,c2+.1,c3));e.firstChild.style.width=(p2.x-p1.x)*.5*W*k+'px';txt('l15t','num','150 m',((p1.x+p2.x)*.25+.5)*W,(-(p1.y+p2.y)*.25+.5)*H-100,t,c2+.3,c3).style.fontSize='80px';dim('l90',-21,0,-30,seg(t,c3+.3,c3+1.4),fio(t,c3+.3,c5));pin('l90t','90 m',0,-21,-15,0,t,c3+.9,c5,-120,0)});
shot(c5-.05,t=>{lw(CN,t,{k:1});trk(t,[[c5,[-16,-16,22],[4,-27,-20]],[c6,[-6,-10,30],[3,-24,-30]],[c7,[10,16,58],[0,-14,-20]]],44);txt('m55','num','55 milhões de m³',960,190,t,at('cinquenta e cinco',3)-.1,c6).style.color=Y;const n=ez(seg(t,c6+.4,at('milhões de viagens',3)+.4));txt('via','num',(2.75*n).toFixed(2).replace('.',',')+' milhões<small>de viagens de caminhão</small>',960,200,t,c6+.4,c7).style.color=Y});
shot(c7-.05,t=>{lw(CN,t,{k:1});const q=at('sem o rio',3);trk(t,[[c7,[-34,24,88],[-46,-11,-8]],[c9,[-44,14,74],[-46,-12,-8]]],44);pin('ag','Rio Paraná',AZ,-96,-7,0,t,c8,c9,180,0);pin('sc','Canal seco',0,-8,-22,0,t,q,c9,0,0)});
shot(c9-.05,t=>{const q=at('com paredes',3);if(t<q-.1){lw(VA,t,{dig:1,arc:1,tk:'canal'});trk(t,[[c9,[-112,40,2],[-80,3,40]],[q,[-100,26,8],[-80,4,41]]],42);pin('p1','Parede',0,-86,11,41,t,c9+.6,q,0,-90)}else{lw(AR,t,{});trk(t,[[q-.1,[40,26,30],[-4,5,0]],[c10,[34,22,22],[-6,5,0]]],42)}});
shot(c10-.05,t=>{lw(AR,t,{push:t>at('fica mais',3)-.6?1:0});trk(t,[[c10,[16,44,30],[-6,5,0]],[c11,[8,50,20],[-6,5,0]]],42);pin('em','A água empurra',0,-20,13,8,t,at('mais a água',3)-.3,c11,0,0);pin('ap','A força vai para as pontas',Y,0,15,22,t,at('mais firme',3)-.2,c11,60,90)});
shot(c11-.05,t=>{lw(OV,t);trk(t,[[c11,[-5,3,17],[0,0,0]],[c12,[4,2.4,14.5],[0,0,0]]],40)});
shot(c12-.05,t=>{lw(VA,t,{dig:1,arc:1,ctl:ez(seg(t,c12+.5,c12+2)),tk:'canal'});trk(t,[[c12,[46,30,58],[4,6,44]],[c13,[36,17,51],[8,8,44]],[c14,[27,9,50],[8,4.6,44]]],40);txt('d12','num','12 passagens',440,150,t,at('doze passagens',3)-.1,c14).style.color=Y});
shot(c14-.05,t=>{lw(VA,t,{dig:1,arc:1,ctl:1,gate:t<c14+1.9?ez(seg(t,c14+.1,c14+1.3)):1-ez(seg(t,c14+1.9,c14+3.1)),tk:'canal'});trk(t,[[c14,[27,9,50],[8,4.6,44]],[B(4)-.4,[20,5.4,45],[8,4.2,44]]],40);clock('g12','Guarde estas 12 portas',960,170,t,c14+.2,B(4)-.4).style.fontSize='84px'});
// ═════════ 4 ═════════
let d1=at('O rio novo',4),d2=at('E elas estão',4),d3=at('Não dava',4),d4=at('Então os',4),d5=at('Começou no',4),d6=at('Um Dois Três',4),d7=at('Em três segundos',4),d8=at('E o rio Paraná',4);
shot(B(4)-.35,t=>{lw(VA,t,{dig:1,arc:1,ctl:1});trk(t,[[B(4)-.3,[-126,40,-4],[-80,3,38]],[d1,[-112,28,4],[-80,4,40]],[d2,[-102,20,10],[-80,4,41]]],42);txt('dt','num','20 de outubro de 1978',960,190,t,B(4)+.1,d1+.5).style.fontSize='92px'});
shot(d2-.05,t=>{lw(AR,t,{h:seg(t,d2,d2+2)*1.02});trk(t,[[d2,[24,9,18],[-8,6,2]],[d3,[14,7,10],[-11,6.4,0]]],42);txt('t58','num','58 toneladas<small>de dinamite</small>',1400,200,t,at('cinquenta e oito',4)-.1,d3).style.color=Y});
shot(d3-.05,t=>{lw(AR,t,{h:2});sh=.05;trk(t,[[d3,[-46,30,30],[0,6,0]],[d4,[-38,26,34],[4,6,0]]],42)});
shot(d4-.05,t=>{const q=at('vinte milésimos',4);lw(AR,t,{h:2,seq:t<d5?((t-d4)*7)%21:((t-d5)*9)%21});trk(t,[[d4,[26,16,14],[-9,6,0]],[d6-.3,[34,20,0],[-8,6,0]]],42);txt('ms','num','0,02 segundo<small>entre um grupo e outro</small>',960,190,t,q-.1,d5+.2).style.color=Y});
const e1=at('Dois Três',4),e2=at('Três Em três segundos',4);
shot(d6-.3,t=>{const X=e2+.15;if(t<X){lw(AR,t,{h:2});sh=.03;trk(t,[[d6-.3,[44,24,13],[-7,6,0]],[X,[36,21,18],[-7,6,0]]],42);[['1',d6],['2',e1],['3',e2]].forEach(([n,a],i,A)=>{const b=i<2?A[i+1][1]:X;const e=txt('ct'+n,'big',n,960,480,t,a-.05,b+.05);e.style.color=Y;e.style.fontSize='420px';pop(e,seg(t,a-.05,a+.15))})}else{const e=(t-X)*.62;lw(AR,t,{h:2,e,dl:1.35});sh=.5*Math.exp(-(t-X)*1.1);ex=1+.5*Math.exp(-(t-X)*5);trk(t,[[X,[36,21,18],[-7,6,0]],[d8,[44,44,44],[4,4,0]]],42);const c=Math.min(3,Math.max(0,(t-X)/(d8-X-.3)*3));clock('s3',c.toFixed(1).replace('.',',')+' s',1560,190,t,X+.1,d8+.1)}});
shot(d8-.05,t=>{lw(VA,t,{dig:1,ctl:1,cw:ez(seg(t,d8,d8+1.6)),blast:.45+(t-d8)*.8});trk(t,[[d8,[-104,44,4],[-60,2,42]],[B(5)-.4,[-10,96,104],[0,0,24]]],42)});
// ═════════ 5 ═════════
let f1=at('Porque agora',5),f2=at('Para secar',5),f3=at('Jogando pedra',5),f4=at('E aqui vem',5),f5=at('Tampe a',5),f6=at('Com o rio é',5),f7=at('E mais fácil',5),f9=at('E que tiveram',5),f10=at('Foram duas',5),f11=at('E o rio velho',5);
const f8b=at('Um dos engenheiros',5);

shot(B(5)-.35,t=>{lw(VA,t,{dig:1,ctl:1,cw:1});trk(t,[[B(5)-.3,[-20,108,106],[0,0,20]],[f2,[8,116,106],[0,0,20]]],42);pin('c1','Caminho novo',Y,0,6,44,t,at('dois caminhos',5)-.2,f2,0,90);pin('c2','Caminho velho',AZ,0,6,0,t,at('dois caminhos',5)+.2,f2,0,-60)});
shot(f2-.05,t=>{lw(FE,t,kf(t,[f2,1],[f4,.62]));trk(t,[[f2,[-46,44,44],[0,4,0]],[f3,[-26,26,40],[0,5,4]],[f4,[-14,20,34],[0,5,6]]],42);txt('p35','num','35 m<small>de profundidade</small>',1480,200,t,at('trinta e cinco',5)-.1,f4).style.color=Y});
shot(f4-.05,t=>{const q=at('com o dedo',5);lw(MG,t,seg(t,q-.1,q+.4));trk(t,[[f4,[-6,5,20],[2,.6,0]],[q,[0,4,17],[4,1,0]],[f6,[6,6,24],[11,2,0]]],42)});
shot(f6-.05,t=>{const g=kf(t,[f6,.6],[f7,.2],[f8b,.15]);lw(FE,t,g);sh=.04*seg(t,f7-.5,f7);trk(t,[[f6,[-20,40,30],[2,4,0]],[f7,[26,16,24],[0,5,0]],[f8b,[30,12,16],[2,5,-2]]],42);txt('vel','num','Água '+(1/Math.max(.2,g)).toFixed(1).replace('.',',')+'× mais rápida<small>nesta simulação</small>',960,180,t,at('mais rápida',5)-.5,f8b).style.color=Y});
shot(f8b-.05,t=>{lw(VA,t,{dig:1,ctl:1,cw:1,cof:.55,tk:'cof',vr:14});trk(t,[[f8b,[-66,34,40],[-32,4,0]],[f9,[-58,28,30],[-30,4,0]]],42);txt('oito','num','8.000 m³/s<small>nunca tinham desviado tanto</small>',1360,200,t,at('oito mil',5)-.1,f9).style.color=Y});
shot(f9-.05,t=>{const q=at('passavam só',5);lw(FE,t,kf(t,[f9,.15],[f10,.0]));trk(t,[[f9,[-34,20,24],[0,5,0]],[f10,[-26,30,30],[0,5,0]]],42);txt('cinco','num','5.000 m³/s<small>no dia de fechar</small>',1400,200,t,q,f10).style.color=AZ});
shot(f10-.05,t=>{lw(VA,t,{dig:1,ctl:1,cw:1,cof:mix(.6,1,ez(seg(t,f10,f10+1.8))),tk:'cof'});trk(t,[[f10,[-50,70,70],[-2,0,4]],[f11,[-30,64,72],[0,0,6]]],42);pin('m1','Muralha 1',0,-32,8,0,t,at('uma antes',5)-.1,f11,0,-80);pin('m2','Muralha 2',0,32,8,0,t,at('outra depois',5)-.1,f11,0,-80)});
shot(f11-.05,t=>{lw(SE,t,{mid:.93,tk:0});trk(t,[[f11,[-8,30,74],[-2,13,-6]],[B(6)-.4,[0,24,66],[0,14,-6]]],48)});
// ═════════ 6 ═════════
let g1=at('A água foi',6),g2=at('E apareceu',6),g3=at('O fundo do',6),g4=at('É aqui',6),g5=at('Anos depois',6),g6=at('Mas o rio',6),g7=at('O chão era',6),g8=at('E entre',6),g9=at('Pense numa',6),g10=at('ela escorrega',6),g11=at('Agora coloque',6),g12=at('E atrás',6),g13=at('A solução',6),g14=at('e encher',6),g15=at('Viraram',6),g16=at('Para a barragem',6);
shot(B(6)-.35,t=>{lw(SE,t,{mid:kf(t,[B(6)+.6,.93],[g3-.2,0]),bomba:1,tk:0});trk(t,[[B(6)-.3,[0,24,66],[0,14,-6]],[g2,[-6,18,56],[2,10,-8]],[g4,[-4,9,34],[4,4,-10]]],48);pin('bb','Bombas','#ff7a2e',-8,14,-5,t,at('as bombas',6)-.1,g1+.8,-60,-40)});
shot(g4-.05,t=>{lw(SE,t,{mid:0,bomba:1});trk(t,[[g4,[-20,5,8],[0,2.6,-12]],[g5,[14,6,14],[4,3,-14]]],46)});
shot(g5-.05,t=>{lw(SE,t,{mid:0});const q=at('o tamanho do',6);trk(t,[[g5,[20,3.6,4],[-14,8,-16]],[q,[8,6,22],[-20,13,-10]],[g6,[-2,14,44],[-24,16,-6]]],50)});
shot(g6-.05,t=>{lw(CM,t,{dam:0,ag:0,cam:t<g7,lava:t<g7-.05?1:seg(t,g7-.05,g8-.1)});trk(t,[[g6,[-30,14,54],[-6,-6,-8]],[g8,[-10,8,50],[0,-9,0]],[g9,[2,0,30],[0,-7,0]]],42);txt('lv','lb','Camadas de lava',960,190,t,g7+.6,g8);pin('cf','Camada fraca','#ff8a3c',0,-7.3,.4,t,at('a rocha era',6)-.1,g9,0,-110)});
shot(g9-.05,t=>{lw(BO,t,ez(seg(t,g10-.1,g10+.9)));trk(t,[[g9,[-7,5.4,13],[-1,.9,0]],[g11,[-3,3.6,12],[.6,.9,0]]],42)});
shot(g11-.05,t=>{lw(CM,t,{dam:ez(seg(t,g11,g11+1.5)),ag:t>g12-.1?1:0,s:t>g12+.3?.35*ez(seg(t,g12+.4,g13)):0,tr:t>g12+.4});trk(t,[[g11,[-20,22,86],[-2,10,-4]],[g12,[-40,20,80],[-8,10,-4]],[g13,[-22,8,62],[-4,2,-4]]],42);sh=t>g12+.4?.05:0;dim('h196',21,36,0,seg(t,at('cento e noventa',6)-.2,at('cento e noventa',6)+.8),fio(t,at('cento e noventa',6)-.2,g12+.2));pin('h19t','196 m',0,21,18,0,t,at('cento e noventa',6)+.2,g12+.2,130,0)});
shot(g13-.05,t=>{lw(CM,t,{tn:seg(t,g13+.6,g14-.2),cc:seg(t,g14,g14+1.3)});trk(t,[[g13,[-14,2,48],[-4,-6,0]],[g14,[0,-2,44],[0,-6.6,0]],[g15,[4,0,48],[0,-6,0]]],42);txt('t8','num','8 túneis',960,170,t,at('oito túneis',6)-.1,g14).style.color=Y});
shot(g15-.05,t=>{lw(CM,t,{tn:1,cc:1});trk(t,[[g15,[-14,-3,26],[-8,-7,0]],[g16,[-6,4,58],[-2,0,-2]],[B(7)-.4,[-10,16,84],[-2,8,-4]]],42);pin('tv','Travas de concreto','#f1ede4',-3.5,-7.3,.5,t,g15+.1,g16+.6,0,120)});
// ═════════ 7 ═════════
let h1=at('Sete cabos',7),h2=at('Neles',7),h3=at('Num único',7),h4=at('É como',7),h5=at('No auge',7),h6=at('E nem todos',7),h7=at('foram cento',7),h8=at('Em quatro anos',7),h9=at('Faltava devolver',7);
const dk=t=>kf(t,[B(7),.0],[h3,.22],[h5,.55]);
shot(B(7)-.35,t=>{lw(TV,t,{w:0,cab:1,dam:dk(t)});trk(t,[[B(7)-.3,[-24,8,30],[0,6,-24]],[h1,[-10,14,48],[0,14,-24]],[h2,[4,34,66],[0,28,-24]]],44);pin('cb','7 cabos de aço',0,0,43,-20,t,at('cabos de',7)-.1,h2,0,-60)});
shot(h2-.05,t=>{lw(TV,t,{w:0,cab:1,dam:dk(t)});trk(t,[[h2,[-14,44,10],[0,34,-26]],[h3,[8,42,8],[-2,30,-28]]],46);txt('b8','num','8 m³<small>em cada caçamba</small>',1480,220,t,at('oito metros',7)-.1,h3).style.color=Y});
shot(h3-.05,t=>{lw(TV,t,{w:0,cab:1,dam:dk(t)});trk(t,[[h3,[24,24,56],[0,14,-24]],[h5,[-20,28,60],[0,15,-24]]],44);const n=ez(seg(t,h3+.6,at('sete mil',7)+.7));txt('m7','num',Math.round(7207*n).toLocaleString('pt-BR')+' m³<small>em um único dia</small>',480,200,t,h3+.5,h4+.1).style.color=Y;clock('ph','1 prédio de 10 andares<small>a cada hora</small>',960,170,t,h4+.3,h5).style.fontSize='84px'});
shot(h5-.05,t=>{lw(GE,t,seg(t,h5-.1,h5+2));trk(t,[[h5,[-22,7,16],[-4,1,-10]],[h6,[8,9,15],[-2,1,-12]]],44);txt('q40','num','40 mil pessoas',960,170,t,at('quarenta mil',7)-.1,h6).style.color=Y});
shot(h6-.05,t=>{lw(CP,t);bs=.05;trk(t,[[h6,[-7,3,8],[-2,.4,-4]],[h8,[2,8,15],[0,0,-7]]],42);txt('n106','num','106 mortes<small>na obra, entre 1978 e 1984. Número oficial</small>',960,190,t,h7-.1,h8)});
shot(h8-.05,t=>{lw(TV,t,{w:0,cab:1,dam:mix(.5,1,ez(seg(t,h8,h8+3.2)))});trk(t,[[h8,[-20,10,46],[0,10,-24]],[h9,[12,16,72],[0,17,-24]]],44);dim('h65',44,34,0,seg(t,at('altura de um',7)-.4,at('altura de um',7)+.6),fio(t,at('altura de um',7)-.4,h9));txt('a65','num','65 andares',480,190,t,at('sessenta e cinco',7)-.1,h9).style.color=Y});
shot(h9-.05,t=>{lw(VA,t,{dig:1,ctl:1,cw:1,cof:1,mid:0,dam:1});trk(t,[[h9,[-70,66,84],[-4,4,14]],[B(8)-.4,[-50,62,94],[2,3,20]]],42)});
// ═════════ 8 ═════════
let i1=at('Cinco e quarenta',8),i2=at('Lembra das',8),i3=at('Elas começam',8),i4=at('Oito minutos',8),i5=at('E o rio Paraná',8),i6=at('Abaixo da',8),i7=at('Acima a',8),i8=at('O plano',8),i9=at('Só que o rio',8);
const gk=t=>kf(t,[i3,.0],[i5-.1,1]);
shot(B(8)-.35,t=>{lw(PO,t,0);trk(t,[[B(8)-.3,[-40,26,72],[0,12,0]],[i2,[-16,18,66],[0,12,0]]],44);txt('d13','num','13 de outubro de 1982',960,170,t,B(8)+.1,i1+.1).style.fontSize='92px';clock('h545','5h45',960,190,t,i1+.1,i3)});
shot(i2-.05,t=>{lw(PO,t,gk(t),mix(1,.35,seg(t,i4,i6)));trk(t,[[i2,[-16,18,66],[0,12,0]],[i4,[10,12,48],[0,9,2]],[i6,[22,10,52],[-2,6,2]]],44);const m=Math.min(53,45+Math.floor(8.01*seg(t,i3,i5-.2)));clock('h5m','5h'+m,1580,170,t,i3,i6);txt('f8','num','8 minutos',420,170,t,i4,i6)});
shot(i6-.05,t=>{lw(PO,t,1,mix(.6,0,ez(seg(t,i6,i7-.6))));trk(t,[[i6,[26,16,96],[0,0,30]],[i7,[-18,6,80],[2,-1,20]]],44);txt('ab','lb','Abaixo da barragem',960,170,t,i6+.4,i7)});
shot(i7-.05,t=>{const L=kf(t,[i7,14],[B(9)-.4,16]);const pl=t>i8+.4?14+.35*seg(t,i8+.4,B(9)):null;lw(EN,t,{L,d:6,up:1,pl});trk(t,[[i7,[-58,24,80],[-34,14,-6]],[i9,[-40,24,96],[-20,16,-6]],[B(9)-.4,[-30,20,90],[-20,16,-6]]],42);txt('p90','num','Plano: 90 dias',960,170,t,at('Noventa dias',8)-.2,i9+.2).style.color=Y;if(t>i9)ex=mix(1,.75,seg(t,i9,B(9)-.4))});
// ═════════ 9 ═════════
let j1=at('E veio a',9),j2=at('A água subia',9),j3=at('É mais do',9),j4=at('E não existia',9),j5=at('e a próxima',9),j6=at('Até a água',9),j7=at('Dia dez',9),j8=at('Dia doze',9),j9=at('Dia catorze',9),j10=at('Na manhã',9),j11=at('Cem metros',9),j12=at('O que era',9),j13=at('E a barragem',9);
const dia_=t=>kf(t,[B(9)-.3,1],[j2,3],[j4,6],[j6,8.5],[j7,10],[j8,12],[j9,14]),lv=t=>14+20*(dia_(t)-1)/13;
const rel=(t,a,b)=>{const d=Math.min(14,Math.floor(dia_(t)+.001));clock('dia','Dia '+d,1590,170,t,a,b)};
const RA=[B(9)+.05,j1+.9,j2+1.3,j4-.02,j5+2.3];
shot(B(9)-.35,t=>{lw(EN,t,{L:lv(t),d:6,raio:RA,ch:.35+.65*seg(t,B(9)-.3,B(9)+1),up:1,pl:14+20*dia_(t)/90});trk(t,[[B(9)-.3,[-78,34,64],[-60,16,-14]],[j2,[-56,26,84],[-30,16,-8]]],42);rel(t,B(9)+.3,j2);txt('q4','num','Maior enchente<br>em 40 anos',480,210,t,j1+.6,j2).style.fontSize='84px'});
shot(j2-.05,t=>{lw(EN,t,{raio:RA,L:lv(t),d:6,ch:1,up:t>j3,pl:14+20*dia_(t)/90});t<j3-.2?trk(t,[[j2,[-80,27,28],[-95,17,-14]],[j3,[-90,25,20],[-102,19,-16]]],44):trk(t,[[j3-.2,[-48,24,76],[-26,18,-4]],[j4,[-34,26,88],[-20,18,-4]]],42);rel(t,j2,j4);txt('m7d','num','+7 m por dia',480,190,t,at('sete metros',9)-.1,j4).style.color=AZ;pin('pln','Plano',Y,-62,14+20*dia_(t)/90,1,t,j3-.2,j4,0,56)});
shot(j4-.05,t=>{lw(EN,t,{raio:RA,L:lv(t),d:6,ch:1,up:1});trk(t,[[j4,[34,20,70],[8,14,-6]],[j5,[10,34,60],[-4,24,-6]],[j6,[-24,44,48],[-4,35,-8]],[j7,[-42,40,58],[-8,30,-8]]],42);rel(t,j4,j7);pin('vt','Vertedouro',RD,-2,38,-8,t,at('o vertedouro',9)-.1,j7,0,-90)});
shot(j7-.05,t=>{lw(EN,t,{raio:[j7,j8,j9],L:lv(t),d:6,ch:1,up:1});trk(t,[[j7,[-50,34,60],[-14,28,-8]],[j10,[-34,40,44],[-8,33,-8]]],42);sh=.03;const q=t<j8?10:t<j9?12:14;const e=clock('dg','Dia '+q,960,200,t,j7,j10);e.style.fontSize='190px';pop(e,Math.min(1,(t-(t<j8?j7:t<j9?j8:j9))/.18))});
shot(j10-.05,t=>{lw(EN,t,{L:34,d:6,cl:1,ch:.25*(1-seg(t,j10,j12)),pl:t>j11?14:null});trk(t,[[j10,[-26,42,34],[-6,34,-8]],[j11,[-34,30,74],[-20,24,-4]],[j12,[-40,26,92],[-20,20,-4]]],42);dim('c100',-52,34,14,seg(t,j11,j11+.9),fio(t,j11,j12));pin('c10t','100 m',0,-52,24,0,t,j11+.2,j12,150,0);txt('d27','num','27 de outubro',960,170,t,at('vinte e sete',9)-.1,j11).style.fontSize='92px'});
shot(j12-.05,t=>{lw(VA,t,{dig:1,ctl:1,gate:1,dam:1,lvl:18.6,down:2.6});trk(t,[[j12,[-96,74,84],[-10,8,6]],[j13,[-60,72,96],[-4,8,12]],[B(10)-.4,[30,58,104],[0,8,14]]],42);txt('x90','num','<s style="opacity:.55">90 dias</s> 14 dias',960,170,t,at('levou duas',9)-.2,j13+.2).style.color=Y});
// ═════════ 10 ═════════
let k1=at('Ele cobriu',10),k2=at('Milhares',10),k3=at('Mais de trinta',10),k4=at('E Sete Quedas',10),k5=at('desapareceu',10),k6=at('Itaipu virou',10),k7=at('E esse foi',10);
shot(B(10)-.35,t=>{lw(VA,t,{dig:1,ctl:1,gate:1,dam:1,lvl:18.6,down:2.6});trk(t,[[B(10)-.3,[-120,60,60],[-60,18,0]],[k1+.5,[-104,26,26],[-70,17,-6]]],42)});
shot(k1+.45,t=>{lw(FU,t);bs=.2;trk(t,[[k1+.4,[-10,22,40],[2,6,-6]],[k2,[8,10,28],[0,5,-20]],[k3,[2,6,6],[-10,5,-34]]],48)});
shot(k3-.05,t=>{lw(RE,t-k3+2);trk(t,[[k3,[-12,7,18],[-6,1.6,0]],[k4,[4,5,17],[-1,1.8,0]]],42);txt('a36','num','36 mil animais<small>resgatados</small>',1400,190,t,at('trinta e seis',10)-.1,k4).style.color=Y});
shot(k4-.05,t=>{lw(QU,t,ez(seg(t,k5-.5,k6-.1))*.98);trk(t,[[k4,[-46,18,52],[-14,11,-6]],[k5,[-8,26,66],[0,12,-6]],[k6,[14,34,72],[2,20,-8]]],44);pin('sq','Sete Quedas',AZ,0,27,-10,t,k4+.3,k5+.6,0,-90)});
shot(k6-.05,t=>{const q=seg(t,k7-.2,k7+.4);lw(EN,t,{L:34,d:9,us:1});trk(t,[[k6,[58,24,54],[30,13,-2]],[B(11)-.4,[36,30,92],[4,16,-6]]],42);ex=mix(1,.8,q)});
// ═════════ 11 ═════════
let l1=at('Ele continua',11),l2=at('Hoje a água',11),l3=at('E o fundo',11),l4=at('Com uma parede',11),l5=at('Tiraram um',11),l6=at('construíram na',11),l7=at('e devolveram',11),l8=at('E no fim',11),l9=at('Qual obra',11);
shot(B(11)-.35,t=>{lw(VA,t,{dig:1,ctl:1,cw:1,cof:1,mid:0,dam:1});ex=1.2;trk(t,[[B(11)-.3,[44,60,100],[0,2,30]],[l2,[34,20,54],[6,7,44]]],42);pin('rm','O rio de mentira',Y,40,6,44,t,B(11)+.2,l1+.6,0,90)});
shot(l2-.05,t=>{lw(EN,t,{L:34,d:9,us:1});trk(t,[[l2,[-10,30,40],[4,24,0]],[at('passa para',11),[26,14,40],[24,8,0]],[l3,[44,18,46],[32,12,0]]],42)});
shot(l3-.05,t=>{lw(SE,t,{mid:ez(seg(t,l3+.6,l4+.4))});ex=mix(1,.42,ez(seg(t,l3+.4,l4+1)));trk(t,[[l3,[-18,5,14],[2,3,-10]],[l5,[-10,14,46],[0,10,-8]]],46)});
shot(l5-.05,t=>{const dn=t>l7;lw(VA,t,{dig:ez(seg(t,l5-.2,l5+1)),cw:seg(t,l5+.8,l5+1.4),ctl:t>l5+1?1:0,cof:seg(t,l5+.8,l6-.1),mid:t>l6-.2?0:4,dam:ez(seg(t,l6-.1,l7-.1)),lvl:dn?kf(t,[l7,4.06],[l8+.6,18.6]):4,down:dn?2.8:4});trk(t,[[l5,[-70,62,88],[0,4,14]],[l8,[-56,48,80],[-4,8,12]],[l9,[-74,40,58],[-14,12,6]]],42)});
shot(l9-.05,t=>{lw(VA,t,{dig:1,ctl:1,gate:1,dam:1,lvl:18.6,down:2.8});trk(t,[[l9,[-74,40,58],[-14,12,6]],[FIM,[-30,66,118],[0,8,10]]],42);txt('qob','num','Qual obra a gente<br>abre agora?',620,240,t,l9+.3,FIM-.6);el('fim','fim','').style.opacity=ez(seg(t,FIM-.7,FIM))});
T.sort((a,b)=>a[0]-b[0]);window.CORTES=T.map(x=>x[0]);
const _px=new Uint8Array(4);window.PERF={sc:()=>rp.scene,rd,ao,bl,rt:comp.renderTarget1,comp,sync:()=>{const g=rd.getContext();g.bindFramebuffer(g.FRAMEBUFFER,null);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,_px)}};window.renderFrame=t=>{reset();let i=T.length-1;while(i>0&&T[i][0]>t)i--;if(lz.va?.gl&&!(t>=b7-.05&&t<B(3)-.35))lz.va.gl.visible=false;T[i][1](t);if(sh){cam.position.x+=Math.sin(t*91)*sh;cam.position.y+=Math.cos(t*77)*sh;cam.updateMatrixWorld()}bl.strength=bs;rd.toneMappingExposure=ex;prepara(S,rd);rp.scene=ao.scene=S;comp.render()};
await document.fonts.load('800 40px M');await document.fonts.load('900 40px M');const q=new URLSearchParams(location.search).get('t');renderFrame(q?+q:0);window.READY=true;
