// La cuisine de Mamie, en plein jour : comédie, histoire complète sans choix
export default k=>{const{dt,fn,P,pr,cl,mix,back,has,bruit,vue,place,pose,A,repos,crispe,main,mains,cabine,cab,sc,boite,sph,cap,M,THREE,plat,toon,tex,persos,lina,GARCON,DUREE,cam}=k;
cab.visible=false;k.sc.fog.near=30;k.sc.fog.far=90;cam.far=90;cam.updateProjectionMatrix();k.po.color.set(0xfff0d0);k.p2.color.set(0xffe0b0);
const so=new THREE.DirectionalLight(0xffffff,.9);so.position.set(3,6,5);sc.add(so);
const m=lina(GARCON);persos.push(m);
const cu=new THREE.Group();sc.add(cu);const B=(w,h,d,c,x,y,z,o={})=>M(boite(w,h,d,o.e??.03),c,o.p||cu,{pos:[x,y,z],c:o.c,rot:o.rot});
// ---- dehors : jardin, piscine, maisons
const pel=new THREE.Mesh(new THREE.PlaneGeometry(90,80),toon(0x7ccf5a));pel.rotation.x=-Math.PI/2;pel.position.set(0,-.3,-43);cu.add(pel);
B(7.4,.2,5.4,0xf3ead6,.5,-.22,-13);const eau=B(6.6,.2,4.6,plat(0x35c8f0),.5,-.17,-13,{c:0});
for(const[x,z,s]of[[-5,-12,1],[7,-16,1.2],[-9,-24,1.6],[12,-26,1.5],[3.4,-27,1.3],[-3,-29,1.4]]){M(new THREE.CylinderGeometry(.18*s,.24*s,1.6*s,12),0x8a5a3c,cu,{pos:[x,.5*s,z]});M(sph(20,14),0x3fa65a,cu,{pos:[x,2.1*s,z],sc:[1.1*s,1.2*s,1.1*s]})}
for(const[x,c]of[[-1.5,0xff9d7a],[6.5,0x9ad0ff]]){B(4,3,3,0xfff3de,x,1.2,-36);M(new THREE.ConeGeometry(3.2,2,4),c,cu,{pos:[x,3.7,-36],rot:[0,Math.PI/4,0]})}
for(const[x,y,s]of[[-3,11,1.4],[5,13,1.8],[1,9.5,1]])for(let i=-1;i<2;i++)M(sph(16,12),plat(0xffffff,{fog:false}),cu,{pos:[x+i*s,y+(i?0:.35*s),-48],sc:[s,.75*s,.5],c:0});
// ---- la pièce : mur du fond percé d'une fenêtre
const car=tex(256,256,x=>{x.fillStyle='#fff3d2';x.fillRect(0,0,256,256);x.fillStyle='#ffdf9a';for(const[a,b]of[[0,0],[128,128]])x.fillRect(a,b,128,128)});car.wrapS=car.wrapT=THREE.RepeatWrapping;car.repeat.set(7,7);
const pl=(w,h,mt,p,r)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mt);q.position.set(...p);q.rotation.set(...r);cu.add(q)};
pl(5.2,5.6,toon(0xffffff,{map:car}),[0,0,0],[-Math.PI/2,0,0]);pl(5.2,5.6,toon(0xfffaf0),[0,2.9,0],[Math.PI/2,0,0]);
const MU=0x8fd8c8;for(const s of[-1,1])pl(5.6,2.9,toon(MU),[s*2.6,1.45,0],[0,-s*Math.PI/2,0]);pl(5.2,2.9,toon(0xffc9a8),[0,1.45,2.8],[0,Math.PI,0]);
const F=[-.55,1.25,1.2,2.4];[[5.2,F[2],0,F[2]/2],[5.2,2.9-F[3],0,(2.9+F[3])/2],[F[0]+2.6,F[3]-F[2],(F[0]-2.6)/2,(F[2]+F[3])/2],[2.6-F[1],F[3]-F[2],(F[1]+2.6)/2,(F[2]+F[3])/2]].forEach(([w,h,x,y])=>pl(w,h,toon(MU),[x,y,-2.75],[0,0,0]));
const fx=(F[0]+F[1])/2,fy=(F[2]+F[3])/2;for(const s of[-1,1]){B(.1,1.3,.1,0xffffff,fx+s*.9,fy,-2.72);B(1.9,.1,.12,0xffffff,fx,fy+s*.6,-2.72)}B(.05,1.2,.05,0xffffff,fx,fy,-2.74,{c:2});
for(const s of[-1,1])M(new THREE.ConeGeometry(.34,1.25,10,1,true),toon(0xff7f8f,{side:2}),cu,{pos:[fx+s*1.0,fy+.1,-2.62],sc:[1,1,.3]});
// meubles : placards, frigo, cuisinière, cadre
for(const x of[-2.1,-1.35]){B(.7,.75,.4,0xff8a5c,x,2.15,-2.5);M(sph(10,8),0xffffff,cu,{pos:[x+.22,1.9,-2.28],sc:[.03,.03,.03],c:2})}
B(1.6,.9,.55,0xff8a5c,-1.75,.45,-2.42);B(1.66,.06,.6,0xfff6e6,-1.75,.93,-2.42);B(.85,1.95,.6,0xf4f7ff,2.1,.98,-2.35,{e:.08});B(.05,.45,.05,0x9aa8c0,1.78,1.35,-2.03,{c:2});B(.05,.3,.05,0x9aa8c0,1.78,.7,-2.03,{c:2});
M(new THREE.CylinderGeometry(.16,.13,.22,20),0xe0485a,cu,{pos:[-2.1,1.07,-2.35]});M(new THREE.CylinderGeometry(.1,.1,.26,20),0x58b8e8,cu,{pos:[-1.5,1.09,-2.4]});
B(1.2,2.1,.06,0xffffff,1.3,1.05,2.76);B(.9,.65,.05,0xc98a4b,-1,1.75,2.76);B(.74,.5,.05,0xfff0c0,-1,1.75,2.74,{c:0});for(const[x,y,r,c]of[[-1,1.78,.13,0xf0b48a],[-1,1.87,.15,0xe8e8f2]])M(sph(18,12),c,cu,{pos:[x,y,c===0xf0b48a?2.69:2.72],sc:[r,r,.03],c:2});
const lp=M(new THREE.ConeGeometry(.28,.24,22,1,true),toon(0xff7f8f,{side:2}),cu,{pos:[.9,2.6,.3]});M(sph(14,10),plat(0xfff3c4),cu,{pos:[.9,2.5,.3],sc:[.09,.09,.09],c:0});
// la table
const TY=.9;B(2.3,.08,.95,0xd9995a,0,TY-.04,-1.6);for(const x of[-1,1])for(const z of[-1.98,-1.22])B(.09,.84,.09,0xb9783f,x,.42,z);
const gp=new THREE.Group();gp.position.set(.72,TY,-1.45);cu.add(gp);B(.36,.24,.2,0x58b8e8,0,.14,0,{p:gp,e:.06});for(const s of[-1,1])B(.24,.14,.05,0xc98a4b,0,.29,s*.04,{p:gp,c:2});B(.03,.09,.05,0x2a2440,.2,.17,0,{p:gp,c:2});
const fa=new THREE.Group();fa.position.set(-.82,TY,-1.7);cu.add(fa);const eti=(s,f,c,w,h,T)=>plat(0xffffff,{map:tex(w,h,x=>{x.fillStyle=f;x.fillRect(0,0,w,h);x.fillStyle=c;x.textAlign='center';x.textBaseline='middle';s.forEach((a,i)=>{x.font=`${a[1]||T}px Anton`;x.fillText(a[0],w/2,a[2]??h*(i+.55)/s.length)})})});
B(.3,.42,.2,0xfff6e6,0,.21,0,{p:fa});const qf=new THREE.Mesh(new THREE.PlaneGeometry(.24,.14),eti([['FARINE']],'#ff8a5c','#fff',256,150,80));qf.position.set(0,.22,.105);fa.add(qf);
B(.13,.3,.13,0xffffff,.99,TY+.15,-1.75);B(.135,.12,.135,0x4aa8ff,.99,TY+.12,-1.75,{c:0});for(let i=0;i<3;i++)M(sph(14,10),0xffe3c8,cu,{pos:[-.5+i*.11,TY+.05,-1.28+.03*(i%2)],sc:[.05,.055,.05],c:2});
const sal=new THREE.Group();sal.position.set(0,TY,-1.5);cu.add(sal);M(new THREE.SphereGeometry(.3,30,14,0,Math.PI*2,Math.PI/2,Math.PI/2),toon(0x5f8dff,{side:2}),sal,{pos:[0,.28,0],sc:[1,.93,1]});M(new THREE.TorusGeometry(.3,.02,8,34),0xffffff,sal,{pos:[0,.28,0],rot:[Math.PI/2,0,0],c:2});
const cui=new THREE.Group();cu.add(cui);M(cap(.016,.34),0xc98a4b,cui,{pos:[0,.17,0],c:2});M(sph(14,10),0xc98a4b,cui,{pos:[0,-.04,0],sc:[.05,.075,.02],c:2});
// ---- la pâte : une boule avec des yeux et une bouche
function pate(){const g=new THREE.Group();sc.add(g);const c=new THREE.Group();g.add(c);const PA=0xffe2a6;M(sph(48,36),PA,c,{});for(let i=0;i<7;i++){const a=i*.9+.3;M(sph(20,14),PA,c,{pos:[Math.cos(a)*.72,-.62-.06*has(i),Math.sin(a)*.72],sc:[.38,.3,.36],c:0})}
  for(let i=0;i<9;i++)M(sph(12,8),0xf3c67a,c,{pos:[...(v=>[v.x,v.y,v.z])(new THREE.Vector3((has(i)-.5)*1.7,.15+has(i+9)*.85,.35+has(i+4)*.5).normalize().multiplyScalar(.985))],sc:[.06,.06,.03],c:0});
  const ye=[-1,1].map(s=>{const o=new THREE.Group();o.position.set(s*.33,.27,.86);o.rotation.set(-.25,s*.33,0);c.add(o);M(sph(24,18),plat(0xffffff),o,{sc:[.23,.27,.12],c:2});const i=new THREE.Group();o.add(i);M(new THREE.CircleGeometry(.125,26),plat(0x2a1420),i,{pos:[0,0,.125],c:0});M(new THREE.CircleGeometry(.045,16),plat(0xffffff),i,{pos:[.045,.05,.13],c:0});const p=M(new THREE.SphereGeometry(1,24,12,0,Math.PI*2,0,Math.PI/2),0xf7cf86,o,{sc:[.245,.285,.15],c:0});const f=p.clone();f.rotation.x=-1.05;o.add(f);return{o,i,p}});
  for(const s of[-1,1])M(new THREE.CircleGeometry(.11,20),plat(0xff8f7a,{transparent:true,opacity:.55}),c,{pos:[s*.6,-.03,.815],rot:[0,s*.65,0],c:0});
  const bo=new THREE.Group();bo.position.set(0,-.16,.985);bo.rotation.x=.14;c.add(bo);const t=M(sph(28,18),plat(0x5a1226),bo,{c:0}),lg=M(sph(20,12),plat(0xff7f90),bo,{c:0});const so=M(new THREE.TorusGeometry(.15,.022,8,22,Math.PI),plat(0x5a1226),bo,{rot:[0,0,Math.PI],pos:[0,.06,.03],c:0});return{g,c,ye,t,lg,so}}
