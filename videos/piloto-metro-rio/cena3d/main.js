import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {c01,ez,mix,seg,ui,pin} from './lib.js';import {city} from './city.js';import {tbm,map,cross} from './extra.js';
const W=1920,H=1080,rd=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rd.setSize(W,H);rd.localClippingEnabled=true;rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;rd.toneMapping=THREE.ACESFilmicToneMapping;rd.toneMappingExposure=1;document.body.prepend(rd.domElement);
const cam=new THREE.PerspectiveCamera(35,W/H,.5,900);
const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(rd,rt),rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.22,.5,.92);comp.addPass(bl);comp.addPass(new OutputPass());
const C=city(),T=tbm(),P=map(),X=cross();const TY=C.TY,R=C.R;
const vin=ui('vin','');vin.style.opacity=1;
const lb=(h,c)=>{const e=ui('lb',h);if(c)e.style.setProperty('--c',c);return e};
const U={rio:lb('Rio Pinheiros','#5cc3d6'),lin:lb('Metrô <small>Linha 4-Amarela</small>'),tat:lb('Tatuzão <small>9,46 m de diâmetro</small>'),nao:ui('big','NÃO FOI ELE'),agua:lb('Água','#5cc3d6'),solo:lb('Terra mole e encharcada','#c08a55'),rocha:lb('Rocha','#aab0bd'),prof:lb('cerca de 30 m <small>previsão do projeto</small>'),s1:ui('st','<b>1</b>Furar'),s2:ui('st','<b>2</b>Carregar'),s3:ui('st','<b>3</b>Detonar'),s4:ui('st','<b>4</b>Retirar as pedras'),s5:ui('st','<b>5</b>Arcos de aço'),s6:ui('st','<b>6</b>Concreto projetado'),con:lb('Concreto','#e2dfd6'),arco:lb('A rocha forma um arco'),fr:lb('Trecho mais fraco?','#ff5a36'),est:lb('Obra da estação Pinheiros <small>12 de janeiro de 2007 · 7 mortos</small>','#ffffff'),exp:lb('Trecho sob o rio <small>aberto com explosivo</small>','#ff5a36'),sen:lb('Tatuzão'),ilu:ui('src','Ilustração fora de escala')};
U.nao.style.color='#ff5a36';const dim=ui('dim','');P.st.forEach(p=>p.el=lb(p.n));const fim=ui('fim','');
const all=[...Object.values(U),dim,...P.st.map(p=>p.el)];
const fio=(t,a,b,d=.3)=>Math.min(seg(t,a,a+d),1-seg(t,b-d,b));
const V=(...a)=>new THREE.Vector3(...a);
const look=(p,q,f=35)=>{cam.fov=f;cam.position.copy(p);cam.lookAt(q);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const lk=(a,b,k)=>a.clone().lerp(b,k);
const reset=()=>{all.forEach(e=>e.style.opacity=0);C.cut.constant=150;C.setF(400);C.guide.visible=false;C.gt.forEach(g=>g.visible=false);for(const k of['train','drill','load','shot','ghost'])C[k].visible=false;C.lid.visible=true;C.shaft.visible=false;C.shl.intensity=0;C.arcs.forEach(a=>a.visible=false);C.holes.concat(C.chg).forEach(h=>h.visible=false);C.debris(0);C.blast(0,99,0);C.drops.visible=C.spray.visible=false;C.pl.forEach(p=>p.intensity=0);C.L.s.intensity=3.2;C.L.h.intensity=1.1;rd.toneMappingExposure=1;C.S.background.set(0xbfd6ea);C.S.fog.color.set(0xbfd6ea);C.S.fog.near=230;C.S.fog.far=640;fim.style.opacity=0};
const mm=new THREE.Matrix4();
// ── ciclo: posição da frente f
const cycle=(t,f0,adv)=>{                           // t: tempo real entre 34.8 e 53.4
  const B=43.4,after=t>=B,f=after?f0-adv:f0;C.setF(f,after?adv+1.2-(adv+.2)*ez(seg(t,50.5,53)):1);
  C.pl[0].position.set(f+7,TY+2,2.5);C.pl[0].intensity=85;C.pl[1].position.set(f+22,TY+2,2.5);C.pl[1].intensity=85;
  // perfuratriz
  const back=ez(seg(t,41,42.9))*34+(1-ez(seg(t,35,37.6)))*22;C.drill.visible=t<43;C.drill.position.set(f0+4.9+back,TY-R+.55,-2.4);
  const st=.72,k=Math.max(0,(t-37.9)/st),n=Math.min(6,Math.floor(k)),fr=t<37.9||n>=6&&k>7?0:k-n;for(const i of[0,1]){const h=Math.min(6,n);const yT=C.HY[i?6-h:h]-(-R+.55);C.setBoom(i,mix(2.4,yT,ez(seg(t,36.6,37.8))),fr<.8?fr*1.9:(1-fr)*9)}
  C.HY.forEach((y,i)=>{const d=t<37.9?0:c01(Math.max(k-i,k-(6-i)))*3.2;const h=C.holes[i];h.visible=!after&&d>.02;h.scale.x=Math.max(.01,d);h.position.set(f0-d/2,TY+y,.05);const c=C.chg[i],q=ez(seg(t,41.5+i*.13,41.9+i*.13));c.visible=!after&&q>.01;c.scale.x=Math.max(.01,2.7*q);c.position.set(f0-3-0+1.35*q+.0,TY+y,.07);c.material.color.set(Math.sin(t*22)>0&&t>42.4?0xffe14a:0xff3b1f)});
  const im=C.blast(t,B,f);
  if(after)C.debris(1,f0,seg(t,B,B+.8),seg(t,45.7,47.4));
  const lp=seg(t,45,47.8);C.load.visible=t>44.9&&t<48;C.load.position.set(f+2.6+16*(1-ez(seg(t,44.9,45.9)))+2.2*Math.sin(seg(t,45.9,47)*Math.PI*2)**2+26*ez(seg(t,47,48)),TY-R+.55,-2.4);
  C.arcs.forEach((a,i)=>{const q=ez(seg(t,48.9+i*.4,49.3+i*.4));a.visible=q>.01;a.position.set(f+.8+i*1.35,TY-3*(1-q),0);a.scale.setScalar(.6+.4*q)});
  C.shot.visible=t>49.4;const sx=f+7.5+18*(1-ez(seg(t,49.4,50.5)));C.shot.position.set(sx,TY-R+.55,-2.4);const sw=Math.sin((t-50.4)*3.2),ax=mix(f+4.2,f+1.6,ez(seg(t,50.6,53)))-sx,ay=5.4+sw*1.1,dx=ax-.8,dy=ay-2.4;C.arm.scale.x=Math.hypot(dx,dy);C.arm.position.set((ax+.8)/2,(ay+2.4)/2,0);C.arm.rotation.z=Math.atan2(-dy,-dx);
  C.spray.visible=t>50.6&&t<53.4;for(let i=0;i<120;i++){const q=C.dd[i],u=(q.a+t*3.1)%1;mm.makeTranslation(sx+ax-1.9*u*(.6+q.b*.6),TY-R+.55+ay+(3.1-sw*.9)*u*(.6+q.c*.4),-2.4+(q.d-.5)*2.2*u);C.spray.setMatrixAt(i,mm)}C.spray.instanceMatrix.needsUpdate=true;return im};
const F0=-6;let S;
window.renderFrame=t=>{reset();bl.strength=.22;C.ripple(t);C.cars(t);let sh=0;
 if(t<7.3){S=C.S;const k=ez(t/7.3);look(lk(V(-96,58,128),V(-26,86,96),k),lk(V(16,0,-40),V(0,-2,-14),k),36);
   if(t>4){C.guide.visible=true;const q=ez(seg(t,4.2,5));C.guide.scale.x=170*q;C.guide.position.set(-85+85*q,-1,-6);C.guide.material.opacity=.42;C.gt.forEach((g,i)=>{const x=-95+(t-4.5)*62-i*18.3;g.visible=t>4.5&&Math.abs(x)<84;g.position.set(x,-1,-6)})}
   pin(U.rio,cam,0,0,-62,fio(t,2.4,4.6),0,-20);pin(U.lin,cam,46,0,-6,fio(t,6.0,7.5),60,-120)}
 else if(t<11.2){S=T.S;const k=(t-7.3)/3.9;T.H.rotation.z=-t*.75;look(lk(V(-7.5,-1.2,21),V(-4.6,.2,16.5),ez(k)),V(.3,-.2,0),36);pin(U.tat,cam,-4.4,3.6,1,fio(t,8.9,10.6),-140,-30);
   const q=seg(t,10.55,10.75);U.nao.style.opacity=q;U.nao.style.transform=`translate(-50%,-50%) scale(${mix(1.5,1,ez(q))})`;rd.toneMappingExposure=mix(1.15,.42,q)}
 else if(t<16.5){S=P.S;const k=ez(seg(t,11.2,16.5));look(lk(V(-22,27,34),V(8,31,33),k),lk(V(-14,0,1),V(4,0,-4),k),36);
   const q=ez(seg(t,12.5,15.9)),u=mix(P.uF,.985,q);P.yel.visible=q>.002;P.cut(P.yel,q);P.red.visible=false;const p=P.crv.getPointAt(u),d=P.crv.getTangentAt(u);P.head.visible=true;P.head.position.set(p.x,1.15,p.z);P.head.rotation.y=-Math.atan2(d.z,d.x);
   P.st.forEach((s,i)=>pin(s.el,cam,s.v.x,1.2,s.v.z,[fio(t,11.3,13),fio(t,11.3,15.2),fio(t,12.8,16.9),fio(t,15.2,17)][i],0,i==3?-70:80));pin(U.sen,cam,p.x,2.4,p.z,fio(t,11.3,12.8),0,-60)}
 else if(t<19.8){if(t<18.3){S=P.S;look(lk(V(-16,20,25),V(-20,12,17),ez(seg(t,16.5,18.3))),V(-20.5,0,4),36);P.yel.visible=true;P.cut(P.yel,1);P.head.visible=false;const q=ez(seg(t,16.7,17.8));P.red.visible=q>.01;P.cut(P.red,q);P.st.slice(0,2).forEach(s=>pin(s.el,cam,s.v.x,1.2,s.v.z,1,0,90));pin(U.exp,cam,-20.5,2,4,fio(t,17,18.6),0,-150)}
   else{S=C.S;C.cut.constant=0;const f=t<18.8?0:-4;C.setF(f,5);C.pl[0].position.set(f+8,TY+2,3);C.pl[0].intensity=120;const k=C.blast(t,18.8,f);sh=k*.5;look(V(9-(t-18.3)*1.5,TY+3.5,25),V(1,TY,-1),35);C.S.background.set(0x1a1d24)}}
 else if(t<34.8){S=C.S;const c=ez(seg(t,20,21.6));C.cut.constant=mix(150,0,c);C.setF(400);
   const a=lk(V(-40,62,150),V(-14,6,128),ez(seg(t,19.8,22.2))),b=lk(V(0,-4,-20),V(0,-13,0),ez(seg(t,19.8,22.2)));const z=ez(seg(t,25.8,27)),e=ez(seg(t,28.9,30.6));a.lerp(V(-10,-6,82),z).lerp(V(10,-14,122),e);b.lerp(V(0,-10,0),z).lerp(V(6,-17,0),e);look(a,b,36);
   pin(U.agua,cam,-12,-4.6,0,fio(t,22.2,25.6));pin(U.solo,cam,58,-9.5,0,fio(t,23.9,26),-60,0);
   // túnel raso com vazamento
   const g=fio(t,25.9,30.6,.4);C.ghost.visible=g>.01;const y=mix(-13,TY,ez(seg(t,29.3,30.6)));C.ghost.position.y=y;C.ghost.material.opacity=.42*g;C.ghost.material.color.set(t>29.4?0xffcb2e:0xff4433);C.drops.visible=t>26.9&&t<29.5;for(let i=0;i<160;i++){const q=C.dd[i%150],u=((q.a+i*.013+t*.95)%1),on=(t-26.9)>u*.6;const x=(q.b-.5)*5*(1-u)+(q.c-.5)*3+0;on?mm.makeTranslation(x,mix(-7.4,-16.6,u*u),.5+q.d):mm.copy(C.hid);C.drops.setMatrixAt(i,mm)}C.drops.instanceMatrix.needsUpdate=true;
   if(t>30.5){C.setF(75-150*ez(seg(t,30.7,33.4)),4);C.pl[0].position.set(20,TY+2,4);C.pl[0].intensity=200*seg(t,31.5,33)}
   const o=fio(t,31.8,34.9);const v0=V(44,0,0).project(cam),v1=V(44,TY,0).project(cam);dim.style.left=(v0.x*.5+.5)*W+'px';dim.style.top=(-v0.y*.5+.5)*H+'px';dim.style.height=Math.max(0,(v0.y-v1.y)*.5*H*ez(seg(t,31.7,32.4)))+'px';dim.style.opacity=o;pin(U.prof,cam,44,-14,0,o,190,0);pin(U.rocha,cam,-44,-24,0,fio(t,33.9,35.4),0,-10);U.ilu.style.opacity=.8*fio(t,22,34.8)}
 else if(t<53.4){S=C.S;C.cut.constant=0;C.S.background.set(0x1a1d24);C.L.s.intensity=2.4;C.L.h.intensity=.85;const im=cycle(t,F0,3.2);sh=im*.6;
   const z=ez(seg(t,37.6,40)),m=ez(seg(t,43.2,46)),n=ez(seg(t,47.5,49.5));const a=lk(V(8,TY+5,34),V(-1,TY+1.6,24),z).lerp(V(4,TY+4,31),m).lerp(V(-3,TY+2,23),n),b=lk(V(2,TY,-2),V(-2.5,TY,-1),z).lerp(V(0,TY,-1),m).lerp(V(-4.2,TY+.2,-1),n);a.x+=.5*Math.sin(t*.4);look(a,b,35);
   U.s1.style.opacity=fio(t,37.9,41.4,.2);U.s2.style.opacity=fio(t,41.4,43.2,.2);U.s3.style.opacity=fio(t,43.2,45.4,.2);U.s4.style.opacity=fio(t,45.4,48.7,.2);U.s5.style.opacity=fio(t,48.7,50.3,.2);U.s6.style.opacity=fio(t,50.3,53.4,.2)}
 else if(t<58.3){S=C.S;C.cut.constant=0;const N=6,q=(t-53.6)/.62,i=Math.max(0,Math.min(N,Math.floor(q)+1)),f=t<53.6?20:20-Math.min(N,i)*13.4;C.setF(f,5);const tb=53.6+(i-1)*.62;if(i>0)sh=C.blast(t,tb,f)*.35;C.pl[0].position.set(f+10,TY+2,4);C.pl[0].intensity=110;C.pl[1].position.set(f+34,TY+2,4);C.pl[1].intensity=110;
   const k=ez(seg(t,53.4,58.3));look(lk(V(26,-16,96),V(-22,-4,122),k),lk(V(12,-22,0),V(-12,-15,0),k),36);C.train.visible=t>57.3;C.train.position.x=60-(t-57.3)*30;U.ilu.style.opacity=.8*fio(t,54,58.3)}
 else if(t<69.5){S=X.S;const k=ez(seg(t,58.3,64)),e=ez(seg(t,65.8,68.2));look(lk(V(-7,2,20),V(-3,3.4,29),k).lerp(V(4,3,38),e),lk(V(0,0,-2),V(0,2.3,0),k).lerp(V(4.5,1,0),e),35);
   const f=1-seg(t,65.7,66.3);X.arcG.forEach((m,i)=>{const q=ez(seg(t,62.9+i*.3,63.8+i*.3));m.geometry.setDrawRange(0,Math.floor(m.geometry.index.count/60*.999*q/1)*60);m.visible=q>.01&&f>.01;m.material.opacity=f*(.8+.2*Math.sin(t*4-i));});
   X.ar.forEach((a,i)=>{const q=ez(seg(t,60.4+i*.06,61+i*.06)),mv=ez(seg(t,62.9,64)),th=a.userData.th,rr=mix(11.8,10.6,q)+.25*Math.sin(t*3);a.visible=q>.01&&f>.01;a.position.set(Math.cos(th)*rr,Math.sin(th)*rr,.3);a.rotation.z=th-Math.PI/2;a.scale.setScalar(q*Math.max(.01,f))});
   pin(U.con,cam,-3.1,-3.1,0,fio(t,59.6,62.6),-190,60);pin(U.arco,cam,12.5,-3.4,0,fio(t,63.2,65.9),0,0);
   X.scan.visible=t>66&&t<69.5;const u=((t-66)*.62)%1;X.scan.scale.setScalar(4.6+u*18);X.scan.material.opacity=(1-u)*.95;X.z.material.opacity=.38*ez(seg(t,67.2,68.2))*(.85+.15*Math.sin(t*6));pin(U.fr,cam,12.6,3,0,fio(t,68,69.7),0,0)}
 else{S=C.S;C.lid.visible=false;C.shaft.visible=true;C.shl.intensity=500;C.L.s.intensity=1.5;C.L.h.intensity=.75;C.S.background.set(0x8d9aa6);C.S.fog.color.set(0x8d9aa6);C.S.fog.near=130;C.S.fog.far=330;const k=ez(seg(t,69.5,78));look(lk(V(-34,56,52),V(8,66,30),k),lk(V(48,0,-28),V(66,-6,-32),k),36);pin(U.rio,cam,-4,0,-30,fio(t,71,73),0,0);U.est.style.left='50%';U.est.style.top='900px';U.est.style.opacity=fio(t,72.6,79);fim.style.opacity=ez(seg(t,76.9,78))}
 if(sh){cam.position.x+=Math.sin(t*91)*sh;cam.position.y+=Math.cos(t*77)*sh;cam.updateMatrixWorld()}
 rp.scene=S;comp.render()};
await document.fonts.load('800 40px M');window.READY=true;const q=new URLSearchParams(location.search).get('t');renderFrame(q?+q:0);
