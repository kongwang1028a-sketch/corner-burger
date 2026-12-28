const P=Math.PI,W=420,H=560;let g,LN='#4a2a20';
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mix=(a,b,t)=>{a=hx(a);b=hx(b);return'#'+a.map((v,i)=>Math.round(v+(b[i]-v)*t).toString(16).padStart(2,'0')).join('')},dk=(c,t=.2)=>mix(c,'#7a4a5a',t),lt=(c,t=.4)=>mix(c,'#ffffff',t),rn=(i,j)=>{const v=Math.sin(i*127.1+j*311.7)*43758.5453;return v-Math.floor(v)};
const pth=f=>{const p=new Path2D;f(p);return p},el=(x,y,a,b=a,r=0)=>pth(p=>p.ellipse(x,y,a,b,r,0,P*2)),poly=(...q)=>pth(p=>{q.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));p.closePath()}),rr=(x,y,w,h,r)=>pth(p=>p.roundRect(x,y,w,h,r));
const F=(p,c)=>{g.fillStyle=c;g.fill(p)},L=(c,w,f)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();f(g);g.stroke()};
const fs=(p,c,sh,lw=4)=>{g.fillStyle=c;g.fill(p);if(sh){g.save();g.clip(p);sh();g.restore()}if(lw){g.strokeStyle=LN;g.lineWidth=lw;g.lineJoin=g.lineCap='round';g.stroke(p)}};
const at=(x,y,r,f,s=1,s2=s)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s2);f();g.restore()};
const star=(x,y,r,c,lw=2.5)=>{const p=poly(...[...Array(10)].map((_,i)=>{const a=-P/2+i*P/5,q=i%2?r*.52:r;return[x+Math.cos(a)*q,y+Math.sin(a)*q]}));lw?fs(p,c,0,lw):F(p,c)};
const spk=(x,y,r,c='#fff')=>F(pth(p=>{p.moveTo(x,y-r);for(const[a,b]of[[r,0],[0,r],[-r,0],[0,-r]])p.quadraticCurveTo(x,y,x+a,y+b)}),c);
const heart=(x,y,r,c,lw=3)=>fs(pth(p=>{p.moveTo(x,y+r*.95);p.bezierCurveTo(x-r*1.7,y-r*.1,x-r*.8,y-r*1.2,x,y-r*.35);p.bezierCurveTo(x+r*.8,y-r*1.2,x+r*1.7,y-r*.1,x,y+r*.95)}),c,()=>F(el(x-r*.5,y-r*.35,r*.25,r*.16,-.6),'#fffb'),lw);
const flower=(x,y,r,c)=>{for(let i=0;i<5;i++){const a=i/5*P*2-P/2;fs(el(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.6,r*.5),c,0,2)}fs(el(x,y,r*.34),'#ffd65a',0,2)};
const fluff=(x,y,a,b,n,k=.16,o=0)=>pth(p=>{for(let i=0;i<=n;i++){const t=o+i/n*P*2,q=[x+Math.cos(t)*a,y+Math.sin(t)*b];if(!i)p.moveTo(...q);else{const m=o+(i-.5)/n*P*2;p.quadraticCurveTo(x+Math.cos(m)*a*(1+k*2),y+Math.sin(m)*b*(1+k*2),...q)}}p.closePath()});
const cloud=(x,y,s,c)=>{g.fillStyle=c;for(const[a,b,r]of[[0,0,26],[28,-12,33],[62,0,27],[88,8,18],[-22,8,18]]){g.beginPath();g.arc(x+a*s,y+b*s,r*s,0,7);g.fill()}};
const paw=(x,y,s,c,r=0)=>at(x,y,r,()=>{F(el(0,6,12,10),c);for(const[a,b]of[[-14,-5],[-5,-13],[6,-13],[15,-5]])F(el(a,b,5,6.5),c)},s);

const curve=(c,w,...q)=>L(c,w,p=>{p.moveTo(q[0],q[1]);for(let i=2;i<q.length;i+=4)p.quadraticCurveTo(q[i],q[i+1],q[i+2],q[i+3])});
const glow=(x,y,r,c,a=1)=>{if(c.length<6)c='#ffffff';const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.slice(0,7)+'00');g.save();g.globalAlpha=a;g.globalCompositeOperation='screen';g.fillStyle=q;g.fillRect(x-r,y-r,r*2,r*2);g.restore()};
const grad=(a,b,c)=>{const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,a);if(c){q.addColorStop(.5,b);q.addColorStop(1,c)}else q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,W,H)};
const B=(f)=>pth(f);
// 眼睛：dot 圓、happy 彎、sleep 閉、fire 倒八、star
const eye=(x,y,r,k='dot',c)=>{c=c||LN;if(k=='dot'){F(el(x,y,r,r*1.18),c);F(el(x-r*.32,y-r*.42,r*.36),'#fff');F(el(x+r*.34,y+r*.45,r*.17),'#fffc')}if(k=='happy')L(c,r*.55,p=>p.arc(x,y+r*.4,r,P*1.1,P*1.9));if(k=='sleep')L(c,r*.55,p=>p.arc(x,y-r*.3,r,P*.1,P*.9));if(k=='half'){F(el(x,y,r,r*1.1),c);F(el(x-r*.3,y+r*.1,r*.3),'#fff')}};
const eyes=(x,y,d,r,k,c)=>{eye(x-d,y,r,k,c);eye(x+d,y,r,k,c)};
const cheek=(x,y,d,r=11,c='#ff7a8a88')=>{for(const q of[-1,1])F(el(x+q*d,y,r,r*.62),c)};
const smile=(x,y,w,o,c='#a83232')=>{if(o)fs(B(p=>{p.moveTo(x-w,y);p.quadraticCurveTo(x,y+4,x+w,y);p.quadraticCurveTo(x+w*.8,y+w*1.35,x,y+w*1.35);p.quadraticCurveTo(x-w*.8,y+w*1.35,x-w,y);p.closePath()}),c,()=>F(el(x,y+w*1.25,w*.6,w*.45),'#ff8f8f'),3.4);else L(LN,4.4,p=>{p.moveTo(x-w,y);p.quadraticCurveTo(x,y+w*.9,x+w,y)})};
const limb=(c,w,...q)=>{for(const[k,v]of[[LN,w+8],[c,w]])curve(k,v,...q)};
const sticker=(f,c='#fff',w=8)=>{const b=g,fig=document.createElement('canvas');fig.width=W;fig.height=H;g=fig.getContext('2d');f();g=b;const s=document.createElement('canvas');s.width=W;s.height=H;const q=s.getContext('2d');q.drawImage(fig,0,0);q.globalCompositeOperation='source-in';q.fillStyle=c;q.fillRect(0,0,W,H);for(let k=0;k<24;k++)g.drawImage(s,Math.cos(k*P/12)*w,Math.sin(k*P/12)*w);g.drawImage(fig,0,0)};
const shade=(x,y,a,b,c='#0002',r=0)=>F(el(x,y,a,b,r),c);
const hillD=(y,a,c,o=0)=>{g.fillStyle=c;g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=8)g.lineTo(x,y-Math.sin(x/50+o)*a-Math.sin(x/17)*3);g.lineTo(W,H);g.fill()};
const tie=(x,y,c,s=1)=>at(x,y,0,()=>{fs(poly([-11,0],[11,0],[7,16],[-7,16]),c);fs(poly([-7,16],[7,16],[17,70],[0,88],[-17,70]),c,()=>{for(let i=0;i<4;i++)L('#fff8',5,p=>{p.moveTo(-20,34+i*18);p.lineTo(20,22+i*18)})})},s);