function vit(p,t,x,y,z,r,o={}){const{ouv=0,re=[0,0],rire=0,ferme=0,ecrase=0}=o;p.g.visible=true;p.g.position.set(x,y,z);p.g.rotation.y=o.ry||0;const w=1+.035*Math.sin(t*3.1)+.07*rire*Math.sin(t*26)+ecrase;p.c.scale.set(r*(2-w),r*w,r*(2-w));p.c.position.y=r*.86*w;p.c.rotation.z=.05*Math.sin(t*1.7)+.05*rire*Math.sin(t*13);
  const cg=Math.exp(-((((t+.4)%2.9-1.4)/.07)**2)),f=Math.max(cg,ferme,rire*.72);p.ye.forEach(q=>{q.i.position.set(re[0]*.085,re[1]*.1,0);q.p.rotation.x=mix(-1.05,.95,f)});const a=Math.max(ouv,rire*(.55+.45*Math.abs(Math.sin(t*13))));p.t.visible=p.lg.visible=a>.06;p.so.visible=!p.t.visible;p.t.scale.set(.2+.1*a,.06+.27*a,.07);p.lg.scale.set(.14,.1*a,.05);p.lg.position.set(0,-.14*a,.04)}
const p1=pate(),p2=pate();
// ---- le sachet, tenu devant la caméra
const sac=new THREE.Group();cam.add(sac);M(boite(.27,.36,.03,.012),0x39b54a,sac,{c:2});
const dess=(t2,c)=>plat(0xffffff,{map:tex(512,700,x=>{x.fillStyle=c;x.fillRect(0,0,512,700);x.fillStyle='#fff8d8';x.fillRect(30,60,452,580);x.textAlign='center';x.textBaseline='middle';t2.forEach(([s,T,y,q])=>{x.fillStyle=q||'#1d6b2c';x.font=`${T}px Anton`;x.fillText(s,256,y)})})});
const fac=(mt,s)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(.25,.34),mt);q.position.z=s*.018;q.rotation.y=s<0?Math.PI:0;sac.add(q)};fac(dess([['LEVURE',120,170],['DE GÉANT',108,305],['1 SEULE',92,460,'#e0303a'],['PINCÉE !',92,560,'#e0303a']],'#39b54a'),1);fac(dess([['POUR',88,150],["L'ARRÊTER :",88,255],['LA FAIRE',112,420,'#e0303a'],['RIRE !',150,560,'#e0303a']],'#2c8f3b'),-1);
const sachet=(t,u,dos)=>{const e=P(u,0,.3);sac.visible=true;sac.position.set(0,mix(-.6,.02,e)+.004*Math.sin(t*5),-.62);sac.rotation.set(-.05,dos?mix(0,Math.PI,P(u,.15,.6)):.05*Math.sin(t*2),.03*Math.sin(t*1.6));main(0,[-.34,-.5,-.1],[-.15,mix(-.62,-.13,e),-.6],0,.5);main(1,[.34,-.5,-.1],[.15,mix(-.62,-.13,e),-.6],0,-.5)};
// ---- œufs et farine
const oe=[0,1].map(i=>M(sph(18,14),0xffe3c8,sc,{sc:[.055,.07,.055]}));
const BL=0xfffdf4,coif=new THREE.Group();m.tete.add(coif);for(const[x,z,s,a]of[[-.07,.05,1,.25],[.085,.02,.9,-.3]]){const g=new THREE.Group();g.position.set(x,.4,z);g.rotation.set(.35,0,a);g.scale.setScalar(s);coif.add(g);M(sph(22,14),BL,g,{sc:[.12,.022,.11],c:2});M(sph(12,8),BL,g,{pos:[x*.9,-.055,.1],sc:[.026,.07,.022],c:2});M(sph(20,14),0xffb41f,g,{pos:[0,.022,0],sc:[.052,.04,.052],c:2})}
for(const[x,y,z,r]of[[.09,.12,.143,.02],[-.09,.1,.14,.022],[.02,.27,.158,.03],[0,.128,.184,.011]])M(new THREE.CircleGeometry(r,18),plat(0xffffff,{transparent:true,opacity:.8}),coif,{pos:[x,y,z+.004],rot:[y>.2?-.35:0,x*6,0],c:0});
const nuage=[];for(let i=0;i<26;i++)nuage.push(M(sph(12,8),plat(0xffffff,{transparent:true,opacity:.85}),sc,{c:0}));
// ---- minutage
const MA=fn('a2',.35),GO=fn('b4',.05),GR=dt('b5',1.15),G3=fn('c7',1.45),DA=fn('d2',.05),G4=dt('d4',-.25),CH=fn('d5',-.1),R1=dt('r1'),R2=dt('r2'),C2=fn('e2',.15),OMB=fn('f3',.2),GE=dt('f5',-.75),FI=DUREE-1.5;
const et=[[GO,.17,.4],[GR+.3,.4,.52],[G3,.52,.8],[DA+.8,.8,.95],[G4,.95,1.08],[R1+.5,1.08,.55],[R2+.3,.55,.15]];
const taille=t=>{let r=.17;for(const[a,,b]of et)if(t>a)r=mix(r,b,back(pr(t,a,a+.55)));return r};
const gob=(t,a)=>Math.exp(-(((t-a)/.22)**2)); // bouche qui s'ouvre
const etat=t=>{const ch=x=>t>x?Math.exp(-6*(t-x)):0,r=taille(t),rire=Math.max(P(t,R1-.1,R1+.1)*(1-P(t,fn('r1',.5),fn('r1',1))),P(t,R2-.1,R2+.1)*(1-P(t,fn('r2',.1),fn('r2',.5))));
  const bol=t<GO+.12;sal.visible=bol;vit(p1,t,0,TY+(bol?.13:0),bol?-1.5:-1.6,r,{rire,ouv:Math.max(gob(t,MA+.25),gob(t,GR+.2),k.pB*(t<FI&&t<GE?1:0)),re:t>fn('c7')&&t<G3?[0,0]:[.5*bruit(t*.8,2),.25*bruit(t*.6,5)+(r<.3?.35:-.25)],ferme:t>fn('c7',.3)&&t<G3?.42:0,ecrase:.3*ch(G3)*Math.sin((t-G3)*18)+.3*ch(GO)*Math.sin((t-GO)*18)});
  // la cuillère puis le grille-pain entrent dans la bouche
  const q=P(t,MA,MA+.4);cui.visible=t<MA+.4;cui.position.set(mix(.2,0,q),TY+mix(.3,.27,q),mix(-1.5,-1.3,q));cui.rotation.set(q*1.4,0,mix(-.55,0,q));cui.scale.setScalar(1-.75*q);
  const g=P(t,GR,GR+.32);gp.visible=t<GR+.32;gp.position.set(mix(.72,0,g),TY+.25*Math.sin(g*Math.PI)+.2*g,mix(-1.45,-1.2,g));gp.rotation.z=g*2;gp.scale.setScalar(1-.7*g);
  fa.visible=t<G4;sac.visible=false;coif.visible=true;oe.forEach(o=>o.visible=false);nuage.forEach(o=>o.visible=false);p2.g.visible=false;
  if(t>GE-.3){const u=P(t,GE,GE+1.1);vit(p2,t,.5,mix(-11,-1.2,u),-14,3.6,{ouv:k.pB,re:[-.1,-.35],ry:0});p1.t.visible=p1.lg.visible=false;p1.so.visible=true}
  const om=P(t,OMB,OMB+.5)*(1-.8*P(t,dt('f6',-.35),dt('f6',-.3)));so.intensity=mix(1.15,.1,om);return{couloir:false,fond:[mix(.5,.3,om),mix(.82,.38,om),mix(1,.6,om)],cab:mix(.55,.05,om),noir:mix(1,.6,om),tremble:.9*ch(CH)+.8*ch(C2)+.45*ch(GO)+.4*ch(G3)+(t>OMB&&t<GE+1?.35:0)+.5*k.pB*(t>GE?1:0),flash:Math.max(t>CH?.95*(1-P(t,CH+.15,CH+.9)):0,t>C2?.6*(1-P(t,C2+.1,C2+.5)):0)}};
