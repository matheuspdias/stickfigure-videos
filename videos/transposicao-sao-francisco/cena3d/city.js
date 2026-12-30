import * as THREE from 'three';
import {c01,ez,mix,seg,rng,canvas,rockTex,soilTex,std,box,cyl,puffTex,sun} from './lib.js';
const TY=-30,R=4.5,BK=33;                       // eixo do túnel, raio, margem do rio
export function city(){
  const S=new THREE.Scene();S.background=new THREE.Color(0xbfd6ea);S.fog=new THREE.Fog(0xbfd6ea,230,640);const L=sun(S);
  const cut=new THREE.Plane(new THREE.Vector3(0,0,-1),0);      // mostra z < constant
  const kl=new THREE.Plane(new THREE.Vector3(-1,0,0),0), kr=new THREE.Plane(new THREE.Vector3(1,0,0),0), krL=new THREE.Plane(new THREE.Vector3(1,0,0),0), gm=new THREE.Plane(new THREE.Vector3(1,0,0),900), gr=new THREE.Plane(new THREE.Vector3(-1,0,0),-900), gL=new THREE.Plane(new THREE.Vector3(-1,0,0),-900);
  const cp=[cut];
  // superfície
  const grass=canvas(512,512,(x,W,H)=>{const r=rng(5);x.fillStyle='#6f8f4e';x.fillRect(0,0,W,H);for(let i=0;i<3000;i++){x.fillStyle=`rgba(${70+r()*60|0},${110+r()*50|0},${50+r()*40|0},.4)`;x.fillRect(r()*W,r()*H,3+r()*8,3+r()*8)}},true);
  const pave=canvas(512,512,(x,W,H)=>{const r=rng(9);x.fillStyle='#8b8880';x.fillRect(0,0,W,H);for(let i=0;i<2000;i++){const g=115+r()*45|0;x.fillStyle=`rgba(${g},${g-3},${g-10},.35)`;x.fillRect(r()*W,r()*H,4+r()*14,4+r()*14)}},true);
  const plane=(x0,x1,z0,z1,y,mat,clip=true)=>{const g=new THREE.PlaneGeometry(x1-x0,z1-z0);g.rotateX(-Math.PI/2);const u=g.attributes.uv,p=g.attributes.position;for(let i=0;i<u.count;i++)u.setXY(i,(p.getX(i)+(x0+x1)/2)/16,(p.getZ(i)+(z0+z1)/2)/16);const m=new THREE.Mesh(g,mat);m.position.set((x0+x1)/2,y,(z0+z1)/2);m.receiveShadow=true;S.add(m);return m};
  const mg=std({map:grass,clippingPlanes:cp}),mp=std({map:pave,clippingPlanes:cp}),asf=std({color:0x3a3d42,clippingPlanes:cp}),wl=std({color:0xe8e8e0,clippingPlanes:cp}),yl=std({color:0xf2c230,clippingPlanes:cp});
  const Z0=-420,Z1=150,SX=74,SZ=-34,SR=17;
  for(const s of[-1,1]){const a=(p,q,...r)=>s>0?plane(p,q,...r):plane(-q,-p,...r);
    a(BK,40,Z0,Z1,0,mg);a(40,54,Z0,Z1,.03,asf);a(54,57,Z0,Z1,.02,mg);
    if(s<0)a(57,420,Z0,Z1,0,mp);
    for(let z=-300;z<Z1;z+=9)for(const x of[44.6,49.2])a(x,x+.22,z,z+4,.07,wl);a(40.4,40.7,Z0,Z1,.07,yl);a(53.3,53.6,Z0,Z1,.07,yl);
    // talude até a água
    const tg=new THREE.PlaneGeometry(6.4,Z1-Z0);tg.rotateX(-Math.PI/2);const t=new THREE.Mesh(tg,std({color:0x8f8a7c,clippingPlanes:cp}));t.rotation.z=s*.62;t.position.set(s*(BK-2.6),-1.86,(Z0+Z1)/2);t.receiveShadow=true;S.add(t)}
  {const sh=new THREE.Shape();sh.moveTo(57,-Z1);sh.lineTo(420,-Z1);sh.lineTo(420,-Z0);sh.lineTo(57,-Z0);const h=new THREE.Path();h.absarc(SX,-SZ,SR,0,Math.PI*2);sh.holes.push(h);const g=new THREE.ShapeGeometry(sh,48);g.rotateX(-Math.PI/2);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)/16,u.getY(i)/16);const m=new THREE.Mesh(g,mp);m.receiveShadow=true;S.add(m)}
  const lid=new THREE.Mesh(new THREE.CircleGeometry(SR,48).rotateX(-Math.PI/2),std({color:0x8b8880}));lid.position.set(SX,.005,SZ);lid.receiveShadow=true;S.add(lid);
  // água
  const wg=new THREE.PlaneGeometry(62,Z1-Z0,40,190);wg.rotateX(-Math.PI/2);const wm=new THREE.MeshStandardMaterial({color:0x3f6f74,roughness:.16,metalness:.25,clippingPlanes:cp});const water=new THREE.Mesh(wg,wm);water.position.set(0,-2.4,(Z0+Z1)/2);water.receiveShadow=true;S.add(water);const wp0=wg.attributes.position.array.slice();
  const ripple=t=>{const p=wg.attributes.position;for(let i=0;i<p.count;i++){const x=wp0[i*3],z=wp0[i*3+2];p.setY(i,.16*Math.sin(x*.55+t*1.3+z*.21)+.13*Math.sin(z*.47-t*1.7+x*.2)+.07*Math.sin(x*1.3-z*.9+t*2.2))}p.needsUpdate=true;wg.computeVertexNormals()};
  // prédios
  const facade=(seed,wall,win)=>canvas(256,256,(x,W,H)=>{const r=rng(seed);x.fillStyle=wall;x.fillRect(0,0,W,H);for(let i=0;i<8;i++)for(let j=0;j<8;j++){x.fillStyle=r()<.22?'#e9dcae':win;x.fillRect(i*32+6,j*32+7,20,18);x.fillStyle='rgba(255,255,255,.18)';x.fillRect(i*32+6,j*32+7,20,5)}},true);
  const fm=[['#d8d2c6','#4b6274'],['#b9c3cc','#37506a'],['#c9a98a','#4a4f5c'],['#e6e3dc','#5a7488'],['#93a4b0','#2f4558']].map((a,i)=>new THREE.MeshStandardMaterial({map:facade(31+i,...a),roughness:.6,clippingPlanes:cp}));
  const r=rng(77),roof=std({color:0x8d8a86});
  for(let i=0;i<1150;i++){const s=i%2?-1:1,ix=(i>>1)%23,iz=Math.floor((i>>1)/23);const x=s*(68+ix*12.5+Math.floor(ix/3)*7),z=-12-iz*13-Math.floor(iz/2)*7,w=8+r()*3.6,d=8+r()*4,near=Math.abs(x)<95;if(r()<.13)continue;let h=8+Math.pow(r(),2.6)*(near?34:62);if(s>0&&Math.hypot(x-SX,z-SZ)<38)continue;
    const g=new THREE.BoxGeometry(w,h,d),u=g.attributes.uv,n=g.attributes.normal;for(let k=0;k<u.count;k++){const nx=Math.abs(n.getX(k))>.5;u.setXY(k,u.getX(k)*(nx?d:w)/14,u.getY(k)*h/26)}const m=fm[i%5];const b=new THREE.Mesh(g,[m,m,roof,roof,m,m]);b.position.set(x,h/2,z);b.castShadow=b.receiveShadow=true;S.add(b)}
  // árvores
  const tg=new THREE.IcosahedronGeometry(1,1),tm=std({color:0x4f7a3a,flatShading:true,clippingPlanes:cp}),tk=std({color:0x5b4636,clippingPlanes:cp});const NT=240,ti=new THREE.InstancedMesh(tg,tm,NT),tt=new THREE.InstancedMesh(new THREE.CylinderGeometry(.18,.25,2,6),tk,NT),M=new THREE.Matrix4(),q=new THREE.Quaternion();
  for(let i=0;i<NT;i++){const s=i%2?1:-1,x=s*(i%3==0?55.5:35.5+r()*3),z0=-330+(i/NT)*460+r()*4,z=Math.abs(z0)<3.2?-4:z0,k=1.3+r()*1.2;ti.setMatrixAt(i,M.compose(new THREE.Vector3(x,1.6+k,z),q,new THREE.Vector3(k,k*1.15,k)));tt.setMatrixAt(i,M.compose(new THREE.Vector3(x,1,z),q,new THREE.Vector3(1,1,1)));ti.setColorAt(i,new THREE.Color().setHSL(.27+r()*.05,.38,.28+r()*.12))}ti.castShadow=tt.castShadow=true;S.add(ti,tt);
  // carros
  const NC=90,cb=new THREE.InstancedMesh(new THREE.BoxGeometry(1.9,1,4.3),std({roughness:.35,metalness:.2,clippingPlanes:cp}),NC),ct=new THREE.InstancedMesh(new THREE.BoxGeometry(1.6,.75,2.3),std({color:0x20262e,roughness:.2,clippingPlanes:cp}),NC),cd=[];
  for(let i=0;i<NC;i++){const s=i%2?1:-1,ln=i%3;cd.push({x:s*(42.6+ln*4.4),z:r()*430,v:(17+r()*7)*(s>0?1:-1)});cb.setColorAt(i,new THREE.Color([0xf4f4f2,0xb9bec4,0x23262b,0xc23a2c,0x3b5c8c,0xe9e6de][r()*6|0]))}cb.castShadow=true;S.add(cb,ct);
  const cars=t=>{cd.forEach((c,i)=>{const z=((c.z+c.v*t)%430+430)%430-290;cb.setMatrixAt(i,M.makeTranslation(c.x,.75,z));ct.setMatrixAt(i,M.makeTranslation(c.x,1.5,z-.1))});cb.instanceMatrix.needsUpdate=ct.instanceMatrix.needsUpdate=true};

  // ── face do corte (z=0) ──
  const face=new THREE.Group();S.add(face);
  const shape=(pts,mat,sc,z=0,holes)=>{const g=new THREE.ShapeGeometry(new THREE.Shape(pts.map(p=>new THREE.Vector2(...p))),12),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)/sc,u.getY(i)/sc);const m=new THREE.Mesh(g,mat);m.position.z=z;face.add(m);return m};
  const soilB=x=>-17.5+1.4*Math.sin(x*.05)+.8*Math.sin(x*.13+1);      // contato solo/rocha
  const X=220,line=[];for(let x=-X;x<=X;x+=4)line.push([x,soilB(x)]);
  const rockM=std({map:rockTex(3),roughness:.95}),soilM=std({map:soilTex(4,[134,98,66]),roughness:1}),wetM=std({map:soilTex(8,[98,82,66]),roughness:.55});
  const bed=[[-BK,0],[-BK+5.5,-3.9],[-22,-6.6],[-8,-7.6],[10,-7.4],[23,-6.4],[BK-5.5,-3.9],[BK,0]];
  shape([[-X,0],...bed,[X,0],...[...line].reverse()],soilM,22);
  const wet=line.filter(p=>Math.abs(p[0])<=60);shape([...bed.slice(1,-1),[52,-9],[60,soilB(60)],...[...wet].reverse(),[-52,-9]].map(p=>p),wetM,20,.03);
  shape([...line,[X,TY+R],[-X,TY+R]],rockM,26);shape([[-X,TY-R],[X,TY-R],[X,-75],[-X,-75]],rockM,26);
  const altM=std({map:soilTex(15,[122,108,92]),roughness:1});const l2=line.map(([x,y])=>[x,y-3.6-1.3*Math.sin(x*.09+2)-.6*Math.sin(x*.21)]);shape([...line,...[...l2].reverse()],altM,18,.02);
  const midM=std({map:rockM.map,roughness:.95,clippingPlanes:[kl,gm]});shape([[-X,TY-R],[X,TY-R],[X,TY+R],[-X,TY+R]],midM,26,.004);
  const wf=shape([...bed.slice(1,-1),[31,-2.4],[-31,-2.4]].slice(0),new THREE.MeshStandardMaterial({color:0x4c8f96,roughness:.2,transparent:true,opacity:.86,emissive:0x14444c,emissiveIntensity:.35}),20,.06);
  // túnel (meia-cana)
  const half=(rad,mat,side)=>{const g=new THREE.CylinderGeometry(rad,rad,2*X,40,1,true,Math.PI/2,Math.PI);g.rotateZ(Math.PI/2);const m=new THREE.Mesh(g,mat);m.position.set(0,TY,-.06);m.receiveShadow=true;S.add(m);return m};
  // orienta a meia-cana para z<0
  const rawT=rockTex(12,[84,84,92]);rawT.repeat.set(3,70);const raw=half(R,std({map:rawT,side:THREE.DoubleSide,clippingPlanes:[kr,gr],clipIntersection:true,flatShading:false}));
  const ct2=canvas(256,256,(x,W,H)=>{const q=rng(6);x.fillStyle='#c9c7c0';x.fillRect(0,0,W,H);for(let i=0;i<1500;i++){const g=175+q()*50|0;x.fillStyle=`rgba(${g},${g},${g-6},.35)`;x.fillRect(q()*W,q()*H,2+q()*9,2+q()*9)}},true);ct2.repeat.set(2,60);
  const con=half(R-.28,std({map:ct2,side:THREE.DoubleSide,clippingPlanes:[krL,gL],clipIntersection:true,roughness:.9}));
  const lipM=std({color:0xdedbd2,clippingPlanes:[krL,gL],clipIntersection:true});shape([[-X,TY+R-.32],[X,TY+R-.32],[X,TY+R+.02],[-X,TY+R+.02]],lipM,20,.05);
  const flM=std({color:0x8b8d92,clippingPlanes:[krL,gL],clipIntersection:true});const fl=box(2*X,1,R*1.9,flM,0,TY-R+.55,-R*.93);S.add(fl);const fr=box(2*X,.5,R*1.9,std({color:0x5d5c60,clippingPlanes:[kr,gr],clipIntersection:true}),0,TY-R+.3,-R*.93);S.add(fr);
  const end=new THREE.Mesh(new THREE.CircleGeometry(R,40,Math.PI/2,Math.PI),std({map:rockTex(21,[118,118,126]),side:THREE.DoubleSide}));end.rotation.y=-Math.PI/2;S.add(end);   // frente de escavação
  {const p=end.geometry;p.computeBoundingBox()}
  const lamps=[];for(let i=0;i<90;i++){const l=box(1.3,.16,.3,new THREE.MeshBasicMaterial({color:0xfff1c9}),-180+i*4*1,TY+R-.9,-1.6);l.castShadow=false;S.add(l);lamps.push(l)}
  const pl=[0,1].map(()=>{const p=new THREE.PointLight(0xffe2b0,120,40,1.7);S.add(p);return p});
  const end2=new THREE.Mesh(end.geometry,end.material);end2.rotation.y=-Math.PI/2;S.add(end2);
  const setF=(f,lag=4,fL=-900)=>{kl.constant=f;kr.constant=-f;krL.constant=-(f+lag);end.position.set(f+.02,TY,0);end.visible=f<X&&f>-X;lamps.forEach(l=>l.visible=l.position.x>f+lag+1||l.position.x<fL-lag-1);gm.constant=-fL;gr.constant=fL;gL.constant=fL-lag;end2.position.set(fL-.02,TY,0);end2.visible=fL>-X};
  // guia brilhante vista de cima
  const guide=new THREE.Mesh(new THREE.CylinderGeometry(3,3,1,24,1,true).rotateZ(Math.PI/2),new THREE.MeshBasicMaterial({color:0xffcb2e,transparent:true,opacity:.5,depthTest:false,depthWrite:false,fog:false}));guide.renderOrder=9;S.add(guide);
  const gt=[0,1,2,3].map(()=>{const m=box(17,3.4,3.4,new THREE.MeshBasicMaterial({color:0xfffbe8,transparent:true,opacity:.95,depthTest:false,fog:false}));m.castShadow=false;m.renderOrder=10;S.add(m);return m});
  // trem
  const train=new THREE.Group();{const wh=std({color:0xf1f2f3,roughness:.3,metalness:.2}),ye=std({color:0xffc91f,roughness:.4}),gl=new THREE.MeshBasicMaterial({color:0xffeec0}),dk=std({color:0x26292e});for(let i=0;i<5;i++){const g=new THREE.Group();g.add(box(18.6,3,2.8,wh,0,1.9,0),box(18.7,.45,2.86,ye,0,.75,0),box(18,.5,2.3,dk,0,.2,0));for(let k=0;k<6;k++)g.add(box(1.9,1.05,2.84,gl,-7.4+k*2.95,2.3,0));g.position.x=i*19.4;train.add(g)}}train.position.set(0,TY-R+1.1,-2);S.add(train);
  // perfuratriz (virada para -x)
  const drill=new THREE.Group();const or=std({color:0xf0a21a,roughness:.45}),dk=std({color:0x2a2d33}),st=std({color:0xb9bec6,roughness:.35,metalness:.6});
  {drill.add(box(7,1.5,2.4,or,4,1.7,0),box(2,1.6,2.2,dk,5.2,3.1,0),box(1.8,1.1,2.24,new THREE.MeshStandardMaterial({color:0x9fd0e6,roughness:.1}),5.1,3.25,0));for(const x of[1.8,6.2])for(const z of[-1.2,1.2])drill.add(cyl(.85,.7,dk,x,.85,z,'z'))}
  const booms=[0,1].map(i=>{const g=new THREE.Group();const a=box(1,.42,.42,or),b=box(4.6,.34,.4,dk),c=cyl(.09,5,st,0,0,0,'x');g.add(a,b,c);drill.add(g);g.userData={a,b,c};return g});S.add(drill);
  const setBoom=(i,ty,ext)=>{const g=booms[i],{a,b,c}=g.userData,z=i?.75:-.6,sx=.6,sy=2.2,ex=-2,L=Math.hypot(ex-sx,ty-sy);a.scale.x=L;a.position.set((sx+ex)/2,(sy+ty)/2,z);a.rotation.z=Math.atan2(sy-ty,sx-ex);b.position.set(-3.4,ty,z);c.position.set(-3.6-ext,ty+.25,z)};
  // carregadeira
  const load=new THREE.Group();{load.add(box(5,1.5,2.4,or,3.2,1.9,0),box(1.9,1.7,2.1,dk,3.6,3.4,0));for(const x of[1.4,5])for(const z of[-1.2,1.2])load.add(cyl(1.05,.8,dk,x,1.05,z,'z'));load.add(box(2.6,.35,.35,dk,.1,1.6,-.8),box(2.6,.35,.35,dk,.1,1.6,.8));const bk=new THREE.Group();bk.add(box(.25,1.7,3,st,.6,.6,0),box(1.6,.25,3,st,-.2,-.2,0));bk.position.set(-1.6,.9,0);load.add(bk)}S.add(load);
  // robô de concreto
  const shot=new THREE.Group();{shot.add(box(5.4,1.5,2.2,std({color:0xe9ecef}),3.4,1.7,0),box(1.7,1.5,2,dk,5,3,0));for(const x of[1.7,5.2])for(const z of[-1.1,1.1])shot.add(cyl(.85,.7,dk,x,.85,z,'z'))}const arm=box(1,.35,.35,or);shot.add(arm);S.add(shot);
  // furos + cargas
  const HY=[3.4,2.3,1.15,0,-1.15,-2.3,-3.3],holes=HY.map(()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1,.24),new THREE.MeshBasicMaterial({color:0x14161b}));S.add(m);return m}),chg=HY.map(()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1,.19),new THREE.MeshBasicMaterial({color:0xff3b1f}));S.add(m);return m});
  // arcos de aço
  const arcs=[0,1,2].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(R-.2,.19,8,40,Math.PI),std({color:0xc4552d,roughness:.5,metalness:.4}));m.rotation.set(0,-Math.PI/2,0);const g=new THREE.Group();const m2=new THREE.Mesh(new THREE.TorusGeometry(R-.2,.19,8,40,Math.PI),m.material);m2.rotation.x=0;m.geometry.rotateZ(Math.PI/2);g.add(m);m.castShadow=true;S.add(g);return g});
  // entulho e poeira
  const ND=150,deb=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1,0),std({color:0x8b8e98,flatShading:true}),ND),dd=[];{const q2=rng(19);for(let i=0;i<ND;i++)dd.push({a:q2(),b:q2(),c:q2(),s:.18+q2()*q2()*.75,d:q2(),r:q2()*6})}deb.castShadow=true;deb.frustumCulled=false;S.add(deb);
  const pt=puffTex(),dust=Array.from({length:26},(_,i)=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:pt,color:0xcfc6b8,transparent:true,depthWrite:false,fog:false}));S.add(s);return s});
  const fire=new THREE.Sprite(new THREE.SpriteMaterial({map:pt,color:0xffb347,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));S.add(fire);const fl2=new THREE.PointLight(0xff9a3c,0,70,1.3);S.add(fl2);
  const drops=new THREE.InstancedMesh(new THREE.SphereGeometry(.28,8,6),new THREE.MeshStandardMaterial({color:0x6fc3d0,roughness:.1,emissive:0x1b5963,emissiveIntensity:.6}),160);drops.frustumCulled=false;S.add(drops);
  const spray=new THREE.InstancedMesh(new THREE.SphereGeometry(.11,6,5),std({color:0xe4e2db}),120);spray.frustumCulled=false;S.add(spray);
  // túnel "fantasma"
  const ghost=new THREE.Mesh(new THREE.PlaneGeometry(74,9),new THREE.MeshBasicMaterial({color:0xff4433,transparent:true,opacity:.35}));ghost.position.set(0,-12,.12);S.add(ghost);const ge=new THREE.LineSegments(new THREE.EdgesGeometry(ghost.geometry),new THREE.LineBasicMaterial({color:0xffffff}));ghost.add(ge);
  // poço da estação
  const shaft=new THREE.Group();{const m=new THREE.Mesh(new THREE.CylinderGeometry(SR,SR,34,64,1,true),new THREE.MeshStandardMaterial({map:ct2.clone(),side:THREE.BackSide,roughness:.9}));m.material.map.repeat.set(14,5);m.position.y=-17;m.receiveShadow=true;shaft.add(m);for(let k=0;k<7;k++){const t=new THREE.Mesh(new THREE.TorusGeometry(SR-.15,.35,8,64).rotateX(Math.PI/2),std({color:0x9b978d}));t.position.y=-2-k*4.7;shaft.add(t)}const f=new THREE.Mesh(new THREE.CircleGeometry(SR,48).rotateX(-Math.PI/2),std({color:0x6d5a48}));f.position.y=-33.5;f.receiveShadow=true;shaft.add(f);const rim=new THREE.Mesh(new THREE.TorusGeometry(SR+.3,.6,8,64).rotateX(Math.PI/2),std({color:0xd6d2c8}));shaft.add(rim);
    for(let k=0;k<40;k++){const a=k/40*Math.PI*2;shaft.add(box(.18,1.8,.18,std({color:0xf0a21a}),Math.cos(a)*(SR+2),.9,Math.sin(a)*(SR+2)))}const rl=new THREE.Mesh(new THREE.TorusGeometry(SR+2,.09,6,80).rotateX(Math.PI/2),std({color:0xf0a21a}));rl.position.y=1.7;shaft.add(rl);
    const cr=new THREE.Group();cr.add(cyl(.5,34,or,0,17,0),box(4,3,5,or,0,2,0));const j=box(34,.8,.8,or,-12,34,0);cr.add(j,box(.08,24,.08,dk,-24,22,0));cr.position.set(SR+8,0,-6);shaft.add(cr);shaft.position.set(SX,0,SZ)}S.add(shaft);const shl=new THREE.PointLight(0xffd9a0,700,60,1.5);shl.position.set(SX,-24,SZ);S.add(shl);

  const Z=new THREE.Vector3(),hid=new THREE.Matrix4().makeScale(0,0,0),eu=new THREE.Euler();
  const blast=(t,t0,f)=>{const a=t-t0,on=a>=0&&a<3.4;const k=on?Math.exp(-a*7):0;fire.visible=on&&a<.9;fire.position.set(f+1,TY,1);fire.scale.setScalar(5+15*(1-Math.exp(-a*9)));fire.material.opacity=c01(k*1.6)*.7;fl2.position.set(f+3,TY,5);fl2.intensity=k*1100;
    dust.forEach((s,i)=>{const q=dd[i];s.visible=on&&a>.02;if(!s.visible)return;const g=1-Math.exp(-a*2.4);s.position.set(f+1+q.a*15*g,TY-2.5+q.b*6*(.4+g),.6-q.c*4);s.scale.setScalar(2+7*g);s.material.opacity=.62*Math.pow(c01(1-a/3.2),1.4)});return k};
  const debris=(mode,f,k,tk)=>{for(let i=0;i<ND;i++){const q=dd[i];if(!mode){deb.setMatrixAt(i,hid);continue}
      const X1=f-4+.4+q.a*(4+7*Math.min(1,k*1.5)*q.b),h=(1-Math.abs(q.a-.35))*2.6*(1-q.c*q.c)*c01(1.25-Math.max(0,(X1-f)/8)),y1=TY-R+1+q.s*.6+h*q.d*.9;const fx=mix(f-2,X1,ez(k)),y=mix(TY+(q.b-.5)*7,y1,ez(k))+Math.sin(Math.PI*c01(k))*2*q.d;const gone=tk>q.a*.86+.1;
      eu.set(q.r+k*5,q.r*2+k*3,0);deb.setMatrixAt(i,gone?hid:M.compose(Z.set(fx,Math.min(y,TY+R-1),-.6-q.c*3.4),q3.setFromEuler(eu),new THREE.Vector3(q.s,q.s,q.s)))}deb.instanceMatrix.needsUpdate=true};const q3=new THREE.Quaternion();
  S.traverse(o=>{for(const m of[].concat(o.material||[]))if(m.clippingPlanes)m.clipShadows=true});
  return{lamps,X,rockM,soilM,altM,S,L,cut,setF,ripple,cars,guide,gt,train,drill,setBoom,load,shot,arm,holes,chg,HY,arcs,blast,debris,drops,spray,ghost,lid,shaft,shl,pl,dd,TY,R,M,hid,SX,SZ,soilB}}
