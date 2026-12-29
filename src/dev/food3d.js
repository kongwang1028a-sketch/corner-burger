 /* ---------- 貼圖食材：Blender 精細模型烘焙成輕量模型，分省效能與高畫質 ---------- */
 const FD={},fdMt={};let fdOk=false,fdTx=null,fdQ='';
 {const bin=(s,C)=>{const a=atob(s),u=new Uint8Array(a.length);for(let i=0;i<a.length;i++)u[i]=a.charCodeAt(i);return new C(u.buffer)};for(const k in FDD.m){const d=FDD.m[k];FD[k]={fd:1,p:Float32Array.from(bin(d.p,Int16Array),v=>v/20000),n:Float32Array.from(bin(d.n,Int8Array),v=>v/127),u:Float32Array.from(bin(d.u,Uint16Array),v=>v/65535),i:bin(d.i,Uint16Array)}}}
 // 高畫質用的攝影棚反光
 const fdEnv=()=>{const c=document.createElement('canvas');c.width=256;c.height=128;const g=c.getContext('2d'),l=g.createLinearGradient(0,0,0,128);[[0,'#fffaf0'],[.32,'#e8dccb'],[.5,'#b9a893'],[.56,'#8a7460'],[1,'#5d4a3c']].forEach(([a,b])=>l.addColorStop(a,b));g.fillStyle=l;g.fillRect(0,0,256,128);g.fillStyle='#fff';g.filter='blur(3px)';for(const[x,y,w,h]of[[20,16,54,22],[112,10,46,18],[190,22,40,26]])g.fillRect(x,y,w,h);const t=new T.CanvasTexture(c);t.mapping=T.EquirectangularReflectionMapping;t.colorSpace=T.SRGBColorSpace;return t};
 const fdMk=(ck)=>{const x=fdTx,hi=fdQ=='hi',o={map:ck?x[0]:ck===0?x[1]:x[0],vertexColors:true,side:T.DoubleSide};const m=hi?new T.MeshStandardMaterial({...o,normalMap:x[2],roughnessMap:x[3],aoMap:x[3],aoMapIntensity:1,roughness:1,metalness:0,envMap:x.env,envMapIntensity:.85,normalScale:new T.Vector2(1.7,1.7)}):new T.MeshLambertMaterial(o);return m};
 // 正在煮的：生 → 熟 → 焦，上下兩面分開算
 const fdCook=()=>{const m=fdMk(1),u=m.userData.u={uD:{value:new T.Vector2(0,0)},mapR:{value:fdTx[1]}};m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader='varying float vFy;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvFy=position.y;');s.fragmentShader='uniform vec2 uD;uniform sampler2D mapR;varying float vFy;\n'+s.fragmentShader.replace('#include <map_fragment>','float dn_=mix(uD.x,uD.y,smoothstep(-.025,.025,vFy));vec3 fk_=mix(texture2D(mapR,vMapUv).rgb,texture2D(map,vMapUv).rgb,smoothstep(.05,1.,dn_));fk_*=mix(vec3(1.),vec3(.5,.38,.3),clamp(dn_-1.1,0.,1.));fk_=mix(fk_,vec3(.012,.008,.006),clamp((dn_-2.1)/.9,0.,.9));diffuseColor.rgb*=fk_;')};m.customProgramCacheKey=()=>'fdck'+fdQ;m.dn=(a,b)=>u.uD.value.set(a,b);return m};
 const fdGeo=l=>{let n=0,k=0;for(const q of l){n+=q[0].p.length;k+=q[0].i.length}const P_=new Float32Array(n),N=new Float32Array(n),C=new Float32Array(n),U=new Float32Array(n/3*2),I=n/3>65535?new Uint32Array(k):new Uint16Array(k),v=new T.Vector3,nm=new T.Matrix3;let o=0,j=0;
  for(const[g,c,m,,st]of l){const b=o/3;nm.getNormalMatrix(m);for(let i=0;i<g.p.length;i+=3,o+=3){const x=g.p[i],z=g.p[i+2],ny=g.n[i+1];v.set(x,g.p[i+1],z).applyMatrix4(m).toArray(P_,o);v.set(g.n[i],ny,g.n[i+2]).applyMatrix3(nm).normalize().toArray(N,o);let s=1;if(st){const r=Math.hypot(x,z)/g.r,a=Math.abs(ny);s=1-.62*cl((a-.25)*2,0,1)*(1-cl((r-.7)/.3,0,1));if(st>=2&&(ny>0)!=(st==3))s=1}C[o]=c.r*s;C[o+1]=c.g*s;C[o+2]=c.b*s;U[o/3*2]=g.u[i/3*2];U[o/3*2+1]=g.u[i/3*2+1]}for(const i of g.i)I[j++]=b+i}
  const r=new T.BufferGeometry;for(const[a,d,s]of[['position',P_,3],['normal',N,3],['color',C,3],['uv',U,2]])r.setAttribute(a,new T.BufferAttribute(d,s));r.setIndex(new T.BufferAttribute(I,1));return r};
 for(const k in FD){let r=0;const p=FD[k].p;for(let i=0;i<p.length;i+=3)r=Math.max(r,Math.hypot(p[i],p[i+2]));FD[k].r=r}
 const fdMesh=(l,m)=>{const q=new T.Mesh(fdGeo(l),m);q.castShadow=q.receiveShadow=true;return q};
 // 把 B 裡的貼圖零件掛到主模型底下
 const fdAdd=(b,m)=>{for(const w of[1,0]){const l=b.p.filter(q=>q[0].fd&&q[3]===w);if(l.length)m.add(fdMesh(l,fdMt[w]))}return m};
 const fdP=(b,k,c,x,y,z,s=1,ry=0,raw=0,rx=0,sy=s)=>{b.p.push([FD[k],new T.Color(c),new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,0,'YXZ')),new T.Vector3(s,sy,s)),raw?0:1,b.st?(k=='bunT'?2:k=='fry'||k=='nug'?0:b.st):0]);return b};
 const FSC={ketchup:'#d3200f',mayo:'#fff0c4',teri:'#4a1d08',peanut:'#c98a3c',cran:'#a80f28'};
 // 漢堡裡的一層
 function fdL(l,b,x,y,z,i=0){if(FSC[l]){fdP(b,'sauce',FSC[l],x,y,z,1.06,i*1.3);if(l=='cran')for(let k=0;k<9;k++)b.a('sphS',k%3?'#c4203c':'#8c0f24',x+Math.cos(k*2.4)*.13*Math.sqrt(k+.5),y+.05,z+Math.sin(k*2.4)*.13*Math.sqrt(k+.5),.065,.055,.065);return 1}
  if(l=='tomato'){for(const[a,e,v]of[[-.2,.12,0],[.22,.08,.012],[0,-.22,.022]])fdP(b,l,'#fff',x+a,y+v,z+e,1,a*9+i,0,v?.03:0);return 1}
  if(l=='pickle'){for(const[a,e,v]of[[-.21,.14,0],[.22,.11,.012],[0,-.22,.02]])fdP(b,l,'#fff',x+a,y+v,z+e,1,a*7+i,0,v?.04:0);return 1}
  if(l=='onion'){fdP(b,l,'#fff',x-.14,y,z+.08,1,i);fdP(b,l,'#fff',x+.17,y+.012,z-.09,.86,i+2);return 1}
  if(!FD[l])return 0;fdP(b,l,'#fff',x,y,z,1,l=='cheese'?.6+i*.35:l=='lettuce'?i*1.7+.5:l=='fishf'?.1*i:l=='bacon'?.08*i:i*1.1);return 1}
 // 還沒煮的
 function fdR(k,b,x,y,z,s,i){if(k=='bun'){fdP(b,'bunB','#fff',x,y,z,.64*s,i);fdP(b,'bunT','#fff',x,y+.15*s,z,.64*s,i*2);return 1}
  if(k=='potato'){for(let j=0;j<8;j++)fdP(b,'fry','#fff',x+((j*5%7)*.085-.25)*s,y+(j%3)*.055*s,z+((j*3%5)*.05-.1)*s,s,(j%5-2)*.16+i,1);return 1}
  if(k=='nug'){for(let j=0;j<3;j++)fdP(b,'nug','#fff',x+[-.15,.15,.02][j]*s,y,z+[.08,.06,-.13][j]*s,s,j*2+i,1);return 1}
  if(!/^(beef|boar|bacon|chicken|fishf)$/.test(k))return 0;fdP(b,k,'#fff',x,y,z,(k=='bacon'?.66:.64)*s,k=='bacon'||k=='fishf'?0:i*1.3,1);return 1}
 function fdF(k,x,z,b){if(k=='fries'){b.a('box','#c8281f',x,.2,z,.34,.36,.2).a('box','#fff',x,.22,z+.101,.16,.13,.004);for(let i=0;i<10;i++)fdP(b,'fry','#fff',x-.125+(i%5)*.062,.36+(i*7%4)*.03,z-.045+(i>4)*.09,.8,i,0,P/2+(i%3-1)*.13);return 1}if(k=='nugget'){for(let i=0;i<4;i++)fdP(b,'nug','#fff',x+(i%2)*.24-.12,.05,z+(i>1)*.22-.1,.95,i*2);return 1}return 0}
 function fdPatty(s){const g=new T.Group,bc=s.k=='bacon',h=bc?.07:.13*(s.th||1),r=bc?.64:.62/Math.sqrt(s.th||1),m=fdCook(),q=FD[s.k],H=bc?.07:.155,b=new B;b.p.push([q,new T.Color('#fff'),new T.Matrix4().makeScale(r,h/H,r).setPosition(0,-h/2,0),1,0]);g.add(fdMesh(b.p,m));g.h=h;g.dn=d=>m.dn(d[0],d[1]);g.sd=[];return g}
 const fdBask=(r,s,por)=>{const b=new B,n=Math.max(1,s.n>2?3:s.n);for(let i=0;i<n;i++)rawB(r,b,0,.03+i*.07,(i-(s.n>2?1:(s.n-1)/2))*.24,por?.72:.9,i);return b};
 // 載入與切換
 const fdImg=u=>new Promise((y,n)=>{const i=new Image;i.onload=()=>{const t=new T.Texture(i);t.anisotropy=4;t.needsUpdate=true;y(t)};i.onerror=n;i.src=u});
 let fdN=0;function gfxSet(q0){const n=++fdN;return Promise.all(FDD.t[q0].map(fdImg)).then(x=>{if(n!=fdN)return x.forEach(t=>t.dispose());x[0].colorSpace=x[1].colorSpace=T.SRGBColorSpace;const old=fdTx;x.env=q0=='hi'?fdEnv():null;fdTx=x;fdQ=q0;for(const w of[0,1])fdMt[w]=fdMk(w);fdOk=true;for(const k in thc)delete thc[k];mk3='';sz='';if(q){q=0;rd.setPixelRatio(PR);sun&&(sun.castShadow=true)}fr=slow=0;if(old)setTimeout(()=>{old.forEach(t=>t.dispose());old.env?.dispose()},400)}).catch(()=>{})}
