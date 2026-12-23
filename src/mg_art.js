/* ---------- 《微光詠唱》卡面：2D 角色繪圖 ---------- */
const mgArt=(()=>{const cache={},P=Math.PI,W=420,H=560;let g,LN='#5a2a4c';
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mix=(a,b,t)=>{a=hx(a);b=hx(b);return'#'+a.map((v,i)=>Math.round(v+(b[i]-v)*t).toString(16).padStart(2,'0')).join('')},dk=(c,t=.26)=>mix(c,'#4a2a78',t),lt=(c,t=.4)=>mix(c,'#ffffff',t);
const rn=(i,j)=>{const v=Math.sin(i*127.1+j*311.7)*43758.5453;return v-Math.floor(v)};
const pth=f=>{const p=new Path2D;f(p);return p};
// 填色＋賽璐珞陰影＋描線
const fs=(p,c,sh,lw=2.4,ln=LN)=>{g.fillStyle=c;g.fill(p);if(sh){g.save();g.clip(p);sh();g.restore()}if(lw){g.strokeStyle=ln;g.lineWidth=lw;g.lineJoin=g.lineCap='round';g.stroke(p)}};
const el=(x,y,a,b=a,r=0)=>pth(p=>p.ellipse(x,y,a,b,r,0,P*2)),poly=(...q)=>pth(p=>{q.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));p.closePath()});
const F=(p,c)=>{g.fillStyle=c;g.fill(p)},L=(c,w,f)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();f(g);g.stroke()};
const at=(x,y,r,f,s=1)=>{g.save();g.translate(x,y);g.rotate(r);if(s!=1)g.scale(s,s);f();g.restore()};
const bz=(a,b,c,d,t)=>{const u=1-t;return[0,1].map(i=>u*u*u*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t*t*t*d[i])};
// 一束頭髮／緞帶：沿曲線，w0 → wm → w1
const strand=(a,b,c,d,w0,wm,w1=0,n=18)=>{const A=[],B=[];for(let i=0;i<=n;i++){const t=i/n,q=bz(a,b,c,d,t),r=bz(a,b,c,d,Math.min(1,t+.01)),s=bz(a,b,c,d,Math.max(0,t-.01)),dx=r[0]-s[0],dy=r[1]-s[1],l=Math.hypot(dx,dy)||1,e=t<.5?w0+(wm-w0)*Math.sin(t*P):wm+(w1-wm)*(1-Math.cos((t-.5)*P));A.push([q[0]-dy/l*e,q[1]+dx/l*e]);B.unshift([q[0]+dy/l*e,q[1]-dx/l*e])}return poly(...A,...B)};
const lock=(c,a,b,d,e,w0,wm,w1=0)=>{fs(strand(a,b,d,e,w0,wm,w1),c,()=>{F(strand([a[0]+wm*.75,a[1]],[b[0]+wm*.75,b[1]],[d[0]+wm*.75,d[1]],e,w0,wm*.8,0),dk(c,.2));L(lt(c,.45),2.2,g=>{const q=bz(a,b,d,e,.25),r=bz(a,b,d,e,.62),m=bz(a,b,d,e,.43);g.moveTo(q[0]-wm*.45,q[1]);g.quadraticCurveTo(m[0]-wm*.5,m[1],r[0]-wm*.35,r[1])})})};
const star=(x,y,r,c,n=5,k=.46,rot=-P/2,lw=2,rd)=>{const p=poly(...[...Array(n*2)].map((_,i)=>{const a=rot+i*P/n,q=i%2?r*k:r;return[x+Math.cos(a)*q,y+Math.sin(a)*q]}));if(lw){g.save();g.lineJoin='round';fs(p,c,()=>F(el(x+r*.4,y+r*.45,r*.7),dk(c,.16)),lw);g.restore()}else F(p,c)};
const spk=(x,y,r,c='#fff',a=1)=>{g.save();g.globalAlpha*=a;F(pth(p=>{p.moveTo(x,y-r);p.quadraticCurveTo(x,y,x+r,y);p.quadraticCurveTo(x,y,x,y+r);p.quadraticCurveTo(x,y,x-r,y);p.quadraticCurveTo(x,y,x,y-r)}),c);g.restore()};
const heart=(x,y,r,c,lw=2)=>fs(pth(p=>{p.moveTo(x,y+r*.95);p.bezierCurveTo(x-r*1.7,y-r*.1,x-r*.8,y-r*1.2,x,y-r*.35);p.bezierCurveTo(x+r*.8,y-r*1.2,x+r*1.7,y-r*.1,x,y+r*.95)}),c,()=>F(el(x+r*.55,y+r*.4,r*.7),dk(c,.16)),lw);
const flower=(x,y,r,c,cc='#ffe27a',n=5,lw=1.8)=>{for(let i=0;i<n;i++){const a=i/n*P*2-P/2;fs(el(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.6,r*.52,r*.4,a),c,0,lw)}fs(el(x,y,r*.32),cc,0,lw*.7)};
const bow=(x,y,s,c,r=0,tail=1)=>at(x,y,r,()=>{if(tail)for(const q of[-1,1])fs(poly([0,0],[q*13,24],[q*7,22],[q*3,28]),dk(c,.12),0,2);for(const q of[-1,1])fs(pth(p=>{p.moveTo(0,0);p.bezierCurveTo(q*8,-16,q*24,-17,q*25,-3);p.bezierCurveTo(q*26,12,q*10,12,0,0)}),c,()=>{F(el(q*20,8,14,9),dk(c,.2));L(dk(c,.4),1.4,g=>{g.moveTo(q*5,0);g.lineTo(q*15,-3)})},2);fs(el(0,0,5.5,6),lt(c,.15),0,2)},s);
const moon=(x,y,r,c,rot=0,lw=2.4)=>at(x,y,rot,()=>fs(pth(p=>{p.arc(0,0,r,P*.32,P*1.68);p.arc(r*.52,0,r*.86,P*1.6,P*.4,true);p.closePath()}),c,()=>F(el(-r*.1,r*.75,r*.95,r*.5),dk(c,.14)),lw));

