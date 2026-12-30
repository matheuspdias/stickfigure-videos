import * as THREE from 'three';
import {c01,ez,mix,seg,rng,canvas,rockTex,std,box,cyl,sun} from './lib.js';
export function tbm(){const S=new THREE.Scene();S.background=new THREE.Color(0x14171d);S.fog=new THREE.Fog(0x14171d,22,60);
  S.add(new THREE.HemisphereLight(0xaec6e8,0x4a3a2c,.7));const k=new THREE.SpotLight(0xfff0d8,900,70,.75,.6,1.6);k.position.set(9,11,19);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0006;k.target.position.set(0,0,-2);S.add(k,k.target);const b=new THREE.PointLight(0x5fa0ff,260,50,1.6);b.position.set(-12,4,8);S.add(b);
  const rk=rockTex(41,[96,84,74]);rk.repeat.set(5,3);const tun=new THREE.Mesh(new THREE.CylinderGeometry(5.3,5.6,44,56,1,true).rotateX(Math.PI/2),std({map:rk,side:THREE.BackSide,roughness:1}));tun.position.z=6;tun.receiveShadow=true;S.add(tun);
  const w=std({color:0xb9bfc6,roughness:.5,metalness:.3}),bl=std({color:0x2b6cb0,roughness:.4,metalness:.3}),dk=std({color:0x191c21,roughness:.9}),st=std({color:0xaab0b8,roughness:.3,metalness:.8}),ye=std({color:0xf0b323,roughness:.4});
  const shield=cyl(4.73,9,w,0,0,-5.2,'z',4.73,64);S.add(shield);
  const H=new THREE.Group();H.add(cyl(4.62,.5,dk,0,0,-.5,'z',4.62,64));const rim=new THREE.Mesh(new THREE.TorusGeometry(4.6,.22,12,72),st);rim.castShadow=true;H.add(rim);
  for(let i=0;i<8;i++){const g=new THREE.Group();g.rotation.z=i*Math.PI/4;g.add(box(1.15,4.2,.6,i%2?bl:w,0,2.5,0));for(let j=0;j<5;j++){const y=1.1+j*.8;if(i%2)g.add(cyl(.33,.2,st,0,y,.36,'x',.33,24));else for(const s of[-1,1]){const t=box(.3,.34,.34,ye,s*.55,y,.34);t.rotation.z=s*.3;g.add(t)}}H.add(g)}
  H.add(cyl(1.05,.9,bl,0,0,.1,'z',1.05,40),cyl(.45,.5,ye,0,0,.7,'z',.1,24));S.add(H);
  // homem para escala
  const m=new THREE.Group(),o=std({color:0xf26a1b}),sk=std({color:0xa8744f});m.add(box(.42,.75,.28,o,0,1.2,0),box(.17,.85,.2,dk,-.12,.42,0),box(.17,.85,.2,dk,.12,.42,0),box(.13,.7,.16,o,-.3,1.2,0),box(.13,.7,.16,o,.3,1.2,0));const hd=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),sk);hd.position.y=1.74;const hm=new THREE.Mesh(new THREE.SphereGeometry(.2,16,10,0,7,0,1.6),std({color:0xffd21f,roughness:.3}));hm.position.y=1.77;m.add(hd,hm);m.position.set(3.1,-4.05,4);m.rotation.y=2.7;m.traverse(x=>x.castShadow=true);S.add(m);
  const fl=box(8,.4,30,std({color:0x4d4740,roughness:1}),0,-4.25,16);S.add(fl);
  return{S,H,m}}
