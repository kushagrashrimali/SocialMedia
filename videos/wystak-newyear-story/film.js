import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {MeshSurfaceSampler} from 'three/addons/math/MeshSurfaceSampler.js';
await Promise.all([600,700,800].map(w=>document.fonts.load(w+' 40px P')));
const logo=new Image();logo.src='logo.png';await logo.decode();
const W=1080,H=1920,PI=Math.PI,V3=T.Vector3;
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;const rr=(a,b)=>a+(b-a)*rnd();
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=1.05;
const S=new T.Scene();
const C={cream:'#f6e7cd',white:'#fff8ea',teal:'#1f8f88',pine:'#2f6f5b',rose:'#e8637a',must:'#eeb03c',terra:'#cf6e45',wood:'#c08a55',navy:'#25356f',dark:'#2c2030',violet:'#7a3ad0',sky:'#a9d3e6'};
// ---- textures
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const tex=(c,srgb)=>{const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
const feltC=cv(1024,1024,(x)=>{x.fillStyle='#808080';x.fillRect(0,0,1024,1024);const w=(px,py,f)=>{for(const a of[-1024,0,1024])for(const b of[-1024,0,1024]){if(px+a<-150||px+a>1174||py+b<-150||py+b>1174)continue;x.save();x.translate(px+a,py+b);f();x.restore()}};
 for(let i=0;i<260;i++){const r=rr(40,130),k=rnd()<.5?0:255;w(rnd()*1024,rnd()*1024,()=>{const g=x.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,`rgba(${k},${k},${k},.10)`);g.addColorStop(1,`rgba(${k},${k},${k},0)`);x.fillStyle=g;x.fillRect(-r,-r,2*r,2*r)})}
 for(let i=0;i<15000;i++){const k=rnd()<.5?0:255,a=rnd()*6.3,L=rr(14,60),q=rr(-22,22);x.strokeStyle=`rgba(${k},${k},${k},${rr(.08,.3)})`;x.lineWidth=rr(.8,2.2);w(rnd()*1024,rnd()*1024,()=>{x.rotate(a);x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(L/2,q,L,0);x.stroke()})}});
const feltT=(()=>{const n=1024,src=cv(n,n,x=>{x.filter='blur(1.2px)';x.drawImage(feltC,0,0)}).getContext('2d').getImageData(0,0,n,n).data,h=(x,y)=>src[(((y+n)%n)*n+(x+n)%n)*4];return tex(cv(n,n,x=>{const d=x.createImageData(n,n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4;d.data[k]=h(i,j);d.data[k+1]=128+(h(i+1,j)-h(i-1,j))*1.2;d.data[k+2]=128-(h(i,j+1)-h(i,j-1))*1.2;d.data[k+3]=255}x.putImageData(d,0,0)}))})();
const knitT=tex(cv(128,128,(x)=>{x.fillStyle='#4a4a4a';x.fillRect(0,0,128,128);for(let r=-1;r<3;r++)for(let c=0;c<2;c++)for(const s of[-1,1]){x.save();x.translate(c*64+32+s*15,r*64+34);x.rotate(s*-.5);const g=x.createLinearGradient(-15,0,15,0);g.addColorStop(0,'#666');g.addColorStop(.5,'#fff');g.addColorStop(1,'#666');x.fillStyle=g;x.beginPath();x.ellipse(0,0,14.5,38,0,0,7);x.fill();x.strokeStyle='rgba(0,0,0,.28)';x.lineWidth=2;for(const k of[-6,0,6]){x.beginPath();x.moveTo(k-4,-28);x.lineTo(k+4,28);x.stroke()}x.restore()}}));
// ---- materials: felt = triplanar fibre map on colour + normal
const mc={};
const patch=(m,sc=.55,amt=1)=>{m.onBeforeCompile=s=>{s.uniforms.fT={value:feltT};
 s.vertexShader='varying vec3 vO,vON;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position*length(modelMatrix[0].xyz);vON=normal;');
 s.fragmentShader='uniform sampler2D fT;uniform mat3 normalMatrix;varying vec3 vO,vON;vec3 fG=vec3(0.);float fF(){vec3 b=pow(abs(normalize(vON)),vec3(4.));b/=b.x+b.y+b.z;vec3 q=vO*'+sc.toFixed(3)+';vec3 A=texture2D(fT,q.zy).rgb,B=texture2D(fT,q.xz).rgb,D=texture2D(fT,q.xy).rgb;fG=vec3(0.,A.b-.5,A.g-.5)*b.x+vec3(B.g-.5,0.,B.b-.5)*b.y+vec3(D.g-.5,D.b-.5,0.)*b.z;return A.r*b.x+B.r*b.y+D.r*b.z;}\n'+s.fragmentShader
 .replace('#include <map_fragment>','#include <map_fragment>\nfloat fh=fF();diffuseColor.rgb*=mix(1.,.7+.6*fh,'+amt.toFixed(2)+');')
 .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nnormal=normalize(normal-normalMatrix*fG*.85);')};m.customProgramCacheKey=()=>'f'+sc+amt;return m};
const F=(c,o={})=>mc['f'+c+JSON.stringify(o)]??=patch(new T.MeshPhysicalMaterial({color:c,roughness:1,sheen:.6,sheenRoughness:.6,sheenColor:new T.Color(c).lerp(new T.Color('#fff'),.5),...o}));
const K=(c,rx,ry)=>mc['k'+c+rx+ry]??=(()=>{const t=knitT.clone();t.repeat.set(rx,ry);t.needsUpdate=true;return new T.MeshPhysicalMaterial({color:new T.Color(c).multiplyScalar(1.25),map:t,bumpMap:t,bumpScale:3.5,roughness:1,sheen:.5,sheenColor:new T.Color(c)})})();
const Pl=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.45,clearcoat:.4,...o});
// fibres
const fg=new T.BufferGeometry();fg.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.35,.6,.16,-.5,0,0,.35,.6,.16,.1,1,.45],3));fg.setAttribute('normal',new T.Float32BufferAttribute(Array(6).fill([0,1,0]).flat(),3));
const fmc={};const fm=c=>fmc[c]??=(()=>{const m=new T.MeshStandardMaterial({color:new T.Color(c).lerp(new T.Color('#fff'),.14),roughness:1,side:2});m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};return m})();
function fuzz(m,c,d=1500,L=.085){m.updateWorldMatrix(true,false);const ws=m.getWorldScale(new V3()),avg=(ws.x+ws.y+ws.z)/3;const g=m.geometry.index?m.geometry.toNonIndexed():m.geometry;const p=g.attributes.position;let A=0;const a=new V3(),b=new V3(),e=new V3();for(let i=0;i<p.count;i+=3){a.fromBufferAttribute(p,i);b.fromBufferAttribute(p,i+1).sub(a);e.fromBufferAttribute(p,i+2).sub(a);A+=b.cross(e).length()/2}
 const n=Math.min(40000,A*avg*avg*d|0);const q=new T.InstancedMesh(fg,fm(c),n),sm=new MeshSurfaceSampler(new T.Mesh(g)).setRandomGenerator(rnd).build(),o=new T.Object3D(),N=new V3(),P=new V3(),up=new V3(0,1,0);
 for(let i=0;i<n;i++){sm.sample(P,N);o.position.copy(P);N.x+=rr(-.9,.9);N.y+=rr(-.9,.9);N.z+=rr(-.9,.9);N.normalize();o.quaternion.setFromUnitVectors(up,N);o.rotateY(rnd()*6.3);const l=L*rr(.35,1.15)/avg;o.scale.set(.0085/avg,l,l);o.updateMatrix();q.setMatrixAt(i,o.matrix)}q.receiveShadow=m.receiveShadow;q.frustumCulled=false;m.add(q);return m}