/* ===== 背景 ===== */
const BG=[
()=>['#2a2560','#7a5cb8','#f3a6c8'],()=>['#aee4ff','#e6f7ff','#ffe6f0'],()=>['#1d6fa8','#3aa9cc','#a8f0e6'],()=>['#ffd3e2','#ffe9d6','#fff6d8'],()=>['#4a3a8a','#c86a9a','#ffc08a'],()=>['#7cc8ff','#c6eaff','#fff3fb'],()=>['#251a44','#4a2f7a','#9a5ab0'],()=>['#4a3260','#8a5a78','#e0a878'],()=>['#9ac8f0','#d0e8fb','#ffffff'],()=>['#223a4a','#3a6a68','#9ad0a0'],()=>['#3a1f6a','#8a3a98','#ff8ac0'],()=>['#ffd98a','#ffc0d8','#c8b0ff']];
function back(k,m,ra){const gr=g.createLinearGradient(0,0,0,H);BG[k]().forEach((c,i)=>gr.addColorStop(i/2,c));g.fillStyle=gr;g.fillRect(0,0,W,H);
 const cloud=(x,y,s,c)=>{g.fillStyle=c;for(const[a,b,r]of[[0,0,26],[28,-10,32],[60,0,26],[88,6,18],[-22,8,17]]){g.beginPath();g.arc(x+a*s,y+b*s,r*s,0,7);g.fill()}g.fillRect(x-22*s,y+4*s,112*s,20*s)};
 const stars=(n,h=H)=>{for(let i=0;i<n;i++)i%6?F(el(rn(i,1)*W,rn(i,2)*h,.8+1.7*rn(i,3)),'#fff'):spk(rn(i,1)*W,rn(i,2)*h,5+7*rn(i,4),'#fff7d0')};
 if(k==0){stars(90,H*.8);F(el(318,112,62),'#fff3c4');F(el(300,98,11),'#f3dfa0');F(el(336,130,16),'#f3dfa0');cloud(-10,520,2,'#fff6');cloud(250,540,2,'#fff8')}
 if(k==1){cloud(20,110,1.1,'#fff');cloud(290,70,1.3,'#fff');for(let j=0;j<2;j++){g.fillStyle=['#a8dc9a','#7fc882'][j];g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=10)g.lineTo(x,H*(.68+j*.12)-Math.sin(x/90+j*2)*14);g.lineTo(W,H);g.fill()}for(let i=0;i<34;i++){const y=400+rn(i,2)*155;flower(rn(i,1)*W,y,6+(y-400)/16,['#fff','#ffa6c8','#ffd86a','#c8a8ff'][i%4],'#ffb84a',5,0)}}
 if(k==2){g.globalAlpha=.16;for(let i=0;i<6;i++)F(poly([i*90-60,0],[i*90-20,0],[i*90+90,H],[i*90-60,H]),'#fff');g.globalAlpha=1;for(let i=0;i<9;i++){const x=rn(i,5)*W;lockP([x,H],[x-20,H-60],[x+24,H-90],[x+(i%2?14:-14),H-130-60*rn(i,6)],7,9,i%2?'#e8708a':'#2f9a8a')}for(let i=0;i<30;i++)L('#ffffffaa',1.8,q=>q.arc(rn(i,1)*W,rn(i,2)*H,3+9*rn(i,3),0,7));for(let i=0;i<5;i++)at(rn(i,8)*W,80+rn(i,9)*240,0,()=>{F(el(0,0,13,7),['#ffd35a','#ff9a8a'][i%2]);F(poly([10,0],[21,-7],[21,7]),['#ffd35a','#ff9a8a'][i%2])})}
 if(k==3){for(let i=0;i<7;i++){const x=i*70-10;g.fillStyle=i%2?'#fff9':'#ffb8d066';g.fillRect(x,0,35,H)}for(let i=0;i<4;i++){const x=[40,385,110,330][i],y=[380,360,455,470][i],r=[46,40,30,34][i];L('#fff',8,q=>{q.moveTo(x,y);q.lineTo(x,H)});F(el(x,y,r),['#ff8fb0','#8ad8c8','#ffd060','#b8a0f0'][i]);L('#ffffffcc',6,q=>{for(let a=0;a<11;a+=.3){const R=a*r/11;q.lineTo(x+Math.cos(a)*R,y+Math.sin(a)*R)}})}g.fillStyle='#fff';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=42)g.quadraticCurveTo(x+21,H-88,x+42,H-46);g.lineTo(W,H);g.fill()}
 if(k==4){stars(40,H*.4);for(let j=0;j<2;j++)for(let i=0;i<7;i++){const h=80+110*rn(i,j+3),x=i*68-20+j*24;g.fillStyle=j?'#3a2558':'#6a3f7c';g.fillRect(x,H-h,62,h);F(poly([x-6,H-h],[x+31,H-h-40],[x+68,H-h]),j?'#2c1a48':'#58346c');g.fillStyle='#ffd87a';for(let q=0;q<4;q++)if(rn(i*9+q,j)>.35)g.fillRect(x+11+q%2*26,H-h+18+(q>>1)*32,14,18)}}
 if(k==5){for(let i=0;i<6;i++)L(['#ff9ab0','#ffc88a','#fff09a','#a8ecb0','#9ad8ff','#c8b0ff'][i],15,q=>q.arc(210,560,330-i*15,P,2*P));cloud(-14,440,1.8,'#fff');cloud(260,470,1.9,'#fff');cloud(60,540,2.4,'#fff');cloud(10,90,.9,'#fffc');cloud(320,60,.8,'#fffc')}
 if(k==6){stars(30);g.save();g.translate(210,270);circ(200,'#e0a8ff99');g.restore()}
 if(k==7){for(let j=0;j<4;j++){g.fillStyle='#3a2440';g.fillRect(0,108+j*122,W,11);for(let i=0;i<26;i++){const h=62+34*rn(i,j),w=13;g.fillStyle=['#b8506a','#d89a4a','#4a7a9a','#6a9a6a','#8a6ab0','#e0c890'][Math.floor(rn(i,j+9)*6)];g.fillRect(i*16.4+2,108+j*122-h,w,h);g.fillStyle='#fff4';g.fillRect(i*16.4+2,108+j*122-h+10,w,4)}}const q=g.createRadialGradient(210,230,30,210,230,280);q.addColorStop(0,'#ffe6b0cc');q.addColorStop(1,'#3a204a88');g.fillStyle=q;g.fillRect(0,0,W,H)}
 if(k==8){for(let i=0;i<5;i++)F(poly([i*100-60,470],[i*100+14,300-60*rn(i,2)],[i*100+90,470]),i%2?'#b8d8f0':'#cfe6f7');g.fillStyle='#fff';g.fillRect(0,462,W,98);for(let i=0;i<60;i++)F(el(rn(i,1)*W,rn(i,2)*H,1.5+3*rn(i,3)),'#fff')}
 if(k==9){for(let i=0;i<8;i++){const x=i*58-6;g.fillStyle=i%2?'#1c3040':'#2a4a50';g.fillRect(x,0,24+14*rn(i,2),H)}for(let i=0;i<7;i++){const x=rn(i,4)*W,y=430+rn(i,5)*90,s=.7+rn(i,6);F(poly([x-7*s,y],[x+7*s,y],[x+10*s,y+90],[x-10*s,y+90]),'#e8dcc8');F(pth(p=>{p.ellipse(x,y,34*s,28*s,0,P,2*P)}),['#e06a7a','#7ab8d8','#d89a5a'][i%3]);F(el(x-12*s,y-12*s,5*s),'#fffb');F(el(x+11*s,y-9*s,4*s),'#fffb')}for(let i=0;i<30;i++)F(el(rn(i,1)*W,rn(i,2)*H,1.5+2.5*rn(i,3)),'#f4ffb0cc')}
 if(k==10){for(let i=0;i<5;i++){g.globalAlpha=.3;F(poly([i*105-8,0],[i*105+8,0],[210+(i-2)*150+60,H],[210+(i-2)*150-60,H]),['#ff9ad0','#8ae0ff','#fff0a0'][i%3])}g.globalAlpha=1;g.fillStyle='#2a1450';g.fillRect(0,500,W,60);for(let i=0;i<14;i++)F(el(i*32+4,500,6),i%2?'#ffe07a':'#fff');for(let i=0;i<8;i++)at(rn(i,1)*W,rn(i,2)*300+20,.2,()=>{F(el(0,0,7,5),'#fffc');g.fillStyle='#fffc';g.fillRect(4,-26,3,26)})}
 if(k==11){g.save();g.translate(210,250);for(let i=0;i<28;i++){g.rotate(P/14);F(poly([0,0],[-22,-480],[22,-480]),i%2?'#ffffff66':'#fff4c855')}circ(196,'#ffffffcc');g.restore();cloud(-20,540,2,'#fffc');cloud(240,545,2.1,'#fffc')}
 const q=g.createRadialGradient(210,260,10,210,260,240);q.addColorStop(0,'#ffffff'+(ra>1?'b0':'77'));q.addColorStop(1,'#ffffff00');g.fillStyle=q;g.fillRect(0,0,W,H)}
const lockP=(a,b,c,d,w0,wm,col)=>F(strand(a,b,c,d,w0,wm,0),col);
const circ=(r,c)=>{L(c,3,q=>{q.arc(0,0,r,0,7)});L(c,1.5,q=>{q.arc(0,0,r-10,0,7)});L(c,2,q=>{q.arc(0,0,r*.62,0,7)});for(let j=0;j<2;j++)L(c,2,q=>{for(let i=0;i<=3;i++){const a=i*P*2/3+j*P/3-P/2;i?q.lineTo(Math.cos(a)*(r-10),Math.sin(a)*(r-10)):q.moveTo(Math.cos(a)*(r-10),Math.sin(a)*(r-10))}});for(let i=0;i<12;i++){const a=i*P/6;at(Math.cos(a)*r*.8,Math.sin(a)*r*.8,a,()=>star(0,0,6,c,i%2?4:5,.4,0,0))}};