// ---- cadrages
const surP=(z0,z1,f0,f1,o={})=>(t,q,u)=>{const r=taille(t),y=TY+r*.9;vue([o.x??.05,mix(1.5,1.6,q),mix(z0,z1,q)],[(o.cx??0),o.y??y,-1.6],mix(f0,f1,q));if(o.mains)mains(t,o.bas??-.05)};
const L_=(c,f)=>cabine(c,{x:-.08,z:-.35,pose:f});
const duo=(t,o={})=>{place(A,-.3,.1,Math.PI+(o.ra??-.12));pose(A,{t,parle:k.pL,bras:repos,...o.a});place(m,.3,.1,Math.PI+(o.rm??.12));pose(m,{t,parle:k.pM,bras:repos,...o.m})};
const PLANS=[
[0,(t,q,u)=>{vue([.04,1.62,mix(-.5,-.72,q)],[0,1.16,-1.5],mix(56,50,q));main(1,[.36,-.5,-.1],[mix(.3,.17,P(u,.1,.5)),-.28+.01*Math.sin(t*12),-.55],1,-.3)}],
[dt('a2',-.08),L_(0,()=>({peur:0,sourire:.3,re:[.3,.1],bras:[[-.4,.55,-1.7],[-.4,.55,-1.7]],tz:.07}))],
[fn('a2',.05),(t,q)=>{vue([.04,1.5,mix(-.62,-.8,q)],[0,1.17,-1.5],50)}],
[dt('a3',-.05),(t,q)=>{place(A,-.34,-.8,2.3);pose(A,{t,peur:P(q,.1,.3),sourire:-.3,re:[.3,-.5],bras:crispe,tx:.15});vue([.5,1.55,.1],[-.22,1.25,-1.3],58);main(1,[.36,-.5,-.1],[.18,-.2,-.55],1,-.3)}],
[dt('a4',-.08),L_(.7,()=>({peur:.15,sourire:-.4,re:[0,.1],tz:.1,bras:[[-.4,.55,-1.7],[-.4,.55,-1.7]]}))],
[dt('a5',-.05),(t,q)=>{vue([mix(-.35,.5,P(q,.05,.7)),1.55,-.2],[mix(-.7,.75,P(q,.05,.7)),1.05,-1.6],56);mains(t,-.07)}],
[dt('a6',-.08),L_(1,()=>({peur:.7,sourire:-.5,cligne:0}))],
[dt('b1',-.05),(t,q,u)=>{vue([.0,1.58,-.1],[0,1.3,-1.6],56);sachet(t,u,0)}],
[dt('b2',-.08),L_(.6,()=>({peur:.35,sourire:-.3,tz:-.08,bras:repos}))],
[dt('b3',-.05),(t,q)=>{place(m,.05,-.35,.05);pose(m,{t,parle:k.pM,peur:.3,sourire:.5,re:[.7,-.3],ty:.2,tx:.1,bras:[[-.3,.1,-.5],[-2.6,-.2,-2.1]]});vue([.1,1.55,.5],[.03,1.47,-.35],54);coif.visible=false}],
[dt('b4',-.05),(t,q)=>{surP(.1,-.05,54,62,{x:.1})(t,q)}],
[dt('b5',-.05),surP(.15,-.1,62,56,{mains:1,bas:-.08,y:1.3})],
[dt('b6',-.08),L_(0,t=>({peur:.9,sourire:-.8,bras:[[-2.5,-.25,-2.1],[-2.5,-.25,-2.1]],ty:.2*Math.sin(t*8)}))],
[dt('c1',-.05),surP(-.05,-.2,56,54,{x:.45,mains:1,y:1.25})],
[dt('c2',-.08),(t,q)=>{place(A,-.38,-.5,.5);pose(A,{t,parle:k.pL,peur:.9,sourire:-.6,re:[.4,.1],bras:[[-.3,.1,-.5],[-1.4,.25,-.1]]});vue([.35,1.6,.75],[-.2,1.35,-.9],56)}],
[dt('c3',-.08),L_(1,()=>({peur:.7,sourire:-.4,tx:.05}))],
[dt('c4',-.05),(t,q,u)=>{vue([.0,1.58,-.1],[0,1.3,-1.6],56);sachet(t,u,1)}],
[dt('c5',-.08),L_(.3,t=>({peur:.4,sourire:-.5,bras:[[-.9,.6,-1.3],[-.9,.6,-1.3]],ty:.15*Math.sin(t*6)}))],
[dt('c6',-.05),(t,q)=>{vue([.05,1.55,mix(.35,.15,q)],[0,1.4,-1.6],58);main(0,[-.36,-.5,-.1],[-.24,-.2+.03*Math.sin(t*7),-.55],0,.5);main(1,[.36,-.5,-.1],[.24,-.2-.03*Math.sin(t*7),-.55],0,-.5)}],
[dt('c7',-.05),(t,q)=>{place(m,.05,-.35,.05);pose(m,{t,parle:k.pM,peur:0,sourire:1,re:[0,.1],tz:.08*Math.sin(t*5),bras:[[-.9,.6,-1.3],[-.9,.6,-1.3]]});vue([.1,1.55,.6],[.03,1.45,-.35],56);coif.visible=false}],
[fn('c7',.15),(t,q)=>vue([.02,1.5,mix(mix(-.1,-.25,q),1.0,P(t,G3-.05,G3+.3))],[0,1.5,-1.6],58)],
[dt('c8',-.08),(t,q)=>{place(A,-.27,-.1,.25);pose(A,{t,parle:k.pL,peur:.5,sourire:-.7,re:[.3,.1],bras:repos});vue([.3,1.6,1.25],[-.12,1.45,-1],56)}],
[dt('d1',-.05),(t,q)=>{place(A,-.38,-.4,.6);pose(A,{t,peur:.4,sourire:-.2,re:[.4,.1],bras:repos});vue([.3,1.6,.7],[-.3,1.45,-.9],58);main(1,[.36,-.5,-.1],[.04,-.15,-.6],1,-.3)}],
[dt('d2',-.08),L_(.2,()=>({peur:0,sourire:.9,bras:[[-.5,.75,-2.2],[-.5,.75,-2.2]]}))],
[fn('d2',.05),(t,q,u)=>{const s=Math.sin(u*13);place(A,-.34,-.1,.35+.35*Math.sin(u*6.5),.09*Math.abs(s));pose(A,{t,peur:0,sourire:1,re:[.2,0],cligne:0,tx:.28*s,tz:.1*Math.sin(u*6.5),pen:.09*Math.sin(u*6.5),bras:[[-.35,.95+.4*s,-2.2],[-.35,.95+.4*s,-2.2]]});vue([.25,1.35,1.75],[-.1,1.2,-1],62)}],
[dt('d4',-.3),(t,q)=>{vue([.05,1.5,mix(.7,1.5,q)],[0,mix(1.9,1.8,q),-1.6],66);mains(t,.02)}],
[dt('d5',-.05),(t,q,u)=>{const c=P(t,CH-.45,CH);vue([.1,mix(1.5,.5,c),1.1],[mix(0,.1,c),mix(1.6,2.9,c),mix(-1.6,.5,c)],66,-.5*c);main(0,[-.36,-.45,-.1],[-.25,.02+.1*Math.sin(t*16),-.55],0,.5);main(1,[.36,-.45,-.1],[.25,.05-.1*Math.sin(t*16),-.55],0,-.5);
  const w=t-CH-.45;if(w>0)oe.forEach((o,i)=>{const z=pr(w,i*.28,.5+i*.28);o.visible=z>0&&z<1;o.position.set(.1+(i-.5)*.14,mix(2.8,.72,z*z),.95);o.rotation.x=w*9})
  if(t>CH)nuage.forEach((n,i)=>{const d=t-CH,a=has(i)*6.28,R=.25+d*(.4+has(i+5));n.visible=true;n.position.set(.1+Math.cos(a)*R,1.35+has(i+3)*.5-d*.15,.95+Math.sin(a)*R);n.scale.setScalar(.06+.09*has(i+7));n.material.opacity=cl(.85-d*.45)})}],
[dt('d6',-.05),(t,q)=>{place(A,.0,.45,.1);pose(A,{t,parle:k.pL,peur:.7,sourire:-.3,re:[0,-.5],tx:.4,bras:[[-.9,.1,-.9],[-.9,.1,-.9]]});vue([.05,.75,1.05],[0,1.38,.5],66)}],
[dt('d7',-.08),(t,q)=>{place(m,.0,.9,Math.PI,-.72);pose(m,{t,parle:k.pM,peur:.1,sourire:-.5,re:[0,.35],tx:-.15,bras:repos});vue([.05,1.15,mix(.12,.22,q)],[0,.9,.9],56)}],
[dt('d8',-.08),L_(.8,()=>({peur:0,sourire:.9,re:[0,-.4],tx:.15}))],
[dt('r1',-.1),(t,q)=>vue([.05,1.45,mix(1.5,1.2,q)],[0,1.6,-1.6],62)],
[dt('e1',-.08),(t,q)=>{const s=Math.sin(t*12);place(A,-.34,-.2,.35,.05*Math.abs(s));pose(A,{t,parle:k.pL,peur:0,sourire:1,re:[.3,0],bras:[[-2.7,.3,-.3],[-2.7,.3,-.3]]});vue([.3,1.55,1.2],[-.15,1.4,-1],58)}],
[dt('e2',-.08),(t,q,u)=>{const c=P(t,C2-.3,C2);place(m,.0,.9,Math.PI+c*.4,-.1-.62*c);pose(m,{t,parle:k.pM,peur:.5,sourire:-.7,re:[.2,.2],tx:-.1,bras:[[-1.0-1.4*c,.5,-1.2],[-1.0-1.4*c,.5,-1.2]],pen:.5*Math.sin(c*Math.PI)});vue([.05,1.5,.0],[0,mix(1.4,.95,c),.9],58)}],
[dt('r2',-.1),(t,q)=>vue([.05,1.5,mix(.3,-.3,q)],[0,mix(1.4,1.08,P(q,.2,.9)),-1.6],56)],
[dt('e3',-.05),(t,q)=>{place(A,-.5,-1.0,2.3);pose(A,{t,parle:k.pL,peur:.1,sourire:.7,re:[.3,-.6],tx:.3,ty:-.3,bras:repos});vue([.5,1.5,-.35],[-.12,1.2,-1.55],58)}],
[dt('e4',-.05),(t,q)=>{vue([.03,1.35,mix(-.65,-.95,q)],[0,1.03,-1.6],48)}],
[dt('e6',-.08),(t,q)=>{place(m,.0,-.35,.0);pose(m,{t,parle:k.pM,peur:.8,sourire:-.6,re:[0,-.2],ty:.35*Math.sin(t*10),bras:[[-1.4,.2,-1.1],[-1.4,.2,-1.1]]});vue([.05,1.55,.45],[.0,1.5,-.35],58)}],
[dt('e7',-.08),L_(.8,()=>({peur:0,sourire:1,re:[0,.05],tz:.1}))],
[dt('f1',-.08),L_(1,()=>({peur:.25,sourire:-.2,re:[.4,.5],tz:-.08}))],
[dt('f2',-.08),(t,q)=>{place(m,.0,-.35,.0);pose(m,{t,parle:k.pM,peur:0,sourire:.7,re:[.1,.05],bras:repos});vue([.05,1.55,.5],[.0,1.5,-.35],56)}],
[dt('f3',-.08),L_(1,()=>({peur:1,sourire:-.8,cligne:0,re:[0,.05]}))],
[fn('f3',.12),(t,q)=>{vue([.3,1.6,mix(-.3,-.55,q)],[.36,1.72,-2.7],58)}],
[dt('f5',-.95),(t,q)=>vue([.33,1.62,mix(-.75,-1.15,q)],[.37,1.82,-2.7],62)],
[dt('f6',-.35),(t,q)=>{duo(t,{a:{peur:1,sourire:-.6,re:[0,.3],cligne:0,bras:crispe},m:{peur:.5,sourire:-.3,re:[0,.3]}});vit(p1,t,0,TY,-1.2,.14,{re:[-.2,.1],ry:Math.PI});vue([.03,1.62,mix(-2.35,-2.15,q)],[0,1.28,.1],58)}]];
return{PLANS,etat,textes:[[FI+.05,DUREE+9,'FIN',230,520]]}}