const todo=[];
const mesh=(g,m,p,par,fz)=>{const col=typeof m=='string'?m:null;const x=new T.Mesh(g,col?F(col):m);if(p)x.position.set(...p);x.castShadow=x.receiveShadow=true;par.add(x);if(col&&fz!==0)todo.push([x,col,fz]);else if(fz)todo.push([x,fz.c,fz.d]);return x};
const box=(w,h,d,r,m,p,par,fz)=>mesh(new RoundedBoxGeometry(w,h,d,5,r),m,p,par,fz);
const cyl=(a,b,h,m,p,par,fz,n=48)=>mesh(new T.CylinderGeometry(a,b,h,n),m,p,par,fz);
const puck=(r,h,m,p,par,fz,b=.05)=>{const q=new T.Path();q.moveTo(0,-h/2);q.lineTo(r-b,-h/2);q.quadraticCurveTo(r,-h/2,r,-h/2+b);q.lineTo(r,h/2-b);q.quadraticCurveTo(r,h/2,r-b,h/2);q.lineTo(0,h/2);return mesh(new T.LatheGeometry(q.getPoints(8),64),m,p,par,fz)};
const ball=(r,m,p,par,fz,n=36)=>mesh(new T.SphereGeometry(r,n,n*.7|0),m,p,par,fz);
const G=(par=S,p)=>{const g=new T.Group();par.add(g);if(p)g.position.set(...p);return g};
const tube=(pts,r,c,par,n=200,closed=false)=>mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new V3(...p)),closed,'centripetal'),n,r,10,closed),c,null,par);
const stitches=(pts,c,par,step=.17,r=.018,closed=false)=>{const k=new T.CatmullRomCurve3(pts.map(p=>new V3(...p)),closed,'catmullrom',.02),L=k.getLength(),n=Math.round(L/step);const g=new T.CapsuleGeometry(r,step*.5,4,8);for(let i=0;i<n;i++){const u=(i+.5)/n,m=mesh(g,F(c),k.getPointAt(u).toArray(),par,0);m.quaternion.setFromUnitVectors(new V3(0,1,0),k.getTangentAt(u))}};
const rectP=(x,y,w,h,z,i=.1)=>{const a=x-w/2+i,b=x+w/2-i,c=y-h/2+i,d=y+h/2-i;return[[a,c,z],[(a+b)/2,c,z],[b,c,z],[b,(c+d)/2,z],[b,d,z],[(a+b)/2,d,z],[a,d,z],[a,(c+d)/2,z]]};
const embro=(w,h,draw)=>{const c=cv(w,h,(x)=>{draw(x);x.globalCompositeOperation='source-atop';for(let i=-h;i<w;i+=5){x.strokeStyle=i%10?'rgba(255,255,255,.17)':'rgba(0,0,0,.16)';x.lineWidth=2.4;x.beginPath();x.moveTo(i,h);x.lineTo(i+h*.55,0);x.stroke()}});return tex(c,true)};
const decal=(w,h,t,p,par)=>{const m=mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,transparent:true,roughness:.8,alphaTest:.02}),p,par);m.castShadow=false;return m};
// ---- light
{const e=new T.Scene();e.background=new T.Color('#8d8078');const l=(w,h,p,i,c)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:2}));m.position.set(...p);m.lookAt(0,0,0);e.add(m)};l(9,6,[-7,8,5],5,'#fff2dc');l(4,8,[9,3,4],3,'#ffd3b0');S.environment=new T.PMREMGenerator(R).fromScene(e,.04).texture;S.environmentIntensity=.55}
const hemi=new T.HemisphereLight('#fff3e2','#a5765a',.75);S.add(hemi);
const key=new T.DirectionalLight('#fff0d8',2.5);key.position.set(-6,12,13);key.castShadow=true;key.shadow.mapSize.set(4096,4096);Object.assign(key.shadow.camera,{left:-7,right:7,top:10,bottom:-6,near:1,far:40});key.shadow.radius=6;key.shadow.bias=-.0005;key.shadow.normalBias=.04;S.add(key);
const lampL=new T.PointLight('#ffb765',0,9,2);lampL.position.set(-1.2,5.6,.6);S.add(lampL);const cntL=new T.PointLight('#ffb765',0,8,2);cntL.position.set(2,4.6,1.4);S.add(cntL);
// ---- room
const room=G();
{const s=new T.Shape();s.moveTo(-8,-1);s.lineTo(8,-1);s.lineTo(8,14);s.lineTo(-8,14);s.closePath();const w=new T.Path();const x=-3.05,y=2.75,a=3.75,b=3.55,r=.35;w.moveTo(x+r,y);w.lineTo(x+a-r,y);w.quadraticCurveTo(x+a,y,x+a,y+r);w.lineTo(x+a,y+b-r);w.quadraticCurveTo(x+a,y+b,x+a-r,y+b);w.lineTo(x+r,y+b);w.quadraticCurveTo(x,y+b,x,y+b-r);w.lineTo(x,y+r);w.quadraticCurveTo(x,y,x+r,y);s.holes.push(w);
 mesh(new T.ExtrudeGeometry(s,{depth:.3,bevelSize:.05,bevelThickness:.05,bevelSegments:3}),F(C.cream),[0,0,-2.9],room);
 // window frame
 const fr=(px,py,pw,ph)=>box(pw,ph,.3,.09,C.terra,[px,py,-2.52],room);fr(-3.05,4.52,.24,3.75);fr(.7,4.52,.24,3.75);fr(-1.17,6.33,4,.24);fr(-1.17,4.6,.13,3.5);fr(-1.17,5.05,3.7,.13);box(4.4,.2,.75,.08,C.terra,[-1.17,2.68,-2.35],room);
 stitches([[-3.05,2.95,-2.35],[-3.05,6.2,-2.35]],C.cream,room);stitches([[.7,2.95,-2.35],[.7,6.2,-2.35]],C.cream,room);stitches([[-2.9,6.33,-2.35],[.55,6.33,-2.35]],C.cream,room)}
{const f=mesh(new T.PlaneGeometry(16,14),F('#a9643f'),[0,0,2],room);f.rotation.x=-PI/2;for(let i=0;i<9;i++)stitches([[-7,.012,-2.2+i*.95],[7,.012,-2.2+i*.95]],'#d79a70',room,.26,.016)}
box(16,.5,.14,.06,C.teal,[0,.25,-2.52],room);
{puck(2.25,.06,C.must,[-1.35,.04,.75],room);for(let i=0;i<13;i++){const q=mesh(new T.TorusGeometry(.15+i*.165,.085,10,90),K(i==8||i==4?C.cream:C.must,8+i*9,2),[-1.35,.06,.75],room);q.rotation.x=PI/2}const t=mesh(new T.TorusGeometry(2.25,.085,12,90),K(C.rose,80,2),[-1.35,.07,.75],room);t.rotation.x=PI/2;}
// table
puck(.95,.17,C.white,[-1.5,1.32,.75],room);cyl(.13,.16,1.2,C.wood,[-1.5,.68,.75],room);puck(.55,.12,C.wood,[-1.5,.14,.75],room);
stitches(Array.from({length:16},(_,i)=>[-1.5+.86*Math.cos(i/16*2*PI),1.41,.75+.86*Math.sin(i/16*2*PI)]),C.rose,room,.15,.016,true);
{puck(.13,.1,C.teal,[-1.45,1.46,.95],room,null,.03);for(let i=0;i<3;i++){const c=[C.rose,C.must,C.terra][i];ball(.095,c,[-1.52+i*.08,1.75+(i%2)*.07,.92],room);tube([[-1.45,1.5,.95],[-1.52+i*.08,1.72,.92]],.014,C.pine,room,6)}}
// chairs
const chair=(p,r,c)=>{const g=G(room,p);g.rotation.y=r;puck(.56,.2,K(c,16,2),[0,.78,0],g,{c,d:500});for(const[a,b]of[[-.34,-.34],[.34,-.34],[-.34,.34],[.34,.34]])cyl(.06,.05,.75,C.wood,[a,.38,b],g);
 const s=new T.Shape();s.absellipse(0,0,.6,.7,0,2*PI);mesh(new T.ExtrudeGeometry(s,{depth:.12,bevelSize:.07,bevelThickness:.07,bevelSegments:5,curveSegments:40}),c,[0,1.72,-.62],g);stitches(Array.from({length:14},(_,i)=>[.52*Math.cos(i/14*2*PI),1.72+.62*Math.sin(i/14*2*PI),-.42]),C.cream,g,.16,.018,true);return g};