/* ===== 道具：握點在原點，往上(-y)延伸 ===== */
const rod=(y0,y1,c,w=5)=>{fs(poly([-w/2,y0],[w/2,y0],[w/2,y1],[-w/2,y1]),c,()=>{g.fillStyle=dk(c,.25);g.fillRect(0,y1,w,y0-y1)},2)};
const IT={
wand(m,r){rod(30,-46,'#fff');if(r>1)for(const q of[-1,1])fs(pth(p=>{p.moveTo(q*6,-50);p.bezierCurveTo(q*30,-84,q*46,-70,q*40,-56);p.bezierCurveTo(q*36,-48,q*20,-44,q*6,-46)}),'#fff',0,2);star(0,-64,24,m[3]);fs(el(0,-63,7),m[4],0,1.6);bow(0,-40,.6,m[1])},
bell(m){rod(20,-14,m[3]);fs(pth(p=>{p.moveTo(-5,-46);p.bezierCurveTo(-22,-42,-18,-22,-27,-12);p.lineTo(27,-12);p.bezierCurveTo(18,-22,22,-42,5,-46);p.closePath()}),'#ffd24a',()=>F(el(18,-22,16,28),'#e09a2a'));F(el(-10,-32,3,8,.3),'#fff8');fs(el(0,-9,6),'#e8a83a');bow(0,-48,.75,m[1])},
can(m){fs(poly([-18,-16],[18,-16],[22,16],[-22,16]),m[3],()=>F(el(20,6,16,26),dk(m[3])));L(LN,8,q=>{q.moveTo(-19,8);q.lineTo(-44,-14)});L(m[3],4,q=>{q.moveTo(-19,8);q.lineTo(-44,-14)});fs(el(-46,-16,9,5,.8),lt(m[3]),0,2);L(LN,3.4,q=>q.arc(0,-16,15,P,0));for(let i=0;i<5;i++)F(el(-56-i*4,-6+i*9,2.6,4),'#8ad4ff')},
umbrella(m){rod(34,-92,'#e8d8c0',4);L(LN,5,q=>q.arc(6,34,6,0,P));fs(pth(p=>{p.moveTo(-62,-58);p.bezierCurveTo(-52,-118,52,-118,62,-58);p.quadraticCurveTo(46,-70,31,-56);p.quadraticCurveTo(16,-70,0,-56);p.quadraticCurveTo(-16,-70,-31,-56);p.quadraticCurveTo(-46,-70,-62,-58)}),m[1],()=>{F(poly([0,-106],[31,-50],[70,-50],[60,-110]),dk(m[1],.18));F(poly([0,-106],[-31,-50],[0,-50]),lt(m[1],.3))});rod(-100,-112,m[3],5)},
fan(m){for(let i=0;i<7;i++){const a=-P/2+(i-3)*.27;fs(poly([0,0],[Math.cos(a-.14)*54,Math.sin(a-.14)*54],[Math.cos(a+.14)*54,Math.sin(a+.14)*54]),i%2?m[2]:m[3],0,1.8)}flower(0,-36,11,m[1])},
rapier(m){rod(10,-6,m[3]);fs(poly([-3.5,-10],[3.5,-10],[0,-116]),'#eef4fb',()=>{g.fillStyle='#b8c8dc';g.fillRect(0,-120,6,120)},2);fs(el(0,-8,16,6),m[3]);flower(0,-9,11,m[1])},
ribbon(m){rod(20,-34,'#fff',4);const c=m[1];for(let i=0;i<2;i++)fs(strand([0,-34],[-70-i*20,-120],[70,-130+i*30],[-40+i*30,-60+i*110],3,5,2,30),i?lt(c,.4):c,0,1.8)},
shell(m){fs(pth(p=>{p.moveTo(0,16);p.bezierCurveTo(-36,8,-32,-34,0,-36);p.bezierCurveTo(32,-34,36,8,0,16)}),'#ffc4b0',()=>{for(let i=-2;i<3;i++)L('#e88a80',2.4,q=>{q.moveTo(0,16);q.quadraticCurveTo(i*15,-6,i*12,-34)})});fs(el(0,14,8,5),'#ff9a8a')},
lantern(m){L(LN,3,q=>{q.moveTo(0,0);q.lineTo(0,14)});const G=g.createRadialGradient(0,38,4,0,38,60);G.addColorStop(0,'#fff2a0cc');G.addColorStop(1,'#fff2a000');g.fillStyle=G;g.fillRect(-60,-22,120,120);fs(poly([-15,20],[15,20],[19,56],[-19,56]),'#fff0a8',()=>F(el(0,42,9,13),'#ffb040'));fs(poly([-8,10],[8,10],[20,22],[-20,22]),m[3]);fs(poly([-21,55],[21,55],[17,62],[-17,62]),m[3])},
book(m){fs(poly([-34,-22],[0,-14],[34,-22],[34,16],[0,24],[-34,16]),m[1]);fs(poly([-30,-25],[0,-17],[0,18],[-30,11]),'#fffaf0',0,1.8);fs(poly([30,-25],[0,-17],[0,18],[30,11]),'#fff3dc',0,1.8);for(let i=0;i<3;i++)for(const q of[-1,1])L('#c8b0a8',1.6,k=>{k.moveTo(q*6,-9+i*8);k.lineTo(q*24,-13+i*8)});star(0,-40,9,m[3]);spk(-22,-44,7,'#fff');spk(20,-48,6,'#fff')},
mic(m){fs(poly([-4,20],[4,20],[6,-12],[-6,-12]),m[3]);fs(el(0,-22,13),'#e8ecf4',()=>{for(let i=-2;i<3;i++){L('#a8b0c4',1.4,q=>{q.moveTo(-14,-22+i*5);q.lineTo(14,-22+i*5)});L('#a8b0c4',1.4,q=>{q.moveTo(i*5,-36);q.lineTo(i*5,-8)})}});for(const[x,y]of[[30,-44],[-28,-52]]){F(el(x,y,5.5,4,-.3),m[1]);L(m[1],2.4,q=>{q.moveTo(x+5,y);q.lineTo(x+5,y-18);q.lineTo(x+12,y-14)})}},
staff(m,r){rod(74,-74,m[2]=='#ffffff'?'#c8d4ee':lt(m[1],.55),6);fs(pth(p=>{p.arc(0,-96,25,P*.72,P*.28);p.arc(0,-98,17,P*.28,P*.72,true);p.closePath()}),m[3]);fs(poly([0,-118],[12,-98],[0,-76],[-12,-98]),m[4],()=>F(poly([0,-118],[-12,-98],[0,-98]),lt(m[4],.6)));if(r>1)for(const q of[-1,1])star(q*28,-112,8,m[3])},
baton(m){rod(14,-56,'#fff',3.4);fs(el(0,12,6,8),m[3]);spk(0,-60,14,'#fff');for(let i=0;i<4;i++)F(el(18+i*14,-70+i*i*5,3.5),m[1])},
harp(m){fs(pth(p=>{p.moveTo(-26,28);p.bezierCurveTo(-46,-30,-20,-72,6,-62);p.bezierCurveTo(24,-54,34,-70,44,-58);p.bezierCurveTo(40,-40,20,-44,6,-50);p.bezierCurveTo(-16,-54,-30,-20,-14,24);p.closePath()}),m[3],()=>F(el(-20,20,20,30),dk(m[3])));for(let i=0;i<6;i++)L('#fffef0',1.8,q=>{q.moveTo(-18+i*9,16-i*10);q.lineTo(-8+i*9,-50+i*1.5)});fs(strand([-20,28],[0,20],[24,-16],[42,-56],6,5,4),m[3])},
broom(m){rod(60,-60,'#b07a4a',5);fs(pth(p=>{p.moveTo(-6,56);p.bezierCurveTo(-26,80,-20,104,-14,112);p.lineTo(16,112);p.bezierCurveTo(22,100,26,80,6,56);p.closePath()}),'#f0c060',()=>{for(let i=-2;i<3;i++)L('#c08a30',2,q=>{q.moveTo(i*3,60);q.lineTo(i*7,112)})});bow(0,62,.6,m[1])},
key(m){rod(44,-52,m[3],6);for(const[y,w]of[[-50,18],[-38,13]])fs(poly([2,y],[w,y],[w,y+7],[2,y+7]),m[3],0,2);for(const[a,b]of[[-11,50],[11,50],[0,66]])fs(pth(p=>{p.ellipse(a,b,11,11,0,0,7);p.ellipse(a,b,5,5,0,0,7,true)}),m[3],0,2);fs(el(0,54,6),m[4],0,1.6)},
scythe(m){rod(84,-74,dk(m[1],.4),5.5);g.save();g.translate(-4,-66);fs(pth(p=>{p.moveTo(8,-8);p.bezierCurveTo(-30,-44,-86,-26,-100,26);p.bezierCurveTo(-72,-6,-36,-10,8,10);p.closePath()}),'#fff0a8',()=>F(pth(p=>{p.moveTo(8,10);p.bezierCurveTo(-36,-10,-72,-6,-100,26);p.bezierCurveTo(-66,-20,-30,-20,8,-2)}),'#f0c050'));g.restore();star(0,-70,12,m[3])},
whisk(m){rod(28,-10,m[1],7);for(const w of[16,9,2])L(LN,4.4,q=>{q.ellipse(0,-38,w,28,0,0,7)});for(const w of[16,9,2])L('#e8eef6',2.2,q=>{q.ellipse(0,-38,w,28,0,0,7)});fs(pth(p=>{p.arc(-6,-62,10,0,7);p.arc(8,-64,11,0,7)}),'#fffdf4',0,0)},
spoon(m){rod(62,-44,m[3],6);fs(el(0,-66,19,26),m[3],()=>F(el(4,-62,13,19),dk(m[3],.22)));fs(el(0,-76,15,12),lt(m[1],.35),0,2);fs(el(0,-90,5),'#e8304a',0,1.8)},
cup(m){fs(el(0,10,28,7),m[2]);fs(pth(p=>{p.moveTo(-20,-18);p.lineTo(20,-18);p.bezierCurveTo(20,10,10,10,0,10);p.bezierCurveTo(-10,10,-20,10,-20,-18)}),m[2],()=>F(el(18,0,14,24),dk(m[2],.14)));L(LN,5.5,q=>q.arc(22,-7,8,-P/2,P/2));L(m[2],2.4,q=>q.arc(22,-7,8,-P/2,P/2));fs(el(0,-18,20,5),m[1],0,2);for(const x of[-7,6])L('#ffffffcc',3,q=>{q.moveTo(x,-28);q.bezierCurveTo(x-8,-36,x+8,-42,x,-52)});heart(0,-5,5,m[3],0)},
hammer(m){rod(70,-60,'#fff',7);for(let i=0;i<5;i++)F(poly([-3.5,60-i*24],[3.5,50-i*24],[3.5,58-i*24],[-3.5,68-i*24]),m[1]);fs(pth(p=>p.roundRect(-46,-92,92,24,12)),lt(m[1],.2));fs(pth(p=>p.roundRect(-42,-72,84,13,5)),'#fffaf0');fs(pth(p=>p.roundRect(-46,-64,92,24,12)),lt(m[1],.2),()=>{g.fillStyle=dk(m[1],.12);g.fillRect(-46,-50,92,12)});bow(0,-36,.6,m[3])},
cake(m){fs(el(0,16,46,9),'#fff');fs(pth(p=>p.roundRect(-36,-8,72,24,5)),'#fff3dc');fs(pth(p=>{p.moveTo(-36,-10);p.lineTo(36,-10);p.lineTo(36,2);for(let i=0;i<6;i++)p.quadraticCurveTo(30-i*12,13,24-i*12,2);p.closePath()}),m[1],0,2);fs(pth(p=>p.roundRect(-22,-30,44,20,5)),lt(m[1],.55),0,2);for(const x of[-28,0,28])fs(el(x,x?-14:-34,6),'#e8304a',0,1.8);for(const x of[-11,11]){fs(poly([x-2.5,-30],[x+2.5,-30],[x+2.5,-46],[x-2.5,-46]),m[3],0,1.6);F(el(x,-53,4.5,7),'#ffb03a');F(el(x,-51,2,4),'#fff6c0')}},
};
const SMALL={cup:1,book:1,shell:1,cake:1,can:1,lantern:1,harp:1};