export function map(){const S=new THREE.Scene();S.background=new THREE.Color(0x0f1a26);S.fog=new THREE.Fog(0x0f1a26,60,130);sun(S,{hi:.8,si:2.3,q:60,pos:[-25,50,25],sky:0x9fc4ff,gr:0x203040});
  const g=new THREE.Mesh(new THREE.PlaneGeometry(200,160).rotateX(-Math.PI/2),std({color:0x1b2d3f}));g.receiveShadow=true;S.add(g);
  const pts=[[-27,5,'Butantã'],[-15,4,'Pinheiros'],[-8,3,'Faria Lima'],[0,1.5,''],[7,-1,''],[14,-5,''],[20,-10,''],[26,-16,'Luz']].map(p=>({v:new THREE.Vector3(p[0],0,p[1]),n:p[2]}));
  const riv=x=>-20.6+.0*x,rs=new THREE.Shape(),L=[],Rr=[];for(let z=-70;z<=70;z+=2){const c=-20.8+Math.sin(z*.05)*3.2+Math.sin(z*.05*2+1)*.8-Math.sin(.22)*3.2;L.push([c-1.7,-z]);Rr.push([c+1.7,-z])}rs.setFromPoints([...L,...Rr.reverse()].map(p=>new THREE.Vector2(...p)));const rv=new THREE.Mesh(new THREE.ShapeGeometry(rs).rotateX(-Math.PI/2),std({color:0x3c8fa6,roughness:.25,emissive:0x0e3b4a}));rv.position.y=.05;S.add(rv);
  const r=rng(3),N=1500,im=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),std({color:0xffffff,roughness:.8}),N),M=new THREE.Matrix4(),q=new THREE.Quaternion();const crv=new THREE.CatmullRomCurve3(pts.map(p=>p.v.clone()));const cs=crv.getPoints(120);
  for(let i=0;i<N;i++){let x,z,ok=0;while(!ok){x=(r()-.5)*120;z=(r()-.5)*90;x=Math.round(x/1.5)*1.5;z=Math.round(z/1.5)*1.5;const c=-20.8+Math.sin(z*.05)*3.2+Math.sin(z*.1+1)*.8-Math.sin(.22)*3.2;ok=Math.abs(x-c)>3.2&&cs.every(p=>Math.hypot(p.x-x,p.z-z)>1.9)}const h=.25+Math.pow(r(),3)*2.4;im.setMatrixAt(i,M.compose(new THREE.Vector3(x,h/2,z),q,new THREE.Vector3(.7+r()*.6,h,.7+r()*.6)));im.setColorAt(i,new THREE.Color().setHSL(.58,.22,.24+r()*.16))}im.castShadow=im.receiveShadow=true;S.add(im);
  const base=new THREE.Mesh(new THREE.TubeGeometry(crv,200,.22,8),std({color:0x6b7f93}));base.position.y=.35;S.add(base);
  const sub=(a,b,rad,col)=>{const c=new THREE.CatmullRomCurve3(Array.from({length:60},(_,i)=>crv.getPointAt(mix(a,b,i/59))));const m=new THREE.Mesh(new THREE.TubeGeometry(c,160,rad,12),new THREE.MeshBasicMaterial({color:col}));m.position.y=.5;S.add(m);m.userData.n=m.geometry.index.count;return m};
  const near=n=>{let b=0,d=1e9;for(let i=0;i<=400;i++){const p=crv.getPointAt(i/400).distanceTo(pts[n].v);if(p<d){d=p;b=i/400}}return b};
  const uF=near(2),uP=near(1),uB=near(0);const yel=sub(uF,1,.42,0xffcb2e),red=sub(uP,uB,.42,0xff5a36);
  const st=pts.filter(p=>p.n).map(p=>{const m=cyl(.85,.5,std({color:0xffffff,roughness:.3}),p.v.x,.7,p.v.z);S.add(m);return p});
  const head=new THREE.Group();head.add(cyl(1,2.6,std({color:0xe8ebee,roughness:.35,metalness:.3}),0,0,0,'x'),cyl(1.02,.35,std({color:0x2b6cb0}),1.45,0,0,'x'));S.add(head);
  const cut=(m,k)=>m.geometry.setDrawRange(0,Math.floor(m.userData.n*c01(k)/6)*6);
  return{S,crv,st,head,yel,red,cut,uF,uP,uB}}
export function cross(){const S=new THREE.Scene();S.background=new THREE.Color(0x1a1d24);S.fog=new THREE.Fog(0x1a1d24,40,90);sun(S,{hi:.75,si:2.6,q:30,pos:[-14,20,26]});
  const s=new THREE.Shape([[-40,-24],[40,-24],[40,24],[-40,24]].map(p=>new THREE.Vector2(...p))),h=new THREE.Path();h.absarc(0,0,4.5,0,Math.PI*2);s.holes.push(h);const g=new THREE.ExtrudeGeometry(s,{depth:26,bevelEnabled:false,curveSegments:48});const t=rockTex(3);t.repeat.set(1/22,1/22);const m=new THREE.Mesh(g,std({map:t,roughness:.95}));m.position.z=-26;m.receiveShadow=m.castShadow=true;S.add(m);
  const rs=new THREE.Shape();rs.absarc(0,0,4.48,0,Math.PI*2);const rh=new THREE.Path();rh.absarc(0,0,4.1,0,Math.PI*2);rs.holes.push(rh);const ring=new THREE.Mesh(new THREE.ExtrudeGeometry(rs,{depth:25.6,bevelEnabled:false,curveSegments:48}),std({color:0xdcd9d0}));ring.position.z=-25.4;ring.receiveShadow=ring.castShadow=true;S.add(ring);
  S.add(box(7.4,.4,25,std({color:0x83868c}),0,-3,-12.6));for(const x of[-.75,.75])S.add(box(.12,.2,25,std({color:0xc7ccd2,metalness:.7,roughness:.3}),x,-2.7,-12.6));for(let i=0;i<7;i++){const l=box(.25,.12,1.6,new THREE.MeshBasicMaterial({color:0xfff0c4}),2.6,2.7,-1.5-i*3.6);l.castShadow=false;S.add(l)}const pl=new THREE.PointLight(0xffe2b0,95,30,1.5);pl.position.set(0,1,-5);S.add(pl);
  const arcG=[];for(let i=0;i<3;i++){const R=5.6+i*1.35,mm=new THREE.Mesh(new THREE.TorusGeometry(R,.34-.06*i,10,90,Math.PI),new THREE.MeshBasicMaterial({color:[0xffcb2e,0xffb02e,0xff8f2e][i],transparent:true}));mm.position.z=.25;S.add(mm);arcG.push(mm)}
  const ar=[];for(let i=0;i<7;i++){const a=new THREE.Group(),mt=new THREE.MeshBasicMaterial({color:0xffffff});a.add(new THREE.Mesh(new THREE.BoxGeometry(.26,1.7,.1),mt));const c=new THREE.Mesh(new THREE.ConeGeometry(.5,.9,3),mt);c.rotation.z=Math.PI;c.scale.z=.15;c.position.y=-1.2;a.add(c);a.userData={th:Math.PI*(.14+.12*i)};S.add(a);ar.push(a)}
  // zona fraca
  const z=new THREE.Mesh(new THREE.PlaneGeometry(5,60),new THREE.MeshBasicMaterial({color:0xff4a2e,transparent:true,opacity:0}));z.position.set(11.5,0,.2);z.rotation.z=-.42;S.add(z);
  const scan=new THREE.Mesh(new THREE.RingGeometry(.97,1,96),new THREE.MeshBasicMaterial({color:0x7fe0ff,transparent:true}));scan.position.z=.3;S.add(scan);
  return{S,ring,arcG,ar,z,scan}}