chair([-2.35,0,-.35],.3,C.rose);chair([-.45,0,-.55],-.3,C.rose);
// counter
box(3.3,1.5,1,.12,C.teal,[2.45,.75,.35],room);box(3.55,.2,1.25,.09,C.wood,[2.42,1.58,.38],room);
stitches(rectP(2.45,.72,3.2,1.3,.875,.12),C.cream,room,.18,.02,true);
for(let i=0;i<4;i++){const c=[C.must,C.rose,C.cream,C.must][i];const s=new T.Shape();s.moveTo(-.3,.0);s.lineTo(.3,0);s.lineTo(0,-.5);s.closePath();mesh(new T.ExtrudeGeometry(s,{depth:.05,bevelSize:.02,bevelThickness:.02}),c,[1.15+i*.68,1.4,.9],room)}
{const g=G(room,[3.05,1.68,.1]);box(.95,1.0,.7,.14,C.navy,[0,.5,0],g);box(.75,.12,.55,.05,C.must,[0,1.05,0],g);box(.6,.1,.25,.04,C.must,[0,.55,.4],g);cyl(.08,.08,.2,C.white,[0,.1,.45],g);ball(.06,C.rose,[-.25,.8,.36],g);ball(.06,C.must,[0,.8,.36],g)}
// tap stand
const stand=G(room,[1.18,1.68,.55]);stand.rotation.y=-.25;{box(.62,.1,.4,.04,C.wood,[0,.05,0],stand);const b=G(stand,[0,.52,0]);b.rotation.x=-.14;box(.62,.84,.09,.06,C.cream,[0,0,0],b,500);
 decal(.52,.72,embro(520,720,x=>{x.fillStyle=C.navy;x.font='800 104px P';x.textAlign='center';x.fillText('TAP',260,420);x.fillText('HERE',260,530);x.strokeStyle=C.rose;x.lineWidth=30;x.lineCap='round';[50,105,160].forEach(r=>{x.beginPath();x.arc(260,280,r,-PI*.75,-PI*.25);x.stroke()})}),[0,0,.055],b);stitches(rectP(0,0,.62,.84,.05,.05),C.rose,b,.08,.009,true)}
// shelf
box(2.3,.13,.45,.05,C.wood,[2.35,3.55,-2.3],room);[C.rose,C.must,C.teal,C.white].forEach((c,i)=>{cyl(.15,.12,.27,c,[1.6+i*.42,3.76,-2.25],room)});
// embroidery hoop = points
const hoop=G(room,[2.2,5.2,-2.42]);{const d=mesh(new T.CircleGeometry(.98,64),C.white,[0,0,.04],hoop,0);const t=mesh(new T.TorusGeometry(1.0,.075,14,80),Pl('#d9a566',{roughness:.55}),[0,0,.06],hoop);box(.2,.14,.16,.04,Pl('#e6bd5c'),[0,1.09,.06],hoop);
 stitches(Array.from({length:24},(_,i)=>[.86*Math.cos(i/24*2*PI),.86*Math.sin(i/24*2*PI),.06]),C.rose,hoop,.13,.015,true)}