/* ===== 姿勢 ===== 角度：0 向下，正值向畫面右 */
const PS=[
{l:[-1.75,-2.5],r:[.85,-1.0],a:[-.1,-.04],b:[.16,.08],it:-.3,h:'l',x:14},
{l:[-.42,.95],r:[.42,-.95],a:[-.07,-.03],b:[.07,.03],it:0,h:'c'},
{l:[-2.45,-2.8],r:[2.2,2.65],a:[-.25,.15],b:[.75,-1.0],it:-.25,h:'l',y:-14,t:.07,w:12},
{l:[-1.5,-1.75],r:[.95,1.6],a:[-.42,-.25],b:[.36,.34],it:-.12,h:'l',t:-.07,w:16,x:34},
{l:[-1.0,-2.3],r:[1.05,2.1],a:[-.75,.35],b:[.5,1.3],it:-.2,h:'l',t:-.09,w:18,y:-5,x:12},
{l:[-.55,.55],r:[.75,.3],a:[-.95,-.12],b:[-.62,.08],it:-.55,h:'l',sit:1,w:-6},
{l:[-.75,-.45],r:[.75,.45],a:[.06,-.1],b:[-.08,.22],it:.2,h:'f',t:.03},
{l:[-1.35,-1.95],r:[1.4,1.05],a:[-.05,.02],b:[.62,1.15],it:-.12,h:'l',t:.06,w:14,x:22}];
const lim=(x,y,[a,b],l1,l2)=>{const ex=x+Math.sin(a)*l1,ey=y+Math.cos(a)*l1;return[[x,y],[ex,ey],[ex+Math.sin(b)*l2,ey+Math.cos(b)*l2]]};
const tube=(a,b,c,w0,w1,w2,col)=>{const m1=[a[0]+(b[0]-a[0])*.72,a[1]+(b[1]-a[1])*.72],m2=[b[0]+(c[0]-b[0])*.28,b[1]+(c[1]-b[1])*.28],p=strand(a,m1,m2,c,w0,w1,w2);fs(p,col,()=>F(strand([a[0]+w0*.9,a[1]],[m1[0]+w1*.9,m1[1]],[m2[0]+w1*.9,m2[1]],[c[0]+w2*.9,c[1]],w0*.6,w1*.6,w2*.6),dk(col,.17)))};

/* ===== 頭髮 ===== 頭心 (0,0)，臉寬約 50 */
const HB=[
c=>{lock(c,[-40,-30],[-74,20],[-52,90],[-62,140],22,24);lock(c,[40,-30],[74,20],[56,90],[64,136],22,24);lock(c,[-14,-30],[-34,40],[-24,100],[-28,152],26,26);lock(c,[16,-30],[34,40],[22,100],[30,150],26,26)},
(c,m)=>{fs(el(0,0,54,54),c);for(const q of[-1,1]){lock(c,[q*50,-28],[q*112,-34],[q*92,70],[q*104,122],11,21);lock(c,[q*48,-24],[q*90,-10],[q*70,60],[q*74,96],9,14)}},
c=>{fs(pth(p=>{p.moveTo(-54,-20);p.bezierCurveTo(-74,20,-68,52,-46,66);p.lineTo(46,66);p.bezierCurveTo(68,52,74,20,54,-20)}),dk(c,.16));for(const q of[-1,1])lock(c,[q*46,-10],[q*70,14],[q*62,44],[q*36,68],14,17)},
c=>{fs(el(0,0,54,54),c);lock(c,[26,-46],[118,-84],[92,40],[122,104],13,27);lock(c,[26,-42],[84,-50],[74,30],[80,86],10,16)},
c=>{fs(el(0,4,54,56),c);for(const q of[-1,1])for(let i=5;i>=0;i--){const w=23-i*2.6,x=q*(66+Math.sin(i*1.1)*4),y=-6+i*22;fs(el(x,y,w,15,q*-.32),i%2?dk(c,.1):c,()=>{F(el(x+6,y+9,w,8,q*-.32),dk(c,.22));L(lt(c,.45),2.4,g=>g.ellipse(x-4,y-3,w*.6,6,q*-.32,P,P*1.6))})}},
c=>{fs(el(0,2,54,56),c);lock(c,[-34,10],[-58,30],[-52,56],[-40,74],14,14);lock(c,[34,10],[58,30],[52,56],[40,74],14,14);for(const q of[-1,1])fs(el(q*44,-50,24,23),c,()=>{F(el(q*44+9,-42,20,18),dk(c,.2));L(dk(c,.4),2,g=>{for(let a=0;a<9;a+=.3)g.lineTo(q*44+Math.cos(a)*a*2,-50+Math.sin(a)*a*2)})})},
c=>{fs(el(0,4,54,56),c);for(const q of[-1,1])for(let i=0;i<7;i++){const x=q*(50+i*3-Math.max(0,i-4)*3),y=34+i*17;fs(el(x,y,14-i*.9,11,q*(i%2?.5:-.5)),i%2?dk(c,.1):c,0,2.2)}},
c=>{for(const q of[-1,1]){lock(c,[q*36,-34],[q*100,20],[q*40,70],[q*94,134],20,26);lock(c,[q*14,-20],[q*66,50],[q*14,90],[q*52,156],24,26)}},
c=>{for(const[x,y,a,b]of[[-40,-10,-76,18],[-40,10,-74,44],[-30,26,-52,66],[40,-10,76,14],[40,10,74,42],[30,26,54,64]])lock(c,[x,y],[x*1.3,y],[a*.9,b-8],[a,b],15,15);fs(el(0,2,54,58),dk(c,.1))},
c=>{lock(c,[-34,-30],[-90,20],[-70,110],[-130,168],22,30);lock(c,[34,-30],[90,30],[60,110],[118,176],22,30);lock(c,[-14,-20],[-50,60],[-20,130],[-74,196],26,30);lock(c,[14,-20],[50,60],[20,130],[66,200],26,30)}];
const BT=[// 瀏海尖端：由右到左
[[44,14],[36,-6],[26,4],[17,-10],[8,2],[-1,-10],[-10,2],[-19,-10],[-28,4],[-37,-6],[-45,14]],
[[46,20],[34,-10],[20,-22],[4,-38],[0,-40],[-4,-38],[-20,-22],[-34,-10],[-46,20]],
[[47,22],[36,-8],[26,-4],[14,-24],[-6,-2],[-14,-14],[-28,8],[-34,-4],[-46,22]],
[[47,24],[35,-10],[24,-2],[14,-22],[2,6],[-10,-22],[-22,-2],[-34,-10],[-47,24]],
[[46,16],[39,-8],[28,8],[20,-14],[10,4],[4,-16],[-8,6],[-15,-14],[-27,6],[-36,-10],[-46,18]],
[[47,24],[33,18],[14,22],[8,-10],[-4,-20],[-20,0],[-26,-14],[-46,22]]];
const front=(c,k)=>{const t=BT[k],p=pth(p=>{p.moveTo(54,4);p.bezierCurveTo(64,-74,-64,-74,-54,4);p.lineTo(...t.at(-1));for(let i=t.length-2;i>=0;i--){const a=t[i+1],b=t[i];p.quadraticCurveTo((a[0]+b[0])/2-(b[1]<a[1]?5:-1),(a[1]+b[1])/2+(b[1]<a[1]?2:-3),b[0],b[1])}p.closePath()});
 g.save();g.clip(pth(p=>{p.moveTo(-50,-16);p.bezierCurveTo(-50,28,-22,50,0,53);p.bezierCurveTo(22,50,50,28,50,-16);p.closePath()}));g.translate(2,6);g.globalAlpha=.32;F(p,'#c8607a');g.restore();
 fs(p,c,()=>{F(pth(p=>{p.moveTo(20,-60);p.bezierCurveTo(48,-40,46,0,44,30);p.lineTo(70,30);p.lineTo(70,-70);p.closePath()}),dk(c,.17));for(let i=2;i<t.length-1;i+=2)L(dk(c,.32),1.7,g=>{const q=t[i-1][1]<t[i][1]?t[i-1]:t[i];g.moveTo(q[0],q[1]);g.quadraticCurveTo(q[0]*.7,q[1]-14,q[0]*.42,q[1]-24)});L(lt(c,.62),6,g=>{for(let i=0;i<=10;i++){const a=P*1.18+i*P*.064;g.lineTo(Math.cos(a)*45,-10+Math.sin(a)*37+(i%2?3:-2))}})},2.6);
 for(const q of[-1,1])lock(c,[q*48,-14],[q*56,14],[q*50,34],[q*(k==1?50:46),k==1?66:54],6,8)};

/* ===== 臉 ===== */
function face(e,m,dx,sk){const fp=pth(p=>{p.moveTo(-50,-16);p.bezierCurveTo(-51,24,-26,48,0,54);p.bezierCurveTo(26,48,51,24,50,-16);p.bezierCurveTo(46,-62,-46,-62,-50,-16)});for(const q of[-1,1])fs(el(q*50,10,7,10),sk,()=>F(el(q*51,11,3,5),'#f0a090'));fs(fp,sk,0,2.4);
 g.save();g.translate(dx,0);for(const q of[-1,1]){g.fillStyle='#ff8a9a66';g.beginPath();g.ellipse(q*31,27,9,5.5,0,0,7);g.fill();for(let i=0;i<2;i++)L('#f0607a88',1.4,g=>{g.moveTo(q*31-3+i*5,29);g.lineTo(q*31+i*5,24)})}
 const lash='#4a2440',br=mix(m[0],'#4a2440',.45);
 for(const q of[-1,1]){const x=q*23,y=12,cl=e==1||e==2&&q>0,hf=e==4;
  if(cl){L(lash,3.6,g=>{g.moveTo(x-12,y+4);g.quadraticCurveTo(x,y-11,x+12,y+4)});L(lash,2.2,g=>{g.moveTo(x+q*11,y+3);g.lineTo(x+q*16,y+1)})}
  else{g.save();const ey=pth(p=>{p.moveTo(x-12.5,y-(hf?1:6));p.bezierCurveTo(x-9,y-(hf?6:18),x+9,y-(hf?6:18),x+12.5,y-(hf?1:6));p.bezierCurveTo(x+13,y+10,x+7,y+17,x,y+17);p.bezierCurveTo(x-7,y+17,x-13,y+10,x-12.5,y-(hf?1:6))});F(ey,'#fff');g.clip(ey);g.fillStyle='#c8b0d855';g.fillRect(x-14,y-18,28,9);const ig=g.createLinearGradient(0,y-14,0,y+17);ig.addColorStop(0,dk(m[4],.62));ig.addColorStop(.5,m[4]);ig.addColorStop(1,lt(m[4],.62));const ix=x-q*.8;g.fillStyle=ig;g.beginPath();g.ellipse(ix,y+1,10,15.5,0,0,7);g.fill();F(el(ix,y,4.4,7),dk(m[4],.75));F(el(ix,y+10,6,4),lt(m[4],.72));F(el(ix-3.8,y-6,4.2,5.2),'#fff');F(el(ix+4.4,y+6,2.2,2.6),'#fff');g.restore();
   L(lash,4,g=>{g.moveTo(x-12.5,y-(hf?0:4));g.bezierCurveTo(x-9,y-(hf?7:18),x+9,y-(hf?7:18),x+12.5,y-(hf?0:4))});L(lash,2.6,g=>{g.moveTo(x+q*12,y-(hf?1:5));g.lineTo(x+q*17,y-(hf?3:9));g.moveTo(x+q*12.5,y-(hf?0:2));g.lineTo(x+q*17,y-(hf?0:3))});L(lash+'99',1.6,g=>{g.moveTo(x-5,y+17.6);g.quadraticCurveTo(x,y+19,x+6,y+17)})}
  const by=y-(e==6?29:e==3?20:25),tl=e==3?q*5:e==7?-q*5:e==4?-q*1.5:0;L(br,2.8,g=>{g.moveTo(x-9,by+(q<0?-tl*-1:tl*-1)*(q<0?-1:1)*.0+(q<0?-(e==3?4:e==7?-3:0):(e==3?4:e==7?-3:0)));g.quadraticCurveTo(x,by-4,x+9,by+(q<0?(e==3?4:e==7?-3:0):-(e==3?4:e==7?-3:0)))})}
 L('#d8806a',1.8,g=>{g.moveTo(-1,27);g.lineTo(1,28.5)});
 const open=(w,h,y=33)=>fs(pth(p=>{p.moveTo(-w,y);p.quadraticCurveTo(0,y+3,w,y);p.bezierCurveTo(w,y+h,-w,y+h,-w,y)}),'#b03050',()=>F(el(0,y+h*.75,w*.7,h*.35),'#ff8a94'),1.8);
 if(e==0)L('#a03a50',2.4,g=>{g.moveTo(-8,35);g.quadraticCurveTo(0,42,8,35)});else if(e==1||e==2)open(9,14);else if(e==3)L('#a03a50',2.6,g=>{g.moveTo(-6,38);g.quadraticCurveTo(1,36,7,36)});else if(e==4)L('#a03a50',2.2,g=>{g.moveTo(-5,37);g.quadraticCurveTo(0,39.5,5,37)});else if(e==5)open(6.5,8,34);else if(e==6)fs(el(0,39,4.5,5.5),'#b03050',0,1.8);else L('#a03a50',2.4,g=>{g.moveTo(-8,37);g.quadraticCurveTo(-4,33.5,0,37);g.quadraticCurveTo(4,40,8,36)});
 if(e==7){F(pth(p=>{p.moveTo(40,-12);p.bezierCurveTo(34,0,46,0,40,-12)}),'#8ad4ff')}g.restore()}