const hd={};let hN=null;const setHoop=(n,pop=1)=>{n=String(n);if(n!==hN){if(hN!==null)hd[hN].visible=false;hd[n]??=decal(1.6,1.2,embro(960,720,x=>{x.textAlign='center';x.fillStyle=C.violet;x.font='800 400px P';x.fillText(n,480,420);x.fillStyle=C.navy;x.font='700 132px P';x.fillText('POINTS',480,590)}),[0,.02,.07],hoop);hd[n].visible=true;hN=n}hd[n].scale.setScalar(pop)};
// plant
{const g=G(room,[-2.95,0,2.45]);puck(.42,.75,C.terra,[0,.4,0],g,null,.1);const lf=new T.SphereGeometry(.5,24,16);for(let i=0;i<9;i++){const a=i/9*2*PI,m=mesh(lf,i%2?C.pine:'#4d9a6f',[Math.cos(a)*.3,1.15+(i%3)*.22,Math.sin(a)*.3],g);m.scale.set(.26,.95,.12);m.rotation.set(Math.sin(a)*.6,-a,-Math.cos(a)*.6)}}
// cat
const cat=G(room,[.05,2.78,-2.1]);{const c='#e79b4b';const b=ball(.33,c,[0,.3,0],cat);b.scale.set(1,1.05,.8);const h=G(cat,[-.03,.78,.12]);cat.h=h;ball(.25,c,[0,0,0],h);for(const s of[-1,1]){const e=mesh(new T.ConeGeometry(.09,.17,20),c,[s*.14,.23,0],h);e.rotation.z=-s*.25;ball(.028,Pl(C.dark),[s*.09,.03,.235],h)}ball(.03,C.rose,[0,-.04,.25],h);tube([[.25,.12,.1],[.5,.08,.2],[.62,.3,.2],[.55,.5,.2]],.06,c,cat,24)}
// ---- outside
const sky=mesh(new T.PlaneGeometry(9,8),F(C.sky),[-1.2,4.6,-6],S);sky.castShadow=false;const setSky=c=>{sky.material=F(c)};
const puff=(par,p,c,s=1)=>{const g=G(par,p);g.scale.setScalar(s);[[0,0,.42],[-.42,-.08,.3],[.43,-.06,.32],[.18,.2,.3]].forEach(([x,y,r])=>ball(r,c,[x,y,0],g));return g};
const roof=(par,x,c,c2,h)=>{box(1.15,h,.6,.08,c,[x,2.3+h/2,-4.6],par);const s=new T.Shape();s.moveTo(-.72,0);s.lineTo(.72,0);s.lineTo(0,.55);s.closePath();mesh(new T.ExtrudeGeometry(s,{depth:.6,bevelSize:.05,bevelThickness:.05}),c2,[x,2.3+h,-4.9],par);return box(.26,.32,.05,.03,C.must,[x,2.3+h*.68,-4.28],par,0)};
const town=G();const wins=[roof(town,-2.9,'#e9c7a0',C.terra,1.1),roof(town,-1.5,'#9fc7bd',C.pine,.85),roof(town,.35,'#efb1a6',C.rose,1.2)];
const ftree=(par,x,c,s=1)=>{const g=G(par,[x,2.4,-4]);g.scale.setScalar(s);cyl(.08,.1,1.1,C.wood,[0,.4,0],g);[[0,1.35,.48],[-.38,1.1,.36],[.38,1.12,.36],[.1,1.7,.32],[-.22,1.6,.3]].forEach(([a,b,r])=>ball(r,c,[a,b,0],g));return g};
const env={};
env.jan=G();ftree(env.jan,-.6,'#8fae9a');puff(env.jan,[-2.3,5.7,-5],C.white,.8);puff(env.jan,[-.2,5.5,-5.2],'#f2f4f5',.7);ball(.42,'#f7d98f',[-1.0,6.0,-5.6],env.jan);
const petals=[],beads=[],kites=[],poms=[];env.mar=G();ftree(env.mar,-.6,'#f08fb0',1.15);ball(.5,C.must,[-2.4,5.7,-5.4],env.mar);puff(env.mar,[.1,5.8,-5.2],C.white,.7);for(let i=0;i<9;i++){const q=petals[i]=ball(.06,'#f7a8c2',[-2.6+rnd()*3,3.2+rnd()*2.6,-3.7],env.mar);q.scale.y=.4}
env.jul=G();ftree(env.jul,-.6,'#3f7f66');puff(env.jul,[-2.2,5.9,-4.4],'#6d7a92',1.25);puff(env.jul,[-.6,6.0,-4.5],'#7f8ca3',1.2);puff(env.jul,[.5,5.8,-4.3],'#66738c',1);
for(let i=0;i<13;i++){const x=-2.85+i*.29+rr(-.05,.05);tube([[x,6.4,-3.5],[x,2.6,-3.5]],.007,'#dcebf5',env.jul,4);for(let j=0;j<5;j++){const y=2.95+j*.66+(i%3)*.22;if(y<6.1){const d=ball(.06,'#9cc6e6',[x,y,-3.5],env.jul,300,16);d.scale.y=1.6;beads.push([d,y])}}}
env.oct=G();ftree(env.oct,-.6,'#e39a3c',1.1);ball(.55,'#f0713f',[-1.9,4.5,-5.5],env.oct);puff(env.oct,[.0,5.8,-5.2],'#ffd9b8',.7);
{const kite=(x,y,c,c2,r)=>{const g=G(env.oct,[x,y,-4]);g.rotation.z=r;kites.push([g,x,y,r]);const m=box(.46,.46,.04,.02,c,[0,0,0],g);m.rotation.z=PI/4;const n=box(.2,.2,.05,.02,c2,[0,0,.02],g);n.rotation.z=PI/4;tube([[0,-.32,0],[.1,-.55,0],[-.05,-.8,0],[.12,-1.1,0]],.014,c2,g,20)};kite(-2.4,5.7,C.teal,C.must,.3);kite(-.75,5.95,C.rose,C.white,-.25)}
env.dec=G();ftree(env.dec,-.6,'#2f6f5b',1);
const pom=(x,y,r,c,c2)=>{const g=G(env.dec,[x,y,-4.6]);poms.push(g);for(let i=0;i<22;i++){const a=i/22*2*PI,L=i%2?r:r*.68;tube([[Math.cos(a)*r*.18,Math.sin(a)*r*.18,0],[Math.cos(a)*L,Math.sin(a)*L,.05]],.022,i%2?c:c2,g,4);ball(i%2?.07:.055,i%2?c:c2,[Math.cos(a)*L,Math.sin(a)*L,.06],g,500,16)}ball(.12,c2,[0,0,.05],g)};const GL=['#ffd045','#fffdf0','#ff6f8f','#ffc9d3','#5fd3b8'];pom(-2.25,5.55,.85,GL[0],GL[1]);pom(.0,5.65,.72,GL[2],GL[3]);pom(-1.0,4.75,.5,GL[4],GL[1]);GL.concat('#a86cf5').forEach(c=>{for(const m of[F(c),fm(c)]){m.emissive=new T.Color(c);m.emissiveIntensity=c=='#a86cf5'?.1:.75}});
// ---- people
const bodyG=new T.LatheGeometry(new T.SplineCurve([[0,0],[.34,0],[.42,.07],[.41,.27],[.36,.6],[.28,.82],[.15,.93],[.001,.96]].map(p=>new T.Vector2(...p))).getPoints(48),56);
const pegs=[];
function peg(o){const g=G(S,o.p);g.eyes=[];pegs.push(g);g.rotation.y=o.r||0;g.scale.setScalar(o.s||1.75);
 mesh(bodyG,K(o.c,15,9),null,g,{c:o.c,d:700});if(o.apron){const a=mesh(new T.LatheGeometry(new T.SplineCurve([[.43,.09],[.425,.27],[.375,.6]].map(p=>new T.Vector2(...p))).getPoints(20),30,-.85,1.7),F(o.apron,{side:2}),null,g);stitches([[-.27,.5,.31],[0,.52,.405],[.27,.5,.31]],C.cream,g,.07,.009)}
 if(o.scarf){const t=mesh(new T.TorusGeometry(.23,.09,16,48),K(o.scarf,14,3),[0,.88,0],g,{c:o.scarf,d:900});t.rotation.x=PI/2;const e=box(.14,.36,.07,.03,K(o.scarf,1,3),[.14,.68,.33],g);e.rotation.x=-.12}
 const h=G(g,[0,1.2,0]);g.h=h;if(o.look)h.rotation.set(o.look[0],o.look[1],o.look[2]||0);ball(.35,o.skin,[0,0,0],h,1100,44);
 for(const s of[-1,1]){const e=ball(.04,Pl(C.dark,{roughness:.15}),[s*.12,.03,.335],h);e.scale.z=.55;g.eyes.push(e);const k=ball(.06,'#ee8784',[s*.205,-.07,.27],h,400);k.scale.z=.35;k.castShadow=false}ball(.034,o.skin,[0,-.02,.35],h,300);
 {const pts=[];const f=o.sad?-1:1;for(let i=0;i<=8;i++){const a=(i/8-.5)*2;pts.push([a*.07,-.105+f*.03*(a*a-.5),.338])}tube(pts,.011,C.dark,h,16)}
 if(o.hair){const a=mesh(new T.SphereGeometry(.375,44,30,0,2*PI,0,PI*.5),o.hair,[0,.03,-.03],h,1400);a.rotation.x=-.38;if(o.long){const l=ball(.32,o.hair,[0,-.13,-.14],h);l.scale.set(1.1,1.15,.75)}if(o.bun)ball(.17,o.hair,[0,.34,-.2],h);if(o.beard){const b=mesh(new T.SphereGeometry(.365,44,20,0,2*PI,PI*.67,PI*.33),o.hair,[0,0,0],h);b.rotation.x=-.12}}
 if(o.turban){const t=ball(.38,o.turban,[0,.18,-.03],h);t.scale.set(1,.72,1);const u=mesh(new T.TorusGeometry(.3,.09,16,44),o.turban,[0,.13,-.01],h);u.rotation.x=PI/2-.18}
 if(o.hat){const q=G(h,[0,.32,-.02]);q.rotation.z=o.tilt||.14;mesh(new T.ConeGeometry(.19,.46,40),o.hat,[0,.2,0],q);ball(.08,C.white,[0,.45,0],q);const t=mesh(new T.TorusGeometry(.185,.028,10,40),C.white,[0,-.02,0],q);t.rotation.x=PI/2}
 const arm=(s,rot)=>{const a=G(g,[s*.33,.72,.03]);a.rotation.set(...rot);mesh(new T.CapsuleGeometry(.082,.26,8,18),K(o.c,4,5),[0,-.17,0],a,{c:o.c,d:700});ball(.09,o.skin,[0,-.37,0],a);return a};
 g.L=arm(-1,o.aL||[-.3,0,-.3]);g.R=arm(1,o.aR||[-.3,0,.3]);
 if(o.phone){const p=G(g.R,[0,-.5,0]);p.rotation.x=.15;box(.25,.44,.06,.035,C.navy,[0,-.02,0],p);for(const z of[.034,-.034]){const f=box(.2,.36,.01,.004,C.violet,[0,-.02,z],p,0)}}
 if(o.cup){const p=G(o.cup<0?g.L:g.R,[0,-.45,.08]);g.cup=p;p.rotation.x=1.2;cyl(.1,.08,.17,C.white,[0,0,0],p)}
 g.b={p:g.position.clone(),r:g.rotation.clone(),h:g.h.rotation.clone(),L:g.L.rotation.clone(),R:g.R.rotation.clone()};return g}
const sk=['#e9b78d','#c18455','#a0633d','#d99f6e','#80502f'];const HERO={c:C.must,scarf:C.rose,skin:sk[1],hair:'#3a2420',bun:1};const OWN={c:C.white,apron:C.pine,skin:sk[2],hair:'#241613',beard:1};
const cupOn=(par,p)=>{const g=G(par,p);puck(.2,.05,C.teal,[0,.03,0],g,null,.02);cyl(.14,.1,.22,C.teal,[0,.16,0],g);cyl(.12,.12,.02,'#5a3520',[0,.265,0],g);const t=mesh(new T.TorusGeometry(.07,.02,8,20),C.teal,[.15,.16,0],g);return g};
const yarn=(pts,n=300)=>tube(pts,.05,C.violet,S,n);
const oP=[2.05,.95,-.95],seat=[-2.3,.9,-.25],seat2=[-.5,.9,-.45];
const pin=(x,y,z=-2.35)=>ball(.075,C.must,[x,y,z],S);
// ==== film: every shot is a pure function of local time, stepped at 12 fps
const FPS=12;const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));const pr=(t,a,d)=>cl((t-a)/d);const sm=u=>u*u*(3-2*u);const back=u=>{const c=1.9;u-=1;return 1+(c+1)*u*u*u+c*u*u};const lp=(a,b,u)=>a+(b-a)*u;
const h1=n=>{const x=Math.sin(n*127.1+31.7)*43758.5453;return(x-Math.floor(x))*2-1};
const lpA=(A,B,u)=>A.map((p,i)=>p.map((v,k)=>lp(v,B[i][k],u)));
let ym=null;const setYarn=(pts,o={})=>{if(ym){S.remove(ym);ym.traverse(x=>{x.geometry&&x.geometry!==fg&&x.geometry.dispose();x.isInstancedMesh&&x.dispose()});ym=null}const u=o.u??1;if(u<=.01)return;const c=new T.CatmullRomCurve3(pts.map(p=>new V3(...p)),false,'centripetal');const n=o.n||220,q=[];const L=c.getSpacedPoints(n);const m=Math.max(2,Math.round(n*u));for(let i=0;i<=m;i++)q.push(L[i]);const col=o.c||C.violet;ym=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(q),m,o.r||.05,8),F(col));ym.castShadow=ym.receiveShadow=true;S.add(ym);fuzz(ym,col,o.d||1100,FL)};
let FL=.085;
const rs=(g,t,k)=>{const b=g.b;g.position.copy(b.p);g.rotation.copy(b.r);g.h.rotation.copy(b.h);g.L.rotation.copy(b.L);g.R.rotation.copy(b.R);g.rotation.z+=h1(k*3.1+b.p.x)*.007;g.h.rotation.z+=h1(k*1.7+b.p.x*5)*.012;g.eyes.forEach(e=>e.scale.y=1)};
const blink=(g,t,...at)=>{if(at.some(a=>t>=a&&t<a+.13))g.eyes.forEach(e=>e.scale.y=.15)};
// hop along a line in n hops
const hop=(g,from,u,n,hgt=.5)=>{const b=g.b.p;const v=u>=1?1:(Math.floor(u*n)+sm(u*n%1))/n;g.position.set(lp(from[0],b.x,v),lp(from[1],b.y,v)+(u<1?Math.sin(u*n%1*PI)*hgt:0),lp(from[2],b.z,v));if(u<1)g.rotation.z+=Math.sin(u*n*PI)*.09};
const catB={p:cat.position.clone()};const catIdle=(t,k)=>{cat.h.rotation.z=.06*Math.sin(t*2.2);cat.rotation.z=h1(k)*.01};
const TH={hoop:[2.2,4.2,-2.3],
 jan:[[2.2,4.2,-2.3],[1.75,3.95,-2.1],[1.05,3.3,-1.2],[.95,2.7,0],[1.0,2.2,.5]],
 seat:[[2.2,4.2,-2.3],[1.7,3.6,-2.2],[.95,3.2,-2.25],[.4,2.55,-1.4],[-.1,2.2,-.3],[-.8,2.0,.35],[-1.2,1.98,.5],[-1.5,2.0,.55],[-1.75,2.05,.55],[-1.95,2.1,.55]],
 floor:[[2.2,4.2,-2.3],[1.7,3.6,-2.2],[.95,3.15,-2.25],[.55,1.6,-1.6],[.3,.35,-.4],[-.1,.16,1.2],[-.9,.18,2.2],[-1.9,.18,2.55],[-1.6,.2,3.05],[-1.05,.2,2.75]]};