/* ===== 頭飾 ===== */
const HD={
1:m=>bow(0,-56,1.35,m[1],0,0),
2:m=>{fs(el(0,-40,74,17,-.05),m[1],()=>F(el(8,-32,74,10),dk(m[1],.25)));fs(pth(p=>{p.moveTo(-40,-44);p.bezierCurveTo(-26,-84,-12,-108,36,-120);p.bezierCurveTo(22,-98,38,-68,42,-44);p.quadraticCurveTo(0,-30,-40,-44)}),m[1],()=>F(el(36,-60,24,60),dk(m[1],.22)));fs(pth(p=>{p.moveTo(-40,-45);p.quadraticCurveTo(0,-31,42,-45);p.lineTo(39,-57);p.quadraticCurveTo(0,-43,-35,-57);p.closePath()}),m[3],0,2);star(34,-118,10,m[3])},
3:m=>{fs(pth(p=>{p.moveTo(-32,-44);p.lineTo(-37,-66);p.lineTo(-18,-58);p.lineTo(0,-82);p.lineTo(18,-58);p.lineTo(37,-66);p.lineTo(32,-44);p.quadraticCurveTo(0,-54,-32,-44)}),m[3],()=>F(el(24,-46,24,16),dk(m[3],.2)));fs(el(0,-60,6,8),m[4],0,1.8);for(const q of[-1,1])F(el(q*20,-53,3),'#fff')},
4:m=>{for(let i=0;i<7;i++){const a=P*1.12+i*P*.127;flower(Math.cos(a)*52,-8+Math.sin(a)*46,i%2?11:14,[m[1],'#fff',m[3],lt(m[1],.5)][i%4],'#ffd24a')}},
5:m=>{for(const q of[-1,1]){fs(poly([q*18,-54],[q*50,-88],[q*52,-30]),m[0]);F(poly([q*27,-54],[q*45,-74],[q*46,-40]),'#ffb8c8')}},
6:m=>{fs(pth(p=>{p.moveTo(-50,-38);p.bezierCurveTo(-74,-78,40,-104,60,-52);p.bezierCurveTo(60,-34,-20,-40,-50,-38)}),m[1],()=>F(el(28,-38,46,18),dk(m[1],.2)));fs(el(4,-82,5),m[1],0,2);star(-30,-50,9,m[3])},
7:m=>at(28,-58,.28,()=>{fs(el(0,0,30,7),m[1]);fs(poly([-17,-2],[17,-2],[20,-34],[-20,-34]),m[1],()=>{g.fillStyle=dk(m[1],.25);g.fillRect(6,-40,20,40)});fs(poly([-17,-4],[17,-4],[18,-13],[-18,-13]),m[3],0,1.8);flower(-16,-10,9,lt(m[3],.4))}),
8:m=>{L(LN,11,q=>q.arc(0,-6,56,P*1.08,P*1.92));L(m[3],6.5,q=>q.arc(0,-6,56,P*1.08,P*1.92));for(const q of[-1,1]){fs(el(q*55,6,11,17),m[1],()=>F(el(q*58,12,8,14),dk(m[1],.2)));star(q*56,6,6,m[3],5,.5,-P/2,0)}},
10:m=>{star(-34,-34,13,m[3]);star(-20,-46,8,lt(m[1],.3))},
11:m=>{fs(pth(p=>{p.moveTo(-30,-46);p.bezierCurveTo(-64,-68,-44,-104,-18,-92);p.bezierCurveTo(-8,-114,22,-112,26,-90);p.bezierCurveTo(56,-98,60,-62,32,-46);p.closePath()}),'#fff',()=>F(el(30,-64,26,30),'#e4dcf0'));fs(pth(p=>{p.moveTo(-31,-42);p.quadraticCurveTo(0,-54,32,-42);p.lineTo(32,-54);p.quadraticCurveTo(0,-66,-31,-54);p.closePath()}),m[1],0,2)},
12:m=>{g.globalAlpha=.55;F(pth(p=>{p.moveTo(-50,-40);p.bezierCurveTo(-30,-78,30,-78,50,-40);p.bezierCurveTo(90,20,84,100,98,150);p.lineTo(56,120);p.bezierCurveTo(66,60,60,0,46,-26);p.bezierCurveTo(26,-60,-26,-60,-46,-26);p.bezierCurveTo(-60,0,-66,60,-56,120);p.lineTo(-98,150);p.bezierCurveTo(-84,100,-90,20,-50,-40)}),lt(m[1],.6));g.globalAlpha=1;for(let i=0;i<5;i++)star(-32+i*16,-52-Math.sin(i/4*P)*10,7,m[3],5,.5,-P/2,1.4)},
13:m=>{for(const q of[-1,1])fs(pth(p=>{p.moveTo(q*22,-52);p.bezierCurveTo(q*30,-82,q*54,-78,q*48,-100);p.bezierCurveTo(q*70,-76,q*56,-50,q*42,-40);p.closePath()}),dk(m[1],.45),()=>F(el(q*48,-58,10,20),dk(m[1],.65)));bow(-36,-36,.55,m[3],-.4,0)}};

/* ===== 背後 ===== */
const BK={
wing(m){for(const q of[-1,1]){for(let i=4;i>=0;i--){const a=-.95+i*.42;fs(strand([q*14,-86],[q*(50+i*4),-120+i*14],[q*(100-i*6),-150+i*46],[q*(150-i*17),-168+i*58],8,19-i,0),i%2?'#f2f4ff':'#fff',()=>F(strand([q*14,-78],[q*(50+i*4),-108+i*14],[q*(100-i*6),-138+i*46],[q*(150-i*17),-160+i*58],3,8,0),'#d4d8f4'),2.2)}}},
fly(m){for(const q of[-1,1])for(const[a,b,x,y,r]of[[62,44,74,-124,-.6],[42,34,58,-48,.5]])fs(el(q*x,y,a,b,q*r),lt(m[1],.35),()=>{F(el(q*x*1.05,y,a*.66,b*.62,q*r),lt(m[3],.35));for(let i=-1;i<2;i++)L('#ffffffcc',2,k=>{k.moveTo(q*10,-88);k.lineTo(q*(x+a*.8),y+i*22)});F(el(q*(x+a*.55),y-6,6),'#fff')})},
bat(m){for(const q of[-1,1])fs(pth(p=>{p.moveTo(q*10,-90);p.bezierCurveTo(q*40,-150,q*90,-160,q*132,-134);p.quadraticCurveTo(q*108,-112,q*116,-82);p.quadraticCurveTo(q*92,-92,q*80,-62);p.quadraticCurveTo(q*58,-82,q*44,-54);p.quadraticCurveTo(q*34,-72,q*10,-70);p.closePath()}),dk(m[1],.35),()=>{for(const[x,y]of[[116,-82],[80,-62],[44,-54]])L(lt(m[1],.2),2.2,k=>{k.moveTo(q*18,-92);k.quadraticCurveTo(q*x*.7,-128,q*x,y)})})},
cape(m,w){fs(pth(p=>{p.moveTo(-24,-104);p.bezierCurveTo(-60,-40,-92+w,20,-104+w*2,66);p.quadraticCurveTo(-60+w*2,48,-30+w*2,72);p.quadraticCurveTo(w*2,50,34+w*2,70);p.quadraticCurveTo(66+w*2,46,100+w*2,58);p.bezierCurveTo(92+w,16,58,-40,24,-104);p.closePath()}),m[3],()=>{for(const x of[-50,0,50])F(poly([x*.2,-100],[x+w*2-4,80],[x+w*2+24,80]),dk(m[3],.24))})},
halo(m){g.save();g.translate(0,-110);circ(118,m[3]);g.restore();for(let i=0;i<6;i++){const a=i*P/3+.3;star(Math.cos(a)*118,-110+Math.sin(a)*118,9,m[3],5,.46,a)}},
bow(m){bow(0,-52,3.1,lt(m[1],.15))}};

/* ===== 服裝 ===== */
function skirt(o,m,w,long){const c=m[1],hy=long?66:14,hw=long?66:60,S=(y,h,col,n)=>{const p=pth(p=>{p.moveTo(-17,-56);p.bezierCurveTo(-26,-34,-h*.86+w*.4,y-32,-h+w,y);for(let i=0;i<n;i++){const x0=-h+w+i*2*h/n;p.quadraticCurveTo(x0+h/n,y+13,x0+2*h/n,y+(i==n-1?0:2))}p.bezierCurveTo(h*.86+w*.4,y-32,26,-34,17,-56);p.closePath()});fs(p,col,()=>{for(let i=1;i<n;i++){const x=-h+w+i*2*h/n;F(poly([x*.16,-50],[x-2,y+16],[x+h/n*.8,y+16]),dk(col,.17))}F(poly([12,-56],[h*.62+w,y+18],[h+w+20,y+18],[40,-50]),dk(col,.12))})};
 S(hy+11,hw+3,m[2],7);S(hy,hw,o==5?mix(c,'#ffffff',.12):c,o==4?4:6);
 if(o==1||o==7)S(hy-22,hw*.78,lt(c,.5),5);
 if(o==3)fs(pth(p=>{p.moveTo(-15,-54);p.bezierCurveTo(-26,-30,-34+w*.6,-4,-30+w*.8,4);p.quadraticCurveTo(w*.8,18,30+w*.8,4);p.bezierCurveTo(34+w*.6,-4,26,-30,15,-54);p.closePath()}),'#fff',()=>{F(el(24+w*.6,-10,16,34),'#e8e0f4');L(m[3],2.4,q=>{q.moveTo(-26+w*.7,-3);q.quadraticCurveTo(w*.8,10,26+w*.7,-3)})});
 if(o==9||o==5)for(let i=0;i<7;i++)star(-hw*.74+w*.9+i*hw*.25,hy-9+Math.sin(i/6*P)*5,4.6,m[3],5,.5,-P/2,0);
 if(o==8||o==0)L(m[3],3,q=>{q.moveTo(-hw*.9+w*.9,hy-7);q.quadraticCurveTo(w,hy+4,hw*.9+w*.9,hy-7)});
 if(o==6)for(let i=0;i<4;i++)heart(-36+i*24+w*.7,hy-15,5,m[2],0)}
function torso(o,m){const c=o==3?m[2]:o==6?lt(m[1],.55):m[1],p=pth(p=>{p.moveTo(-15,-112);p.quadraticCurveTo(-28,-110,-28,-98);p.bezierCurveTo(-25,-78,-19,-70,-18,-50);p.quadraticCurveTo(0,-45,18,-50);p.bezierCurveTo(19,-70,25,-78,28,-98);p.quadraticCurveTo(28,-110,15,-112);p.closePath()});fs(p,c,()=>{F(poly([10,-112],[30,-112],[30,-46],[12,-46]),dk(c,.17));if(o==1||o==5||o==9)F(poly([-9,-112],[9,-112],[7,-48],[-7,-48]),m[2]);if(o==6)F(poly([-28,-76],[28,-76],[24,-44],[-24,-44]),m[1])});
 if(o==6)for(const q of[-1,1]){L(LN,7,k=>{k.moveTo(q*13,-74);k.lineTo(q*16,-110)});L(m[1],4,k=>{k.moveTo(q*13,-74);k.lineTo(q*16,-110)})}
 if(o==4){fs(poly([-20,-112],[-8,-113],[10,-68],[-2,-62]),m[2],0,2);fs(poly([20,-112],[8,-113],[-12,-68],[0,-60]),lt(c,.35),0,2)}
 fs(poly([-19,-62],[19,-62],[20,-48],[-20,-48]),o==3||o==6?m[1]:m[3],0,2);
 if(o==4)bow(0,-54,.8,m[3]);
 // 領口
 if(o==2||o==7||o==8){fs(pth(p=>{p.moveTo(-14,-114);p.bezierCurveTo(-44,-110,-42,-86,-34,-80);p.quadraticCurveTo(0,-68,34,-80);p.bezierCurveTo(42,-86,44,-110,14,-114);p.closePath()}),m[2],()=>{F(el(24,-86,18,24),dk(m[2],.12));L(m[3],2.4,q=>{q.moveTo(-36,-87);q.quadraticCurveTo(0,-74,36,-87)})});bow(0,-94,.62,m[1])}
 else if(o==3||o==0||o==6)bow(0,-97,.86,o==3?m[1]:m[3]==m[1]?m[2]:m[3]);
 else if(o!=4){for(const q of[-1,1])fs(pth(p=>{p.moveTo(0,-108);p.quadraticCurveTo(q*20,-120,q*25,-104);p.quadraticCurveTo(q*14,-94,0,-100)}),m[2],0,2);fs(poly([0,-112],[8,-101],[0,-89],[-8,-101]),m[4],()=>F(poly([0,-112],[-8,-101],[0,-101]),lt(m[4],.6)),2)}}
function arm(o,m,j,q,sk){const[a,b,c]=j;if(o==4||o==5||o==2){const col=o==2?m[1]:lt(m[1],o==4?.12:.3);tube(a,b,c,10,9,8,col);const an=Math.atan2(c[0]-b[0],c[1]-b[1]);at(c[0],c[1],-an,()=>{fs(poly([-9,-26],[9,-26],[o==2?12:21,-4],[o==2?-12:-21,-4]),col,()=>F(poly([2,-26],[9,-26],[21,-4],[6,-4]),dk(col,.2)));fs(poly([o==2?-13:-22,-8],[o==2?13:22,-8],[o==2?13:22,-1],[o==2?-13:-22,-1]),m[2],0,1.8)})}
 else{tube(a,b,c,8,7,6,sk);const t=[b[0]+(c[0]-b[0])*.3,b[1]+(c[1]-b[1])*.3];if(o!=6){tube(t,[(t[0]+c[0])/2,(t[1]+c[1])/2],c,8.5,8,7.5,m[2]);const an=Math.atan2(c[0]-b[0],c[1]-b[1]);at(t[0],t[1],-an,()=>fs(poly([-11,-3],[11,-3],[10,4],[-10,4]),m[3],0,1.8))}
  const an=Math.atan2(b[0]-a[0],b[1]-a[1]);at(a[0],a[1],-an,()=>{fs(el(0,9,15.5,14),o==3||o==6?m[2]:lt(m[1],.12),()=>{F(el(8,13,11,14),dk(o==3||o==6?m[2]:m[1],.15))});fs(poly([-12,17],[12,17],[11,24],[-11,24]),o==3||o==6?m[1]:m[2],0,1.8)})}
 fs(el(c[0],c[1],7.8),o==6||o==4||o==5||o==2?sk:m[2],0,2.2)}