const ringG=G(stand,[0,1.0,.1]);const rings=[.24,.42,.6].map(r=>{const m=new T.Mesh(new T.TorusGeometry(r,.028,10,40,PI*.6),new T.MeshBasicMaterial({color:C.rose,transparent:true}));m.rotation.z=PI*.2;m.visible=false;ringG.add(m);return m});
const tapRings=t=>rings.forEach((m,i)=>{const u=pr(t,i*.09,.55);m.visible=t>=i*.09&&u<1;m.material.opacity=1-u*u;m.scale.setScalar(.7+.5*u)});
const conf=[];const mkConf=()=>{for(let i=0;i<64;i++){const c=[C.must,C.rose,C.teal,C.white][i%4],q=ball(.055,c,[0,0,0],S,300,10);q.scale.set(1.2,.4,1);const back=i%5<3;conf.push({q,x:rr(-3.3,3.3),z:back?rr(-1.9,-1.6):rr(2.8,4.2),v:rr(1.5,2.6),y:rr(6.5,12),w:rr(0,6)})}};
const confAt=t=>conf.forEach(c=>{const y=c.y-c.v*t;c.q.position.set(c.x+.18*Math.sin(t*3+c.w),Math.max(c.z<0?-9:.05,y),c.z);c.q.rotation.set(y>.05?t*4+c.w:0,0,y>.05?Math.sin(t*5+c.w):0);c.q.visible=c.z<0?y>2.8:true});
const firework=(t)=>poms.forEach((g,i)=>{const T0=[0,.5,1.0][i],x=t-T0;if(x<0){g.visible=false;return}g.visible=true;const c=x%1.5,u=pr(c,0,.35);g.scale.setScalar((.15+.95*back(u))*(c>1.25?lp(1,.1,pr(c,1.25,.25)):1));g.rotation.z=Math.floor(x/1.5)*.4+c*.12});
const SHOTS=[
{d:3,m:'JANUARY',t:['Remember your first','customer of 2026?'],sky:'#cfdde2',env:'jan',lamp:4,make(){const a=peg({...HERO,p:[-.35,.1,1.45],r:1.05,phone:1,aR:[-2.25,0,-.05],look:[-.08,-.25,0]}),o=peg({...OWN,p:oP,r:-.3,look:[0,-.25,.06]});return(t,k)=>{const u=pr(t,.0,1.25);hop(a,[-4.0,.1,1.9],u,4,.42);a.R.rotation.x=lp(-.4,-2.25,back(pr(t,1.25,.3)))-(t>1.6&&t<1.8?.12:0);a.h.rotation.y+=t>2.2?.35*sm(pr(t,2.2,.3)):0;blink(a,t,.9,2.6);blink(o,t,.5,2.2);
 o.h.rotation.y=lp(-.75,-.25,sm(pr(t,.6,.7)));o.L.rotation.z=lp(o.b.L.z,-2.5,sm(pr(t,1.9,.25)))+(t>2.1?.22*Math.sin(t*11):0);o.position.y+=t>1.75?Math.abs(Math.sin((t-1.75)*6))*.09*(1-pr(t,1.75,1.1)):0;
 cat.h.rotation.y=lp(-.9,.35,sm(pr(t,.2,1.1)));tapRings(t-1.65);setHoop(t<1.83?0:10,t<1.83?1:lp(1.35,1,pr(t,1.83,.35)));setYarn([...TH.jan].reverse(),{u:sm(pr(t,1.8,.75))})}}},
{d:2,m:'MARCH',t:['You knew the order','by heart.'],sky:'#a8d6ea',env:'mar',lamp:0,make(){const a=peg({...HERO,scarf:0,p:seat,r:.35,look:[-.05,.3,.08],aR:[-1.3,0,-.1],cup:1}),o=peg({...OWN,p:oP,r:-.55,aL:[-.2,0,-2.5],look:[0,-.3,-.08]});cupOn(S,[-1.0,1.41,1.15]);return(t,k)=>{const sip=sm(pr(t,.45,.3))*(1-sm(pr(t,1.15,.3)));a.R.rotation.x=lp(-1.3,-2.15,sip);a.R.rotation.z=lp(-.1,-.35,sip);a.h.rotation.x=lp(-.05,-.2,sip);if(sip>.8)a.eyes.forEach(e=>e.scale.y=.2);a.position.y+=t>1.4?Math.abs(Math.sin((t-1.4)*9))*.07:0;
 o.L.rotation.z=-2.5+.28*Math.sin(t*10);o.position.y+=Math.abs(Math.sin(t*5))*.05;blink(o,t,1.2);petals.forEach((q,i)=>{const b=q.b0??=q.position.clone();q.position.set(b.x+.25*Math.sin(t*2+i),3+((b.y-3-t*.9+30)%2.9),b.z)});cat.h.rotation.y=-.6;
 const n=t<.5?28:t<1?46:64,l=t<.5?0:t<1?.5:1;setHoop(n,lp(1.25,1,pr(t,l,.3)));const w=.05*Math.sin(t*4);setYarn(TH.seat.map((p,i)=>i>2&&i<9?[p[0],p[1]+w,p[2]]:p))}}},
{d:2.5,m:'JULY',t:['Then the seat','stayed empty.'],sky:'#74839b',env:'jul',lamp:14,dim:.62,make(){const o=peg({...OWN,sad:1,p:[1.9,.95,-.95],r:-.75,look:[.12,-.35,.05]});cupOn(S,[-1.85,1.41,1.05]);return(t,k)=>{beads.forEach(([d,y])=>{d.position.y=2.9+((y-2.9-t*2.6+40)%3.25)});const f=pr(t,.25,.75),g=f*f;const P=TH.seat.map((p,i)=>{const q=TH.floor[i];const lag=cl(g*1.5-i*.05);return[lp(p[0],q[0],lag),Math.max(.14,lp(p[1],q[1],lag)),lp(p[2],q[2],lag)]});setYarn(P);setHoop(96);
 o.h.rotation.x=lp(-.05,.2,sm(pr(t,.8,.6)));o.h.rotation.y=lp(.35,-.35,sm(pr(t,.15,.4)));blink(o,t,1.6);
 const j=pr(t,1.1,.45),s=[catB.p.x,catB.p.y,catB.p.z],e=[-2.3,.88,-.15];cat.position.set(lp(s[0],e[0],j),lp(s[1],e[1],j)+Math.sin(j*PI)*.9,lp(s[2],e[2],j>0?Math.min(1,j*1.6):0));cat.scale.setScalar(lp(1,1.25,j));cat.h.rotation.y=j<1?-.6:lp(-.6,.5,sm(pr(t,1.65,.3)));cat.h.rotation.x=j>=1?.12:0}},cam0:0,push:1},
{d:2.5,m:'AUGUST',t:['You noticed.','You sent a coffee.'],sky:'#9fb4c6',env:'jul',lamp:14,dim:.8,fl:.055,cam:[[[.95,4.7,18],[1.3,3.4,0]],[[.95,4.6,16.3],[1.3,3.4,0]]],make(){stand.visible=false;const o=peg({...OWN,p:[1.3,1.25,-.75],r:-.05,s:1.8,look:[.16,-.05,.06]});
  const g=G(S,[1.3,1.72,1.0]);g.rotation.x=-.2;box(2.6,1.68,.12,.12,C.navy,[0,.35,0],g,900);box(2.36,1.44,.06,.08,C.white,[0,.35,.12],g,0);for(const s of[-1,1]){const b=ball(.2,sk[2],[s*1.3,.15,.08],g);b.scale.y=1.25}
  const scr=(sent)=>decal(2.2,1.32,embro(1760,1056,x=>{x.fillStyle=C.must;x.beginPath();x.arc(210,250,120,0,7);x.fill();x.fillStyle='#3a2420';x.beginPath();x.arc(210,205,95,PI,0);x.fill();x.beginPath();x.arc(210,120,42,0,7);x.fill();x.fillStyle=C.navy;x.font='800 128px P';x.fillText('Window seat',390,235);x.fillStyle=C.rose;x.font='700 96px P';x.fillText('Not seen for 23 days',390,365)}),[0,.35,.16],g);scr();
  const bt=[['Send a free coffee',C.violet],['Coffee sent',C.teal]].map(([w,c])=>decal(1.95,.412,embro(1560,330,x=>{x.fillStyle=c;x.beginPath();x.roundRect(0,0,1560,330,110);x.fill();x.fillStyle='#fff8ea';x.font='800 138px P';x.textAlign='center';x.fillText(w,780,215)}),[0,.106,.175],g));
  const fly=G(S);{cyl(.3,.21,.46,C.rose,[0,0,0],fly);cyl(.33,.33,.08,C.white,[0,.26,0],fly);cyl(.27,.25,.2,C.white,[0,-.02,.0],fly).scale.set(1.12,1,1.12)}
  return(t,k)=>{beads.forEach(([d,y])=>{d.position.y=2.9+((y-2.9-t*2.6+40)%3.25)});const up=back(pr(t,-.14,.45));g.position.y=lp(-.5,1.72,up);const pressed=t>=1.15&&t<1.33,sent=t>=1.25;bt[0].visible=!sent;bt[1].visible=sent;const q=pressed?.92:sent?lp(1.1,1,pr(t,1.33,.25)):1+.025*Math.sin(t*9);bt.forEach(b=>b.scale.setScalar(q));
   o.h.rotation.x=lp(.24,-.02,sm(pr(t,1.3,.35)));o.h.rotation.y=lp(-.05,-.4,sm(pr(t,1.45,.35)));o.position.y+=t>1.3?Math.abs(Math.sin((t-1.3)*7))*.07:0;blink(o,t,.7,2.1);
   const v=pr(t,1.33,1.0);fly.visible=v>0&&v<1;const e=sm(v);fly.position.set(lp(1.3,-1.6,e),lp(2.3,3.7,e)+Math.sin(v*PI)*.75,lp(1.7,-1.5,e));fly.rotation.set(0,v*5,.35*Math.sin(v*8));fly.scale.setScalar(back(pr(t,1.33,.25))*(v>.85?lp(1,.2,pr(v,.85,.15)):1.15));
   cat.h.rotation.y=lp(.5,-.7,sm(pr(t,1.7,.4)));setHoop(96,.001);setYarn([[2.2,4.2,-2.3],[2.9,3.6,-1.6],[3.0,2.7,-.2],[2.95,2.1+(g.position.y-1.72)*.6,.9],[2.75,1.9+g.position.y-1.72,1.35],[2.62,1.92+g.position.y-1.72,1.4]])}}},
{d:2,m:'OCTOBER',t:['They came back.','With a friend.'],sky:'#ffc58a',env:'oct',lamp:8,make(){const a=peg({...HERO,scarf:0,p:seat,r:.45,look:[-.05,.35,.08],aR:[-.3,0,.3]}),b=peg({c:C.teal,skin:sk[4],hair:'#17100e',long:1,p:seat2,r:-.35,look:[0,-.35,-.08],aL:[-.2,0,-2.4]}),o=peg({...OWN,p:[2.15,.95,-.95],r:-.5,look:[0,-.3,.05],aR:[-.2,0,2.5]});cupOn(S,[-1.0,1.41,1.15]);cupOn(S,[-1.95,1.41,1.05]);return(t,k)=>{hop(a,[-4.6,.75,-.1],pr(t,-.05,.5),2,.5);hop(b,[-4.9,.75,-.35],pr(t,.3,.7),3,.55);a.visible=true;b.visible=t>=.3;if(t<.95)b.h.rotation.y=.4;
  a.L.rotation.z=t>.9?-2.3+.3*Math.sin(t*12):a.b.L.z;b.L.rotation.z=-2.3+.3*Math.sin(t*11+1);o.R.rotation.z=2.5+.3*Math.sin(t*10);o.position.y+=Math.abs(Math.sin(t*6))*.13;blink(a,t,1.5);blink(b,t,1.3);blink(o,t,.8);kites.forEach(([g,x,y,r],i)=>{g.position.set(x+.15*Math.sin(t*2+i*2),y+.1*Math.cos(t*2.6+i),-4);g.rotation.z=r+.2*Math.sin(t*3+i)});cat.h.rotation.y=-.4;
  setHoop(t<1.0?96:126,t<1?1:lp(1.35,1,pr(t,1,.35)));setYarn(TH.seat.map((p,i)=>i>3&&i<9?[p[0],p[1]-.05+.05*Math.sin(t*5),p[2]+.15]:p),{u:sm(pr(t,.42,.55))})}}},
{d:3,m:'MIDNIGHT',t:['The first points','of 2027.'],sky:'#1f2a5c',env:'dec',lamp:20,dim:.55,night:1,fl:.055,cam:[[[-.2,4.4,13.3],[-.05,3.9,0]],[[-.2,4.4,12.7],[-.05,3.9,0]]],make(){cat.visible=false;setHoop(126,.001);const a=G(S,[-.02,3.12,3.0]);a.scale.setScalar(.86);a.rotation.set(-.06,-.1,.03);box(2.05,3.7,.24,.26,C.navy,[0,0,0],a,1100);box(1.82,3.46,.1,.2,'#cdb6f3',[0,0,.16],a,0);stitches(rectP(0,0,1.95,3.6,.13,.0),C.must,a,.13,.012,true);
  const clk=[['11:59','Thursday, 31 December'],['12:00','Friday, 1 January']].map(([h,d])=>decal(1.7,1.5,embro(1088,960,x=>{x.textAlign='center';x.fillStyle=C.navy;x.font='800 330px P';x.fillText(h,544,560);x.font='600 82px P';x.fillText(d,544,215)}),[0,.92,.22],a));
  const n=G(a,[0,-.32,0]);box(1.72,1.02,.09,.13,C.white,[0,0,.25],n,0);stitches(rectP(0,0,1.72,1.02,.3,.05),C.violet,n,.1,.011,true);decal(1.56,.86,embro(1560,860,x=>{x.fillStyle=C.violet;x.font='800 218px P';x.fillText('+24 points',70,235);x.fillStyle=C.navy;x.font='700 124px P';x.fillText('at Bean Theory',70,400);x.font='600 112px P';x.fillText("You're at 150. Your",70,600);x.fillText('coffee is on us.',70,740)}),[0,0,.305],n);
  for(const[p,r]of[[[-1.0,-1.12,.12],1.35],[[-1.02,-1.46,.1],1.4],[[1.02,-1.0,.14],-.45]]){const m=mesh(new T.CapsuleGeometry(.15,.34,10,20),sk[1],p,a);m.rotation.z=r}ball(.75,sk[1],[.25,-1.7,-.75],a);
  return(t,k)=>{a.position.y=lp(1.2,3.12,back(pr(t,-.08,.4)));a.rotation.z=.03+.012*Math.sin(t*2.4)+h1(k)*.004+(t>.95&&t<1.3?.02*Math.sin(t*50):0);const z=t>=.5;clk[0].visible=!z;clk[1].visible=z;clk[1].scale.setScalar(z?lp(1.14,1,pr(t,.5,.3)):1);const v=back(pr(t,.92,.33));n.visible=t>=.92;n.scale.setScalar(lp(.55,1,v));n.position.y=lp(-.75,-.32,v);firework(t-.5)}}},
{d:5,m:'1 JANUARY',t:["Here's to everyone",'who comes back.'],sky:'#1f2a5c',env:'dec',lamp:15,dim:.55,night:1,end:2.5,make(){const L=[peg({...HERO,scarf:0,p:seat,r:.35,hat:C.teal,aL:[0,0,-2.5],aR:[-1.3,0,-.1],cup:1}),peg({c:C.teal,skin:sk[4],hair:'#17100e',long:1,p:seat2,r:-.2,hat:C.rose,tilt:-.14,aR:[0,0,2.5]}),peg({...OWN,p:[2.1,.95,-.95],r:-.25,hat:C.must,aL:[0,0,-2.5],aR:[0,0,2.5]}),peg({c:C.rose,skin:sk[0],turban:C.navy,p:[.3,-.1,1.9],r:-.1,s:1.45,aL:[0,0,-2.5],aR:[0,0,2.5]}),peg({c:C.terra,skin:sk[3],hair:'#4b2b1c',p:[2.1,0,2.0],r:-.3,s:1.2,hat:C.must,aL:[0,0,-2.5],aR:[0,0,2.5]})];cupOn(S,[-1.0,1.41,1.15]);mkConf();
  const D={2:[[-.3,.42],[-.05,.75],[.3,.45],[.05,0],[-.33,-.6],[-.1,-.62],[.36,-.58]],0:[[0,.7],[-.33,.05],[0,-.62],[.33,.05],[.06,.72]],7:[[-.33,.66],[0,.62],[.33,.66],[.12,.05],[-.06,-.66]]};const all=[[2.2,4.2,-2.25],[1.9,3.95,-2.2],[1.3,3.55,-2.1],[.55,3.6,-2.0]];const dg=[];[2,0,2,7].forEach((d,i)=>D[d].forEach(([x,y])=>dg.push([-2.55+i*.93+x*1.02,5.0+y*1.1,-2.0])));
  return(t,k)=>{L.forEach((g,i)=>{const am=t<2.5?1:.6;g.position.y+=Math.abs(Math.sin(t*2*PI*.5*2+i*1.1))*.2*am;g.rotation.z+=.05*Math.sin(t*2*PI+i*1.3);if(i!=0){g.R.rotation.z=2.5+.25*Math.sin(t*11+i)}else g.R.rotation.x=-1.6-.25*Math.sin(t*2*PI);if(i!=1)g.L.rotation.z=-2.5-.25*Math.sin(t*11+i*2);blink(g,t,.7+i*.37,2.6+i*.41)});cat.h.rotation.y=.4*Math.sin(t*3);confAt(t+.6);firework(t+1.2);setHoop(150,t<.35?lp(1.3,1,pr(t,0,.35)):1);
  if(t<1.35||!ym)setYarn([...dg,...all.reverse()].reverse().slice().reverse(),{u:Math.max(.03,sm(pr(t,-.05,1.3))),n:420,r:.08,c:'#a86cf5',d:900});all.sort((a,b)=>b[0]-a[0])}}}];