function legs(o,m,j,z){const[a,b,c]=j,tc=mix(m[2],m[1],.16);tube(a,b,c,11,9.5,7.5,tc);const s=[b[0]+(c[0]-b[0])*.3,b[1]+(c[1]-b[1])*.3];const an=Math.atan2(c[0]-b[0],c[1]-b[1]);tube(s,[(s[0]+c[0])/2,(s[1]+c[1])/2],c,10.5,10,9,m[1]);at(s[0],s[1],-an,()=>{fs(poly([-13,-5],[13,-5],[12,4],[-12,4]),m[2],0,2);star(0,0,5,m[3],5,.5,-P/2,0)});at(c[0],c[1],-an*.8,()=>{fs(pth(p=>{p.moveTo(-9,-7);p.lineTo(9,-7);p.quadraticCurveTo(z>0?20:11,4,z>0?18:9,9);p.lineTo(z>0?-9:-18,9);p.quadraticCurveTo(z>0?-11:-20,4,-9,-7)}),m[1],()=>{g.fillStyle=dk(m[1],.45);g.fillRect(-24,5,48,6)})})}

function girl(c,i){const[, ,ra,hs,be,of,it,hd,bk,ps,,pi]=c,m=MPAL[pi],bang=be/10|0,ex=be%10,p=PS[ps],long=of==5||of==9,sk=['#ffe6d6','#ffdcc8','#fbd0b4','#ffe9de'][i%4],w=p.w||0,fl=i%3==1&&p.h!='c'?-1:1;
 const sm=p.h=='c'&&SMALL[it],A={l:lim(-25,-101,sm?[-.5,.32]:p.l,32,33),r:lim(25,-101,sm?[.5,-.32]:p.r,32,33)},hp=p.h=='c'?[(A.l[2][0]+A.r[2][0])/2,(A.l[2][1]+A.r[2][1])/2]:p.h=='f'?[-104,-66]:A.l[2];
 g.save();g.translate(210+(p.sit?14:0)+(it?((p.x||0)+(it=='scythe'?30:0))*fl:0),(long?372:388)+(p.y||0)+(p.sit?34:0)+(hd==2||hd==11?12:0)+(it=='umbrella'&&ps==2?26:0));g.scale(1.36*fl,1.36);
 if(p.sit)moon(-4,-6,84,'#ffe89a',-P/2-.1);
 g.rotate(p.t||0);
 if(bk)BK[bk](m,-w*.6);
 const hy=-166,tilt=[-.07,.05,.06,-.05,.03,-.06][i%6];
 at(0,hy,tilt*.6,()=>{if(w)g.transform(1,0,-w*.012,1,0,0);HB[hs](m[0])});
 const LA=lim(-11,-24,p.a,54,52),LB=lim(11,-24,p.b,54,52);
 legs(of,m,LB,1);legs(of,m,LA,-1);
 const item=()=>{if(!it)return;at(hp[0]-(it=='harp'?30:0),hp[1],SMALL[it]?(p.h=='f'?-.1:it=='harp'?.1:0):it=='broom'&&ps==4?-1.25:p.it+(p.h=='c'?.16:0),()=>IT[it](m,ra),SMALL[it]?1.1:1.08)};
 if(p.h!='c')arm(of,m,A.r,1,sk);
 fs(poly([-7,-126],[7,-126],[8,-106],[-8,-106]),mix(sk,'#e89a8a',.35),0,2);
 skirt(of,m,w,long);torso(of,m);
 if(p.h=='c'){item();arm(of,m,A.r,1,sk);arm(of,m,A.l,-1,sk)}
 at(0,hy,tilt,()=>{face(ex,m,[2,-2,3,-3][i%4],sk);front(m[0],bang);HD[hd]?.(m);if(hs==1&&hd!=2)for(const q of[-1,1])bow(q*50,-30,.6,m[1],q*.5,0)});
 if(p.h!='c'){item();arm(of,m,A.l,-1,sk)}
 g.restore()}

/* ===== 精靈 ===== */
function pet(c,i){const m=MPAL[c[11]],k=c[3]-20,b=k?'#4a4070':'#fff6e4';g.save();g.translate(210,330);g.scale(1.75,1.75);
 g.save();g.translate(0,60);BK[c[8]](m,0);g.restore();
 if(k){lock(b,[34,44],[80,60],[90,10],[72,-10],10,11,3)}else{for(const q of[-1,1])lock(b,[q*18,-46],[q*20,-90],[q*48,-120],[q*62,-78],11,15,4)}
 if(k)for(const q of[-1,1]){fs(poly([q*14,-50],[q*52,-86],[q*54,-20]),b);F(poly([q*26,-50],[q*46,-70],[q*47,-34]),'#e88ab8')}
 fs(el(0,50,34,32),b,()=>{F(el(20,58,26,30),dk(b,.14));F(el(0,56,19,21),lt(b,.55))});for(const q of[-1,1]){fs(el(q*17,78,13,8),b);fs(el(q*33,42,8,15,q*-.7),b)}
 fs(el(0,-6,60,50),b,()=>F(el(24,12,50,42),dk(b,.1)));for(const q of[-1,1]){F(el(q*24,2,10,13),'#3a2048');F(el(q*24-3,-4,4,5),'#fff');F(el(q*24+3,8,2.4),'#fff');F(el(q*38,18,9,5.5),'#ff8a9a99')}
 L('#6a3050',2.6,g=>{g.moveTo(-8,14);g.quadraticCurveTo(-4,20,0,14);g.quadraticCurveTo(4,20,8,14)});if(k)L('#6a3050',2,g=>{for(const q of[-1,1])for(const y of[12,20]){g.moveTo(q*46,y);g.lineTo(q*68,y+(y-16)*.7)}});
 fs(poly([0,-44],[8,-34],[0,-22],[-8,-34]),m[4],()=>F(poly([0,-44],[-8,-34],[0,-34]),'#fff9'),2);bow(0,30,1,m[1]);at(0,-14,0,()=>HD[c[7]](m));g.restore()}

return i=>{if(cache[i])return cache[i];const cv=document.createElement('canvas');cv.width=W;cv.height=H;g=cv.getContext('2d');const c=CARDS[i],ra=c[2],m=MPAL[c[11]];LN=c[1]==9?'#3a2050':'#5f2d50';
 back(c[10],m,ra);
 const fig=document.createElement('canvas');fig.width=W;fig.height=H;const bgc=g;g=fig.getContext('2d');c[3]>19?pet(c,i):girl(c,i);g=bgc;
 g.save();g.shadowColor='#fff';g.shadowBlur=ra>1?16:9;g.drawImage(fig,0,0);g.drawImage(fig,0,0);g.restore();g.drawImage(fig,0,0);
 // 前景光點
 const n=8+ra*9;for(let j=0;j<n;j++){const a=rn(j,i)*P*2,r=150+rn(j,i+3)*120,x=210+Math.cos(a)*r*.86,y=280+Math.sin(a)*r;j%4==1&&ra?star(x,y,5+5*rn(j,4),j%8==1?m[3]:lt(m[1],.4),5,.5,rn(j,6),0):spk(x,y,6+10*rn(j,7),j%3?'#fff':lt(m[3],.4),.95)}
 if(ra>2){for(let j=0;j<16;j++)at(rn(j,41)*W,H*.2+rn(j,42)*H*.78,rn(j,43)*6,()=>F(el(0,0,9,5),j%2?lt(m[1],.45):lt(m[3],.5)))}
 return cache[i]=cv.toDataURL('image/webp',.88)}})();