const N=+(new URLSearchParams(location.search).get('f')||0),fr=SHOTS[N];FL=fr.fl||.085;
Object.entries(env).forEach(([k,g])=>g.visible=k==fr.env);setSky(fr.sky);const upd=fr.make();const dm=fr.dim||1,KI=2.5*dm;hemi.intensity=.75*(.4+.6*dm);S.environmentIntensity=.55*(.35+.65*dm);if(fr.dim)key.color.set(fr.night?'#dcd0ff':'#dfe6f5');lampL.intensity=fr.lamp*1.6;cntL.intensity=fr.lamp;if(fr.night)wins.forEach(w=>{w.material=new T.MeshBasicMaterial({color:'#ffd27a'})});
[sky,town,...Object.values(env)].forEach(g=>g.traverse(o=>{o.receiveShadow=false}));S.updateMatrixWorld(true);
const vis=o=>{for(;o;o=o.parent)if(Object.values(env).includes(o)||o===stand)return o.visible;return true};for(const[m,c,d]of todo)if(vis(m))fuzz(m,c,(d||1300)*(fr.cam?1.5:1),FL);
const cam=new T.PerspectiveCamera(24,W/H,.1,90);const oc=document.getElementById('out').getContext('2d');
// overlay type
const patchTex=(w,h,r,col)=>cv(w,h,x=>{x.fillStyle=col;x.beginPath();x.roundRect(0,0,w,h,r);x.fill();x.globalAlpha=.28;x.globalCompositeOperation='overlay';x.clip();x.drawImage(feltC,0,0,w,w)});
const thread=(c,txt,font,col,x,y)=>{c.font=font;const w=c.measureText(txt).width+80|0,h=220;const q=cv(w,h,k=>{k.font=font;k.textAlign='center';k.fillStyle=col;k.fillText(txt,w/2,150);k.globalCompositeOperation='source-atop';for(let i=-h;i<w;i+=5){k.strokeStyle=i%10?'rgba(255,255,255,.13)':'rgba(0,0,0,.12)';k.lineWidth=2;k.beginPath();k.moveTo(i,h);k.lineTo(i+h*.5,0);k.stroke()}});c.save();c.shadowColor='rgba(50,20,20,.35)';c.shadowBlur=5;c.shadowOffsetY=4;c.drawImage(q,x-w/2,y-150);c.restore()};
const dash=(c,x,y,w,h,r,col,lw=5)=>{c.save();c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';c.setLineDash([16,14]);c.beginPath();c.roundRect(x,y,w,h,r);c.stroke();c.restore()};
const put=(c,q,x,y,b=26)=>{c.save();c.shadowColor='rgba(50,20,20,.45)';c.shadowBlur=b;c.shadowOffsetY=b*.5;c.drawImage(q,x,y);c.restore()};
const capC=cv(W,H,c=>{const pw=940,ph=276,py=290;put(c,patchTex(pw,ph,44,'#fdf3df'),70,py);dash(c,88,py+18,pw-36,ph-36,30,C.rose);fr.t.forEach((l,i)=>thread(c,l,'700 80px P',i?C.violet:C.navy,540,py+122+i*98));c.font='700 40px P';const mw=c.measureText(fr.m).width+76;put(c,patchTex(mw|0,74,24,C.must),540-mw/2,py-44,12);thread(c,fr.m,'700 40px P',C.navy,540,py+8)});
const sign=fr.end&&cv(W,H,c=>{const pw=900,ph=720,px=90,py=290;c.strokeStyle=C.violet;c.lineWidth=12;for(const x of[260,820]){c.beginPath();c.moveTo(x,-10);c.lineTo(x,py+40);c.stroke()}put(c,patchTex(pw,ph,70,'#fdf3df'),px,py,40);dash(c,px+26,py+26,pw-52,ph-52,48,C.rose,6);thread(c,'Happy','800 156px P',C.navy,540,py+205);thread(c,'New Year','800 156px P',C.violet,540,py+365);thread(c,'from','600 52px P',C.navy,540,py+462);const lw=600,lh=lw*logo.height/logo.width;c.drawImage(logo,540-lw/2,py+490,lw,lh)});
const WIDE=[[[0,7.6,27],[0,4.35,0]],[[0,7.5,26.5],[0,4.35,0]]];
window.renderAt=(k)=>{const t=k/FPS;pegs.forEach(g=>rs(g,t,k));catIdle(t,k);upd(t,k);key.intensity=KI*(1+h1(k*7.7)*.012);
 const c=fr.cam||WIDE,u=fr.cam?1-Math.pow(1-cl(t/fr.d),2.2):t/fr.d;cam.position.set(...c[0][0].map((v,i)=>lp(v,c[1][0][i],u)));const l=c[0][1].map((v,i)=>lp(v,c[1][1][i],u));if(fr.push){const p=sm(pr(t,fr.d-.3,.34));cam.position.x+=p*.5;cam.position.z-=p*4;l[0]+=p*.6;l[1]-=p*.3}cam.lookAt(...l);R.render(S,cam);
 oc.setTransform(1,0,0,1,0,0);oc.globalAlpha=1;oc.drawImage(R.domElement,0,0);const v=oc.createRadialGradient(540,1000,650,540,960,1250);v.addColorStop(0,'rgba(60,25,20,0)');v.addColorStop(1,'rgba(60,25,20,.38)');oc.fillStyle=v;oc.fillRect(0,0,W,H);
 const e=fr.end||99;const out=pr(t,e-.2,.25);if(out<1){const p=N==0?1:back(pr(t+.09,0,.33)),s=lp(.9,1,p);oc.save();oc.translate(540,430-out*800);oc.rotate((N==0?0:(1-p)*(N%2?.05:-.05))+h1(k*2.3)*.0015);oc.scale(s,s);oc.translate(-540,-430);oc.drawImage(capC,0,0);oc.restore()}
 if(t>=e-.02){const q=t-e;const y=q<.4?-1050*(1-sm(cl(q/.4+.12))):0;const w=Math.exp(-q*2.6)*.07*Math.sin(q*9);oc.save();oc.translate(540,-200);oc.rotate(w);oc.translate(-540,200+y);oc.drawImage(sign,0,0);oc.restore()}
 return document.getElementById('out').toDataURL('image/jpeg',.96)};
window.nF=Math.round(fr.d*FPS);document.title='done '+nF;
