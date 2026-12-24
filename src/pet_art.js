/* ---------- 《毛毛球日和》卡面：2D 動物繪圖 ---------- */
const petArt=(()=>{const cache={},P=Math.PI,W=420,H=560;let g;const LN='#5b3a30';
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
/* ===== 背景 ===== */
const GR=[['#fde8c8','#fbd2a8'],['#bfeaff','#eafad2'],['#cfeab8','#8fc890'],['#c6f0ff','#7cd0ea'],['#7ad0e6','#2f86b8'],['#dff2ee','#a6d8d4'],['#2f2f6a','#8a6ac0'],['#fff3dc','#ffdcc0'],['#d8ecfb','#ffffff'],['#ffd98a','#ffab78'],['#e6d2ff','#ffe0ee'],['#ffe9a0','#ffc27a'],['#4a5286','#c890b0'],['#ffe3ea','#ffd0dc'],['#e8f6d4','#bfe0a4']];
const hill=(y,a,c,o=0)=>{g.fillStyle=c;g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=10)g.lineTo(x,y-Math.sin(x/80+o)*a);g.lineTo(W,H);g.fill()};
const tree=(x,y,s,c)=>{F(rr(x-6*s,y-30*s,12*s,40*s,3),'#a87850');for(let k=0;k<3;k++)F(poly([x,y-(130-k*24)*s],[x-(26+k*10)*s,y-(72-k*24)*s],[x+(26+k*10)*s,y-(72-k*24)*s]),c)};
function back(k,ra){const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,GR[k][0]);q.addColorStop(1,GR[k][1]);g.fillStyle=q;g.fillRect(0,0,W,H);
 if(k==0){for(let i=0;i<9;i++){g.fillStyle='#fff5';g.fillRect(i*50,0,24,400)}fs(rr(40,46,120,136,12),'#bfe8ff',()=>{cloud(60,120,.7,'#fff');F(el(140,160,50,30),'#a8d890')},6);L('#fff',6,p=>{p.moveTo(100,48);p.lineTo(100,180);p.moveTo(42,114);p.lineTo(158,114)});L(LN,3,p=>p.rect(40,46,120,136));fs(rr(290,60,86,72,8),'#fff',()=>paw(333,98,1.3,'#f3b27a'),4);F(rr(0,410,W,160,0),'#e2a874');for(let i=0;i<5;i++)L('#c98d58',2,p=>{p.moveTo(0,440+i*28);p.lineTo(W,440+i*28)});F(el(210,486,196,44),'#f7efe2');L('#f0a890',5,p=>p.ellipse(210,486,176,36,0,0,7))}
 if(k==1){cloud(20,90,1.1,'#fff');cloud(290,60,1.2,'#fff');hill(400,16,'#b2e08c');hill(450,14,'#8fcd74',2);for(let i=0;i<20;i++){const y=425+rn(i,2)*125;flower(rn(i,1)*W,y,8+(y-420)/14,['#fff','#ffb0c8','#ffe07a','#c8b0ff'][i%4])}}
 if(k==2){for(let i=0;i<6;i++)tree(rn(i,3)*W,400,1.5+rn(i,1),['#6fb078','#84c088'][i%2]);hill(420,10,'#8cc474');hill(470,10,'#74b062',1);for(let i=0;i<4;i++){const x=[34,386,88,340][i],y=[470,480,530,535][i];F(rr(x-7,y,14,24,5),'#fff4e0');fs(pth(p=>{p.ellipse(x,y+2,24,20,0,P,2*P);p.closePath()}),['#ee6a5a','#f0a850'][i%2],()=>{F(el(x-8,y-8,4),'#fff');F(el(x+9,y-6,3.4),'#fff')},3)}}
 if(k==3){cloud(270,80,1.2,'#fff');cloud(10,120,.9,'#fff');for(let j=0;j<4;j++){g.fillStyle=['#8edcf0','#74cdea','#5cbce0','#4aacd6'][j];g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=5)g.lineTo(x,390+j*42+Math.abs(Math.sin(x/34+j))*-13);g.lineTo(W,H);g.fill()}}
 if(k==4){g.globalAlpha=.16;for(let i=0;i<6;i++)F(poly([i*90-60,0],[i*90-20,0],[i*90+90,H],[i*90-60,H]),'#fff');g.globalAlpha=1;hill(490,8,'#f4dfa8');for(let i=0;i<10;i++){const x=rn(i,5)*W,c=['#f08a9a','#4ab8a0','#f0b45a'][i%3];L(c,10,p=>{p.moveTo(x,H);p.bezierCurveTo(x-20,500,x+26,470,x,420+rn(i,6)*50)})}for(let i=0;i<26;i++)L('#ffffffbb',2.2,p=>p.arc(rn(i,1)*W,rn(i,2)*H,4+10*rn(i,3),0,7));for(let i=0;i<4;i++)at([60,360,40,380][i],[110,90,300,260][i],0,()=>{F(el(0,0,18,11),['#ffd35a','#ff9a8a'][i%2]);F(poly([14,0],[30,-10],[30,10]),['#ffd35a','#ff9a8a'][i%2]);F(el(-9,-2,2.4),LN)})}
 if(k==5){for(let i=0;i<5;i++)F(el(i*100+10,370,70,52),['#8aa8a4','#9ab8b2'][i%2]);for(let i=0;i<6;i++){g.globalAlpha=.5;cloud(rn(i,1)*340,90+rn(i,2)*250,.8+rn(i,3)*.6,'#fff')}g.globalAlpha=1;F(rr(0,402,W,160,0),'#7cc8c8');for(let i=0;i<7;i++)L('#c8f0ec',4,p=>{const x=rn(i,4)*W,y=420+i*20;p.moveTo(x-34,y);p.quadraticCurveTo(x,y-8,x+34,y)})}
 if(k==6){F(el(320,100,56),'#fff0b8');F(el(302,88,10),'#f3dc98');F(el(338,118,14),'#f3dc98');for(let i=0;i<60;i++)i%7?F(el(rn(i,1)*W,rn(i,2)*430,1+2*rn(i,3)),'#fff'):spk(rn(i,1)*W,rn(i,2)*400,8+8*rn(i,4),'#fff3b0');cloud(-20,500,2.3,'#b8a0e4');cloud(220,510,2.4,'#b8a0e4');cloud(80,550,2.5,'#d2c0f2')}
 if(k==7){for(let i=0;i<8;i++){g.fillStyle='#ffb8a055';g.fillRect(i*56,0,28,430)}g.fillStyle='#e8806a';for(let i=0;i<8;i++){g.fillStyle=i%2?'#fff':'#ee7f6c';g.beginPath();g.roundRect(i*53,0,53,66,[0,0,26,26]);g.fill()}F(rr(0,440,W,130,0),'#c98a5c');F(rr(0,440,W,14,0),'#e2ab7c')}
 if(k==8){for(let i=0;i<4;i++)tree(rn(i,7)*W,410,1.4+rn(i,1)*.6,'#a9cfe0');hill(420,14,'#f6fbff');hill(470,10,'#e6f2fb',2);for(let i=0;i<50;i++)F(el(rn(i,1)*W,rn(i,2)*H,2+4*rn(i,3)),'#fff')}
 if(k==9){F(el(210,250,120),'#fff0b8aa');for(const x of[52,360]){L('#b07a48',10,p=>{p.moveTo(x,430);p.quadraticCurveTo(x+8,370,x,320)});F(el(x,308,70,24),'#8ab060');F(el(x-20,294,44,18),'#9cc070')}hill(430,10,'#eec26a');hill(480,8,'#dcaa52',2);for(let i=0;i<16;i++){const x=rn(i,1)*W,y=460+rn(i,2)*90;L('#b98a3c',3,p=>{for(const a of[-9,0,9]){p.moveTo(x,y);p.lineTo(x+a,y-22)}})}}
 if(k==10){for(let i=0;i<6;i++)L(['#ff9ab0','#ffc88a','#fff09a','#a8ecb0','#9ad8ff','#c8b0ff'][i],17,p=>p.arc(210,520,320-i*17,P,2*P));cloud(-14,440,1.8,'#fff');cloud(260,460,1.9,'#fff');cloud(60,540,2.6,'#fff');for(let i=0;i<14;i++)spk(rn(i,1)*W,rn(i,2)*300,6+8*rn(i,3))}
 if(k==11){g.save();g.translate(210,270);for(let i=0;i<24;i++){g.rotate(P/12);F(poly([0,0],[-32,-520],[32,-520]),'#fff6')}g.restore();for(let i=0;i<18;i++)spk(rn(i,1)*W,rn(i,2)*H,8+12*rn(i,3));cloud(-20,540,2.1,'#fffd');cloud(240,545,2.2,'#fffd')}
 if(k==12){for(let i=0;i<7;i++){const h=130+130*rn(i,3),x=i*66-20;g.fillStyle=i%2?'#3c4272':'#4e5488';g.fillRect(x,430-h,64,h);for(let q=0;q<6;q++)if(rn(i*9+q,2)>.4){g.fillStyle='#ffdf8a';g.fillRect(x+10+q%2*26,430-h+16+(q>>1)*32,16,18)}}F(rr(0,426,W,140,0),'#7a7a96');for(let i=0;i<6;i++)F(poly([i*80+10,470],[i*80+54,470],[i*80+40,540],[i*80-14,540]),'#f4f0ec')}
 if(k==13)for(let j=0;j<7;j++)for(let i=0;i<5;i++)paw(i*100+(j%2?50:0),j*90+30,1.1,'#fff9',(i+j)%2?.35:-.35);
 if(k==14){for(let i=0;i<9;i++){const x=i*50+rn(i,1)*20;L(i%2?'#8abf62':'#74ac52',14,p=>{p.moveTo(x,0);p.lineTo(x,H)});for(let j=0;j<6;j++)L('#5f9444',3,p=>{p.moveTo(x-8,j*96+rn(i,2)*60);p.lineTo(x+8,j*96+rn(i,2)*60)})}hill(470,8,'#a4d080')}
 const r=g.createRadialGradient(210,290,20,210,290,260);r.addColorStop(0,ra>1?'#ffffffcc':'#ffffff88');r.addColorStop(1,'#ffffff00');g.fillStyle=r;g.fillRect(0,0,W,H)}
/* ===== 五官：頭的中心在 0,0 ===== */
const EXM={eye(x,e,c,s=1){const q=Math.sign(x);if(EXM.dk)EXM.ln='#fff';
 if(e==1||e==6&&q>0)return L(EXM.ln||LN,5,p=>{p.moveTo(x-12*s,4);p.quadraticCurveTo(x,-12*s,x+12*s,4)});
 if(e==2)return L(EXM.ln||LN,5,p=>{p.moveTo(x-12*s,-1);p.quadraticCurveTo(x,9*s,x+12*s,-1)});
 const R=(e==3||e==8?15:12.5)*s;F(el(x,0,R,R*1.14),'#2e1f22');F(el(x,R*.42,R*.72,R*.58),c);F(el(x-R*.32,-R*.42,R*.42,R*.46),'#fff');F(el(x+R*.36,R*.44,R*.2),'#fff');
 if(e==3)spk(x+R*.3,-R*.2,R*.5);if(e==5){F(pth(p=>{p.rect(x-R-2,-R*1.3,R*2+4,R*1.02)}),EXM.sk);L(LN,4.6,p=>{p.moveTo(x-R-3,-R*.26);p.lineTo(x+R+3,-R*.26)})}
 if(e==4)L(LN,5,p=>{p.moveTo(x-q*10,-R-6);p.lineTo(x+q*12,-R-13)});
 if(e==8){L(LN,4.4,p=>{p.moveTo(x-q*10,-R-12);p.lineTo(x+q*10,-R-6)});F(el(x+q*10,R+3,5,7),'#8ad4ff')}}};
const mouth=(e,y=22,s=1)=>{if(e==7||e==3||e==1&&s>1)fs(pth(p=>{p.moveTo(-9*s,y);p.quadraticCurveTo(0,y+3,9*s,y);p.quadraticCurveTo(7*s,y+17*s,0,y+17*s);p.quadraticCurveTo(-7*s,y+17*s,-9*s,y)}),'#c8485a',()=>F(el(0,y+15*s,7*s,6*s),'#ff9aa2'),3.4);else if(e==8||e==4)L(LN,4,p=>{p.moveTo(-8,y+6);p.quadraticCurveTo(0,y-1,8,y+6)});else L(LN,4,p=>{p.moveTo(-13,y);p.quadraticCurveTo(-7,y+9,0,y);p.quadraticCurveTo(7,y+9,13,y)})};
/* ===== 耳朵、角 ===== */
const EAR={
 tri:(q,m)=>{fs(pth(p=>{p.moveTo(q*22,-56);p.quadraticCurveTo(q*50,-116,q*66,-108);p.quadraticCurveTo(q*82,-90,q*80,-26);p.closePath()}),m[0]);F(pth(p=>{p.moveTo(q*40,-62);p.quadraticCurveTo(q*56,-94,q*63,-92);p.quadraticCurveTo(q*70,-80,q*70,-46);p.closePath()}),'#f7a9a8')},
 fox:(q,m)=>{fs(pth(p=>{p.moveTo(q*18,-54);p.quadraticCurveTo(q*50,-140,q*70,-134);p.quadraticCurveTo(q*92,-100,q*84,-20);p.closePath()}),m[0],()=>F(el(q*70,-136,44,34),m[2]));F(pth(p=>{p.moveTo(q*40,-60);p.quadraticCurveTo(q*58,-100,q*66,-96);p.quadraticCurveTo(q*76,-76,q*72,-40);p.closePath()}),lt(m[1],.2))},
 round:(q,m)=>{fs(el(q*62,-56,27),m[0]);F(el(q*62,-54,15),m[1])},
 dark:(q,m)=>fs(el(q*62,-56,27),m[2]),
 small:(q,m)=>{fs(el(q*56,-60,17),m[0]);F(el(q*56,-58,9),'#f3a9a4')},
 mouse:(q,m)=>{fs(el(q*64,-54,30,28),m[0]);F(el(q*64,-52,18,17),'#f7b0ac')},
 koala:(q,m)=>{fs(fluff(q*82,-34,36,38,9,.1),m[0]);F(fluff(q*84,-30,20,22,8,.1),'#f4c6cc')},
 up:(q,m)=>at(q*30,-60,q*.16,()=>{fs(el(0,-52,21,62),m[0]);F(el(0,-48,10,44),'#f9b2bc')}),
 lop:(q,m)=>at(q*58,-42,q*-.12,()=>{fs(el(q*18,54,24,66,q*-.12),m[0],()=>F(el(q*18,60,13,50),'#f6bdb6'))}),
 flop:(q,m)=>fs(pth(p=>{p.moveTo(q*36,-66);p.bezierCurveTo(q*80,-92,q*116,-44,q*100,26);p.bezierCurveTo(q*92,44,q*70,30,q*70,-6);p.closePath()}),m[2]),
 side:(q,m)=>at(q*62,-44,q*-.5,()=>{fs(el(q*28,0,36,17),m[0]);F(el(q*28,1,23,9),'#f7b8b0')}),
 ele:(q,m)=>{fs(pth(p=>{p.moveTo(q*50,-52);p.bezierCurveTo(q*110,-104,q*168,-46,q*138,20);p.bezierCurveTo(q*122,58,q*84,50,q*62,26);p.closePath()}),m[0]);F(pth(p=>{p.moveTo(q*70,-40);p.bezierCurveTo(q*106,-74,q*146,-34,q*124,12);p.bezierCurveTo(q*110,38,q*86,30,q*74,14);p.closePath()}),m[2])},
 poof:(q,m)=>fs(fluff(q*84,4,34,48,10,.12),m[0]),
 horse:(q,m)=>{fs(pth(p=>{p.moveTo(q*26,-60);p.quadraticCurveTo(q*30,-112,q*50,-114);p.quadraticCurveTo(q*70,-96,q*62,-46);p.closePath()}),m[0]);F(el(q*48,-76,8,19,q*.1),'#f8b8c4')},
 gill:(q,m)=>{for(const[a,b]of[[-.75,60],[-.2,68],[.34,56]])at(q*74,a*52,0,()=>{fs(pth(p=>{p.moveTo(0,-9);p.quadraticCurveTo(q*b*.7,a*50-16,q*b,a*62);p.quadraticCurveTo(q*b*.6,a*40+12,0,10);p.closePath()}),m[2])})}};
const hornG=(q)=>{L(LN,13,p=>{p.moveTo(q*26,-64);p.lineTo(q*32,-106)});L('#e0a860',7,p=>{p.moveTo(q*26,-64);p.lineTo(q*32,-104)});fs(el(q*33,-110,11),'#b0703a')},antler=q=>{for(const[c,w]of[[LN,13],['#c79a68',7]])L(c,w,p=>{p.moveTo(q*24,-64);p.quadraticCurveTo(q*28,-100,q*46,-118);p.moveTo(q*30,-92);p.lineTo(q*14,-110)})};
/* ===== 動物 =====  h 頭寬高、e 耳、z 口鼻、t 尾 */
const SP={cat:{e:'tri',z:'cat',t:'cat'},ragdoll:{e:'tri',z:'cat',t:'fluf',fl:1},shiba:{e:'tri',z:'dog',t:'curl'},corgi:{e:'fox',z:'dog',t:'puff'},husky:{e:'tri',z:'dog',t:'curl'},poodle:{e:'poof',z:'dog',t:'puff'},lop:{e:'lop',z:'bun',t:'puff'},rabbit:{e:'up',z:'bun',t:'puff'},guinea:{e:'small',z:'bun',h:[96,70]},hamster:{e:'small',z:'bun',h:[98,72]},bear:{e:'round',z:'bear'},panda:{e:'dark',z:'bear'},fox:{e:'fox',z:'fox',t:'fox'},kitsune:{e:'fox',z:'fox',t:'nine'},hedgehog:{e:'small',z:'bear'},squirrel:{e:'mouse',z:'bun',t:'squ'},raccoon:{e:'tri',z:'fox',t:'ring'},deer:{e:'side',z:'deer',t:'puff'},skunk:{e:'small',z:'fox',t:'skunk'},otter:{e:'small',z:'ott',t:'ott',h:[90,70]},hippo:{e:'small',z:'hippo',h:[88,66]},capybara:{e:'small',z:'capy',h:[88,74]},axolotl:{e:'gill',z:'axo',h:[96,68]},lion:{e:'round',z:'cat',t:'lion',mane:1},tiger:{e:'round',z:'cat',t:'cat'},giraffe:{e:'side',z:'deer',neck:1},elephant:{e:'ele',z:'trunk'},zebra:{e:'horse',z:'horse',t:'lion'},unicorn:{e:'horse',z:'horse',t:'mane'},alpaca:{e:'up2',z:'deer',neck:1},sheep:{e:'side',z:'deer'},koala:{e:'koala',z:'koala'},kangaroo:{e:'horse',z:'deer',t:'ott'},dino:{e:'',z:'liz',t:'dino'},dragon:{e:'side',z:'liz',t:'dino'},tapir:{e:'small',z:'tapir'},puff:{e:'round',z:'cat',h:[112,100]}};
const TAIL={
 cat:m=>{for(const[c,w]of[[LN,32],[m[0],24]])L(c,w,p=>{p.moveTo(46,92);p.bezierCurveTo(120,100,126,30,96,14)});L(m[2],24,p=>{p.moveTo(98,20);p.lineTo(96,14)})},
 fluf:m=>fs(fluff(104,56,34,56,10,.12,.3),m[2]),curl:m=>{fs(fluff(86,34,34,32,9,.08),m[0]);F(el(90,38,15),m[1])},puff:m=>fs(fluff(74,92,22,20,8,.12),m[1]),
 fox:m=>{fs(pth(p=>{p.moveTo(36,104);p.bezierCurveTo(140,130,164,20,112,-30);p.bezierCurveTo(110,20,60,30,36,70);p.closePath()}),m[0],()=>F(el(118,-26,46,40),m[1]==m[0]?m[2]:m[1]))},
 nine:m=>{for(let i=0;i<9;i++)at(0,86,(i-4)*.33,()=>g.scale(.92,.92)||fs(pth(p=>{p.moveTo(-14,0);p.bezierCurveTo(-46,-90,-30,-150,0,-196);p.bezierCurveTo(30,-150,46,-90,14,0);p.closePath()}),m[0],()=>F(el(0,-186,44,46),m[2])))},
 squ:m=>{fs(pth(p=>{p.moveTo(30,112);p.bezierCurveTo(150,140,170,-10,128,-60);p.bezierCurveTo(96,-86,70,-50,92,-28);p.bezierCurveTo(100,20,60,50,34,66);p.closePath()}),m[2],()=>L(lt(m[0],.3),14,p=>{p.moveTo(60,104);p.bezierCurveTo(130,90,136,10,112,-42)}))},
 ring:m=>{fs(el(98,44,27,62,.35),m[0],()=>{for(let i=0;i<4;i++)at(98,44,.35,()=>F(rr(-40,-62+i*34,80,15,0),m[2]))})},
 skunk:m=>{fs(pth(p=>{p.moveTo(30,110);p.bezierCurveTo(160,130,180,-60,112,-104);p.bezierCurveTo(60,-100,90,-30,34,60);p.closePath()}),m[0],()=>L(m[1],24,p=>{p.moveTo(70,100);p.bezierCurveTo(140,70,146,-40,108,-90)}))},
 ott:m=>fs(pth(p=>{p.moveTo(20,112);p.bezierCurveTo(90,124,130,110,142,74);p.bezierCurveTo(116,78,80,70,40,62);p.closePath()}),m[0]),
 lion:m=>{for(const[c,w]of[[LN,17],[m[0],9]])L(c,w,p=>{p.moveTo(50,96);p.bezierCurveTo(110,104,118,60,104,34)});fs(fluff(103,22,18,20,7,.16),m[2])},
 mane:m=>{['#ff9ac4','#ffd27a','#9adcf0','#c0a0f0'].forEach((c,i)=>fs(pth(p=>{p.moveTo(40,100-i*8);p.bezierCurveTo(110,120-i*26,140-i*8,60-i*20,120-i*10,20-i*20);p.bezierCurveTo(100,50-i*18,80,64-i*10,40,84-i*8);p.closePath()}),c,0,3))},
 dino:m=>{fs(pth(p=>{p.moveTo(20,116);p.bezierCurveTo(100,132,140,96,146,44);p.bezierCurveTo(116,72,80,66,40,52);p.closePath()}),m[0]);for(const[x,y]of[[70,66],[100,62],[128,50]])fs(poly([x-12,y+6],[x+2,y-18],[x+13,y]),m[2],0,3)}};
function markHead(sp,m,ex){const[w,h]=SP[sp].h||[86,74];
 F(el(w*.5,h*.5,w*.8,h*.7),dk(m[0],.09));
 if(ex=='tabby'||ex=='stripes'){for(const x of[-22,0,22])F(poly([x-7,-h-4],[x+7,-h-4],[x*.8,-h+30-(x?6:0)]),m[2]);for(const q of[-1,1])for(const y of[2,20])F(poly([q*(w+4),y-7],[q*(w+4),y+8],[q*(w-28),y+2]),m[2])}
 if(ex=='calico'){F(el(-52,-44,46,40),m[2]);F(el(58,-52,40,34),'#5a4a48')}
 if(ex=='patch'){F(el(-54,-20,48,60),m[2]);F(el(64,-40,40,44),'#6a5048')}
 if(ex=='spots')for(const[x,y]of[[-46,-46],[-20,-58],[16,-58],[44,-46]])F(el(x,y,sp=='deer'?6:12,sp=='deer'?6:10),m[2]);
 if(/^(shiba|corgi|fox|kitsune|husky|raccoon)$/.test(sp)){if(sp=='husky'){F(rr(-100,-100,200,100,0),m[2]);for(const q of[-1,1])F(el(q*32,-8,30,32),m[1])}for(const q of[-1,1])F(el(q*50,34,48,34,q*-.3),m[1]);F(el(0,46,44,40),m[1]);if(sp=='corgi')F(poly([-9,-90],[9,-90],[14,30],[-14,30]),m[1]);if(sp=='shiba')for(const q of[-1,1])F(el(q*32,-30,9,6),m[1]);if(sp=='raccoon')for(const q of[-1,1])F(el(q*42,6,38,22,q*.35),m[2])}
 if(sp=='panda')for(const q of[-1,1])F(el(q*36,4,25,30,q*.5),m[2]);
 if(sp=='ragdoll'){for(const q of[-1,1])F(el(q*60,-14,44,56,q*-.4),mix(m[2],m[0],.35));F(el(0,30,30,34),m[1]);F(poly([-14,-80],[14,-80],[0,10]),m[1])}
 if(sp=='skunk'){F(poly([-13,-90],[13,-90],[7,-10],[-7,-10]),m[1])}
 if(sp=='tiger')for(const q of[-1,1])F(el(q*42,38,40,28),m[1]);
 if(sp=='hamster')for(const q of[-1,1])F(el(q*60,32,50,42),m[1]);
 if(sp=='hedgehog')F(rr(-120,-120,240,66,0),m[2]);
 if(sp=='tapir')F(el(0,-4,0,0),m[1]);
 if(sp=='otter')F(el(0,36,66,40),m[1]);
 if(sp=='zebra')F(el(0,54,50,30),'#5a5058')}
function snout(sp,m,e){const z=SP[sp].z,nose=(y,w=9,c='#4a2c2c')=>{F(el(0,y,w,w*.68),c);F(el(-w*.3,y-w*.25,w*.28,w*.18),'#fffa')},wh=()=>{for(const q of[-1,1])for(const y of[20,30])L('#5b3a3077',2.6,p=>{p.moveTo(q*56,y);p.lineTo(q*92,y-6+(y-24)*1.2)})};
 if(z=='cat'){F(el(0,28,30,20),m[1]);nose(17,7,'#e8808a');mouth(e,24);wh()}
 if(z=='bun'){F(el(0,28,26,18),m[1]);nose(16,6,'#e8808a');mouth(e,22);F(rr(-6,29,12,10,2),'#fff');if(sp!='rabbit'&&sp!='lop')wh()}
 if(z=='dog'||z=='bear'){F(el(0,28,32,23),m[1]);nose(16,11);mouth(e,25)}
 if(z=='fox'){F(el(0,30,28,20),m[1]);nose(18,9);mouth(e,26)}
 if(z=='deer'){F(el(0,28,32,23),m[1]);nose(16,8,sp=='sheep'?'#e8909a':'#4a2c2c');mouth(e,25)}
 if(z=='ott'){F(el(-13,26,17,14),lt(m[1],.4));F(el(13,26,17,14),lt(m[1],.4));nose(14,11);mouth(e,25);wh()}
 if(z=='koala'){fs(el(0,16,14,20),'#4a4450',()=>F(el(-5,6,4,6),'#fff8'),0);mouth(e,40)}
 if(z=='hippo'){fs(el(0,36,60,34),m[1]);for(const q of[-1,1])F(el(q*22,22,6,8),m[2]);mouth(e,42,1);for(const q of[-1,1])fs(rr(q*24-6,50,12,12,3),'#fff',0,3)}
 if(z=='capy'){fs(rr(-40,2,80,58,28),m[1],0,0);F(el(0,14,26,13),m[2]);for(const q of[-1,1])F(el(q*10,15,4,5),'#33241c');mouth(e,36)}
 if(z=='axo'){mouth(e,14,1.5)}
 if(z=='horse'){fs(el(0,36,46,30),sp=='zebra'?'#5a5058':m[1],0,0);for(const q of[-1,1])F(el(q*15,30,4.5,6),sp=='zebra'?'#2a2028':'#d890a8');if(sp=='zebra')L('#fff',4,p=>{p.moveTo(-10,46);p.quadraticCurveTo(0,54,10,46)});else mouth(e,44)}
 if(z=='trunk'){mouth(e,40);for(const[c,w]of[[LN,36],[m[0],28]])L(c,w,p=>{p.moveTo(0,16);p.bezierCurveTo(4,70,84,78,92,12)});for(let i=0;i<3;i++)L(dk(m[0],.25),3,p=>{p.moveTo(-10+i*3,30+i*12);p.lineTo(12+i*4,28+i*9)})}
 if(z=='tapir'){fs(pth(p=>{p.moveTo(-22,6);p.quadraticCurveTo(-26,44,-13,60);p.quadraticCurveTo(0,68,13,60);p.quadraticCurveTo(26,44,22,6)}),m[0]);for(const q of[-1,1])F(el(q*6,54,3,4),'#1f1a22')}
 if(z=='liz'){for(const q of[-1,1])F(el(q*8,14,3,4),dk(m[0],.5));mouth(e,24,1.3);for(const q of[-1,1])F(poly([q*13-4,24],[q*13+4,24],[q*13,32]),'#fff')}}
/* ===== 頭飾 ===== */
const HD={cap(){fs(pth(p=>{p.moveTo(-50,-60);p.bezierCurveTo(-48,-112,48,-112,50,-60);p.closePath()}),'#4a86c8');fs(pth(p=>{p.moveTo(-54,-60);p.quadraticCurveTo(0,-84,54,-60);p.quadraticCurveTo(0,-38,-54,-60)}),'#33629c');star(0,-84,11,'#ffd65a')},
 chef(){fs(fluff(0,-104,52,30,7,.18),'#fff');fs(rr(-40,-90,80,26,6),'#fff',()=>F(rr(-40,-72,80,8,0),'#e4e4ec'))},
 bow(){at(44,-66,.3,()=>{for(const q of[-1,1])fs(pth(p=>{p.moveTo(0,0);p.bezierCurveTo(q*14,-30,q*42,-26,q*38,0);p.bezierCurveTo(q*42,26,q*14,24,0,0)}),'#ee6a88');fs(el(0,0,9),'#ff9ab0')})},
 flower(){flower(46,-62,22,'#ff9ab8')},leaf(){for(const q of[-1,1])at(0,-72,q*.7,()=>fs(pth(p=>{p.moveTo(0,0);p.quadraticCurveTo(-18,-26,0,-46);p.quadraticCurveTo(18,-26,0,0)}),'#7cc060'))},
 crown(){fs(poly([-36,-64],[-42,-108],[-20,-88],[0,-118],[20,-88],[42,-108],[36,-64]),'#ffd24a',()=>F(rr(-50,-78,100,20,0),'#f0b030'));for(const[x,c]of[[-20,'#f06a80'],[0,'#6ac0f0'],[20,'#8ad07a']])F(el(x,-72,5),c)},
 glasses(){for(const q of[-1,1])L('#6a4030',5,p=>p.arc(q*32,0,23,0,7));L('#6a4030',5,p=>{p.moveTo(-9,0);p.lineTo(9,0)})},
 band(){fs(pth(p=>{p.moveTo(-80,-36);p.quadraticCurveTo(0,-68,80,-36);p.lineTo(82,-20);p.quadraticCurveTo(0,-52,-82,-20);p.closePath()}),'#ee5a50');F(el(0,-44,9),'#fff')},
 snow(){for(let i=0;i<3;i++){const x=[-34,0,34][i],y=[-74,-86,-74][i];for(let k=0;k<3;k++)L('#6ab0ea',4,p=>{const a=k*P/3;p.moveTo(x+Math.cos(a)*13,y+Math.sin(a)*13);p.lineTo(x-Math.cos(a)*13,y-Math.sin(a)*13)})}},
 beanie(){fs(pth(p=>{p.moveTo(-60,-52);p.bezierCurveTo(-56,-122,56,-122,60,-52);p.closePath()}),'#ee6a5a',()=>{for(let i=0;i<5;i++)F(rr(-70,-60-i*22,140,9,0),'#fff')});fs(rr(-64,-62,128,20,10),'#fff');fs(fluff(0,-110,15,15,7,.15),'#fff')},
 towel(){fs(rr(-44,-94,88,28,9),'#fff',()=>{F(rr(-30,-100,10,50,0),'#8acbe8');F(rr(-14,-100,5,50,0),'#8acbe8')})},
 yuzu(){fs(el(0,-92,24,21),'#ffcf3f',()=>F(el(-7,-100,7,5),'#fff9'));fs(el(9,-114,12,6,-.4),'#7cc060',0,3)},
 fountain(){for(const q of[-1,1])L('#eafaff',13,p=>{p.moveTo(0,-74);p.bezierCurveTo(0,-128,q*40,-138,q*56,-104)});for(const[x,y]of[[-58,-92],[58,-92],[0,-136]])F(el(x,y,8,11),'#eafaff')},
 tassel(){for(const q of[-1,1])for(let i=0;i<3;i++)fs(el(q*(46+i*7),-62+i*16,9),['#ee5a70','#ffc84a','#4ab8a8'][i],0,3)},
 star(){star(0,-84,24,'#ffe07a',4)},mask(){at(52,-56,.35,()=>{fs(pth(p=>{p.moveTo(-26,-30);p.lineTo(-14,-14);p.quadraticCurveTo(0,-20,14,-14);p.lineTo(26,-30);p.quadraticCurveTo(34,10,0,28);p.quadraticCurveTo(-34,10,-26,-30)}),'#fff');for(const q of[-1,1])L('#e0483a',4,p=>{p.moveTo(q*6,0);p.lineTo(q*17,-5)});F(el(0,13,4),'#e0483a')})},
 flame(){for(const[x,h,c]of[[-20,38,'#f0503c'],[20,38,'#f0503c'],[0,58,'#ffb03a']])fs(pth(p=>{p.moveTo(x-14,-66);p.quadraticCurveTo(x-20,-66-h*.7,x+3,-66-h);p.quadraticCurveTo(x+20,-66-h*.4,x+14,-66);p.closePath()}),c)},
 nightcap(){fs(pth(p=>{p.moveTo(-58,-52);p.bezierCurveTo(-40,-124,40,-140,96,-78);p.quadraticCurveTo(60,-86,58,-52);p.closePath()}),'#7a8ae0',()=>{for(const[x,y]of[[-24,-74],[8,-96],[34,-76]])star(x,y,9,'#ffe88a',0)});fs(rr(-62,-62,124,20,10),'#fff');fs(fluff(96,-72,14,14,7,.15),'#fff')}};
/* ===== 手上的東西 ===== */
const book=(c)=>{fs(poly([0,-18],[-40,-26],[-40,20],[0,28]),c);fs(poly([0,-18],[40,-26],[40,20],[0,28]),lt(c,.25));for(let i=0;i<3;i++)L('#fff',3,p=>{p.moveTo(9,-8+i*9);p.lineTo(31,-13+i*9)})};
const IT={lantern(){L(LN,4,p=>p.arc(0,-24,13,P,2*P));F(el(0,4,40),'#ffe88a55');fs(rr(-19,-22,38,48,9),'#ffe07a',()=>F(el(0,6,9,14),'#ff9a3a'));fs(rr(-23,-28,46,10,4),'#7a5a4a')},
 coin(){fs(el(0,0,24,28),'#ffc93a',()=>F(el(6,6,24,28),'#f0a826'));paw(0,0,.8,'#a86a1a')},
 bowl(){for(const x of[-20,0,20])fs(el(x,-10,13),'#b8743e',0,3);fs(pth(p=>{p.moveTo(-42,-8);p.lineTo(42,-8);p.quadraticCurveTo(36,26,24,26);p.lineTo(-24,26);p.quadraticCurveTo(-36,26,-42,-8)}),'#ee6a5a');paw(0,9,.6,'#fff')},
 box(){fs(rr(-34,-26,68,54,5),'#d9a366',()=>F(rr(-9,-30,18,60,0),'#f0d2a0'));heart(16,12,8,'#ee6a5a',0)},
 scissors(){for(const q of[-1,1]){L(LN,5,p=>p.arc(q*13,20,10,0,7));fs(poly([q*7,12],[q*-13,-32],[q*-4,-34],[q*11,8]),'#dfe6ee',0,3)}},
 carrot(){fs(poly([-34,-10],[-30,12],[40,2]),'#f58a3a',0,4);for(const a of[-.5,0,.5])at(-32,0,a,()=>fs(el(-16,0,14,6),'#7cc060',0,3))},
 leaf(){fs(pth(p=>{p.moveTo(-36,6);p.quadraticCurveTo(0,-38,38,-4);p.quadraticCurveTo(6,30,-36,6)}),'#8acc68');L('#5a9a48',3,p=>{p.moveTo(-34,6);p.lineTo(28,-3)})},
 seed(){for(const x of[-16,14])at(x,0,x*.02,()=>fs(pth(p=>{p.moveTo(0,-26);p.quadraticCurveTo(20,6,0,20);p.quadraticCurveTo(-20,6,0,-26)}),'#5a4a48',()=>F(rr(-3,-26,6,50,0),'#e8dcc8'),3))},
 stick(){for(const[c,w]of[[LN,17],['#b88452',9]])L(c,w,p=>{p.moveTo(-58,8);p.lineTo(56,-10);p.moveTo(24,-5);p.lineTo(34,-28)})},
 yarn(){fs(el(0,2,30),'#f0809a',()=>{for(let i=0;i<5;i++)L('#fbb8c6',3.4,p=>p.ellipse(0,2,30,8+i*6,i*.6,0,7))});L('#f0809a',4,p=>{p.moveTo(26,18);p.bezierCurveTo(60,36,60,60,96,54)})},
 honey(){fs(rr(-30,-20,60,50,16),'#ffc24a',()=>F(rr(-30,8,60,30,0),'#f0a42e'));fs(rr(-34,-30,68,16,7),'#fff3d8');fs(pth(p=>{p.moveTo(-18,-16);p.quadraticCurveTo(-16,6,-9,4);p.quadraticCurveTo(-4,0,0,-14);p.closePath()}),'#ffdf7a',0,0);heart(4,10,9,'#fff',0)},
 letter(){fs(rr(-38,-24,76,50,5),'#fffaf0');L(LN,3.4,p=>{p.moveTo(-36,-20);p.lineTo(0,8);p.lineTo(36,-20)});heart(0,6,9,'#ee5a6a',2)},
 heart(){heart(0,2,32,'#ff6a80',4)},
 acorn(){fs(pth(p=>{p.moveTo(-23,-6);p.quadraticCurveTo(-22,26,0,36);p.quadraticCurveTo(22,26,23,-6);p.closePath()}),'#d99a50');fs(pth(p=>{p.ellipse(0,-6,28,20,0,P,2*P);p.closePath()}),'#8a5a36');L(LN,6,p=>{p.moveTo(0,-26);p.lineTo(3,-35)})},
 book(){book('#c85a4a')},bubble(){for(const[x,y,r]of[[0,0,25],[-34,-16,14],[32,-22,17],[24,18,10]]){F(el(x,y,r),'#eafaffcc');L('#7ac8ea',3,p=>p.arc(x,y,r,0,7));F(el(x-r*.35,y-r*.4,r*.24),'#fff')}},
 cup(){L(LN,5,p=>p.arc(32,2,11,-1.4,1.4));fs(rr(-28,-20,60,44,12),'#fff',()=>F(rr(-30,-20,64,10,0),'#c88a50'));for(const[x,y]of[[-10,6],[8,2],[16,14],[-2,16]])F(el(x,y,4),'#f0a0a8')},
 perfume(){fs(rr(-22,-10,44,42,10),'#e6c8ff',()=>F(rr(-22,12,44,24,0),'#c89af0'));fs(rr(-10,-24,20,15,4),'#ffd65a');for(const[x,y]of[[-34,-26],[-46,-38],[-28,-42]])heart(x,y,7,'#ff9ab8',0)},
 bamboo(){for(const[c,w]of[[LN,20],['#8cc860',12]])L(c,w,p=>{p.moveTo(-8,44);p.lineTo(12,-66)});for(const y of[20,-14,-44])L('#5a9a3e',3,p=>{p.moveTo(-8,y);p.lineTo(11,y+2)});for(const a of[-.6,.2])at(12,-56,a,()=>fs(el(22,0,20,7),'#a4d874',0,3))},
 snowball(){fs(el(0,2,28),'#dcedfb',()=>F(el(10,14,26),'#b4d4f0'));spk(-10,-6,9,'#bfe0ff')},
 shell(){fs(pth(p=>{p.moveTo(0,28);p.bezierCurveTo(-46,8,-34,-32,0,-30);p.bezierCurveTo(34,-32,46,8,0,28)}),'#ffb8a0');for(const a of[-.6,-.2,.2,.6])L('#e08a78',3,p=>{p.moveTo(0,24);p.lineTo(Math.sin(a)*34,-24+Math.abs(a)*10)})},
 fish(){at(0,0,-.3,()=>{fs(poly([26,0],[48,-17],[48,17]),'#7ab8e0');fs(el(0,0,34,17),'#8ac8ee',()=>F(el(0,12,34,10),'#eafaff'));F(el(-18,-3,4),LN)})},
 flag(){L(LN,6,p=>{p.moveTo(0,34);p.lineTo(0,-60)});fs(poly([2,-60],[56,-42],[2,-22]),'#ee6a5a');paw(20,-40,.55,'#fff')},
 cucumber(){fs(el(-14,2,20),'#5aa850',()=>F(el(-14,2,15),'#d8f2b8'),4);fs(el(16,6,20),'#5aa850',()=>F(el(16,6,15),'#d8f2b8'),4)},
 pan(){L(LN,13,p=>{p.moveTo(30,4);p.lineTo(78,-8)});fs(el(0,2,40,22),'#5a5a68',()=>F(el(0,-1,33,16),'#44444f'));fs(el(-2,-4,24,12),'#fff',0,3);fs(el(-2,-6,9,7),'#ffc23a',0,2)},
 dryer(){fs(rr(-6,4,20,38,7),'#ee7f9a');fs(rr(-28,-24,60,32,15),'#ff9ab8');fs(poly([-28,-20],[-46,-27],[-46,12],[-28,4]),'#fff');for(const y of[-16,-6,4])L('#9adcf0',4,p=>{p.moveTo(-56,y);p.quadraticCurveTo(-68,y-8,-80,y)})},
 splash(){for(let i=0;i<11;i++){const a=-2.6+i*.22,r=50+rn(i,3)*46;F(el(66+Math.cos(a)*r*.7,-56+Math.sin(a)*r,6,10,a+P/2),i%2?'#7ad0f0':'#c6efff')}},
 sign(){L(LN,7,p=>{p.moveTo(0,40);p.lineTo(0,-24)});fs(el(0,-42,28),'#ee5a50');F(rr(-17,-48,34,12,3),'#fff')},
 pillow(){fs(rr(-48,-20,96,46,18),'#c0d8ff');star(0,2,11,'#fff',0)},
 coffee(){fs(poly([-20,-22],[20,-22],[15,32],[-15,32]),'#fff',()=>F(rr(-22,-6,44,20,0),'#a86f48'));fs(rr(-24,-31,48,11,4),'#6a4634');for(const x of[-7,8])L('#fffc',4,p=>{p.moveTo(x,-38);p.quadraticCurveTo(x+9,-48,x,-58)})},
 joey(m){fs(pth(p=>{p.moveTo(-44,16);p.quadraticCurveTo(0,64,44,16);p.quadraticCurveTo(0,2,-44,16)}),lt(m[1],.2));at(0,-6,0,()=>{for(const q of[-1,1])fs(el(q*13,-26,7,15,q*.2),m[0],0,3);fs(el(0,0,25,21),m[0],0,3.4);F(el(0,8,11,8),m[1]);for(const q of[-1,1])F(el(q*10,-3,3.6,4.4),LN);F(el(0,4,3.6,2.6),LN)});L(LN,4,p=>{p.moveTo(-44,16);p.quadraticCurveTo(0,30,44,16)})},
 sun(){g.save();for(let i=0;i<12;i++){g.rotate(P/6);fs(poly([-8,-30],[0,-48],[8,-30]),'#ffb63a',0,3)}g.restore();fs(el(0,0,29),'#ffd84a');EXM.eye(-10,1,'',.5);EXM.eye(10,1,'',.5)},
 mochi(){fs(rr(-36,6,72,34,8),'#b87a4a');fs(el(0,2,28,17),'#fff');L(LN,12,p=>{p.moveTo(46,-66);p.lineTo(18,-12)});L('#d9a366',6,p=>{p.moveTo(46,-66);p.lineTo(18,-12)});at(12,-14,.46,()=>fs(rr(-22,-13,44,24,6),'#d9a366'))},
 salad(){for(const[x,c]of[[-22,'#8acc68'],[0,'#ee6a5a'],[20,'#a4d874'],[-6,'#7cc060']])fs(fluff(x,-14,17,14,7,.14),c,0,3);fs(pth(p=>{p.moveTo(-42,-6);p.lineTo(42,-6);p.quadraticCurveTo(34,30,0,30);p.quadraticCurveTo(-34,30,-42,-6)}),'#fff3dc')},
 tissue(){fs(poly([-16,-14],[-22,-42],[-2,-32],[14,-44],[14,-14]),'#fff');fs(rr(-36,-16,72,42,7),'#a8d8f0',()=>F(rr(-36,-2,72,9,0),'#fff'))},
 toast(){fs(pth(p=>{p.moveTo(-26,26);p.lineTo(-26,-6);p.bezierCurveTo(-46,-34,46,-34,26,-6);p.lineTo(26,26);p.closePath()}),'#e8b06a',()=>F(rr(-17,-10,34,29,8),'#5a3a2c'));for(const x of[-10,8])L('#fff9',4,p=>{p.moveTo(x,-32);p.quadraticCurveTo(x+9,-42,x,-52)})},
 starw(){L(LN,8,p=>{p.moveTo(0,40);p.lineTo(0,-22)});L('#fff',4,p=>{p.moveTo(0,40);p.lineTo(0,-22)});star(0,-38,24,'#ffe07a',4)},
 omamori(){fs(rr(-20,-20,40,50,8),'#ee5a4a',()=>F(rr(-11,-10,22,30,4),'#fff0d0'));paw(0,6,.5,'#c83a2a');for(const q of[-1,1])L('#ffd65a',5,p=>p.arc(q*8,-28,8,0,7))},
 dream(){fs(fluff(0,0,40,24,8,.16),'#c9b4f4');star(-12,0,9,'#fff3a0',0);F(el(12,-2,5),'#fff');F(el(24,6,4),'#fff')}};
/* ===== 身體 ===== */
function wearB(k,m,y=0){
 if(k=='scarf'||k=='longscarf'){const n=k=='longscarf';if(n)for(let i=0;i<3;i++)fs(rr(-44,-24-i*24,88,26,12),['#ee6a5a','#fff3dc'][i%2]);fs(rr(-52,-6,104,28,14),'#ee6a5a',()=>{for(let i=0;i<5;i++)F(rr(-50+i*24,-8,9,34,0),'#fff3dc')});fs(rr(18,12,26,50,6),'#ee6a5a',()=>F(rr(16,46,30,8,0),'#fff3dc'))}
 if(k=='apron'){fs(pth(p=>{p.moveTo(-26,4);p.lineTo(26,4);p.lineTo(44,96);p.quadraticCurveTo(0,112,-44,96);p.closePath()}),'#4aa08a',()=>F(rr(-22,62,44,30,8),'#3a8874'))}
 if(k=='collar'){fs(rr(-46,-4,92,16,8),'#4a90d8');fs(el(0,16,10),'#ffd24a')}
 if(k=='bell'){fs(rr(-46,-4,92,16,8),'#e0483a');fs(el(0,18,14),'#ffd24a');L(LN,3,p=>{p.moveTo(-9,19);p.lineTo(9,19);p.moveTo(0,20);p.lineTo(0,29)})}
 if(k=='bowtie')for(const q of[-1,1])fs(poly([0,6],[q*28,-8],[q*28,20]),'#ee6a88');
 if(k=='tie')fs(poly([-9,0],[9,0],[5,14],[14,60],[0,76],[-14,60],[-5,14]),'#d9544a');
 if(k=='bag'){L(LN,12,p=>{p.moveTo(-40,0);p.lineTo(46,72)});L('#a86f48',6,p=>{p.moveTo(-40,0);p.lineTo(46,72)});fs(rr(34,54,44,38,7),'#c08a5c',()=>F(rr(34,54,44,16,0),'#a86f48'))}
 if(k=='vest')fs(pth(p=>{p.moveTo(-50,8);p.lineTo(-10,0);p.lineTo(-12,96);p.quadraticCurveTo(-40,98,-62,84);p.closePath();p.moveTo(50,8);p.lineTo(10,0);p.lineTo(12,96);p.quadraticCurveTo(40,98,62,84);p.closePath()}),'#ffb03a',()=>F(rr(-70,48,140,12,0),'#fff8a0'));
 if(k=='poncho')fs(pth(p=>{p.moveTo(-34,0);p.lineTo(34,0);p.lineTo(82,76);p.lineTo(0,108);p.lineTo(-82,76);p.closePath()}),'#ee6a5a',()=>{for(let i=0;i<4;i++)L(['#ffd65a','#fff3dc','#4ab8a8','#ffd65a'][i],9,p=>{p.moveTo(-90,26+i*18);p.lineTo(0,54+i*18);p.lineTo(90,26+i*18)})});
 if(k=='belt')fs(rr(-62,56,124,16,6),'#3a3640')}
function body(sp,c,m,ps){const w=c[9],ex=c[11],b=sp=='lion'||sp=='tiger'||sp=='hippo'||sp=='bear'?66:60,wool=sp=='sheep'||sp=='alpaca'||sp=='poodle',p=wool?fluff(0,64,b+6,56,12,.12):pth(q=>{q.moveTo(-38,-6);q.bezierCurveTo(-b-14,40,-b-10,118,0,118);q.bezierCurveTo(b+10,118,b+14,40,38,-6);q.closePath()}),bc=sp=='panda'?m[1]:m[0];
 if(w=='cape'){fs(pth(q=>{q.moveTo(-40,0);q.quadraticCurveTo(-130,90,-112,124);q.quadraticCurveTo(0,144,112,124);q.quadraticCurveTo(130,90,40,0);q.closePath()}),c[1]==11?'#8ab8e8':'#d8506a',()=>{for(let i=0;i<12;i++)F(el(-110+i*20,130,12),'#fff')})}
 fs(p,bc,()=>{F(el(34,84,54,60),dk(bc,.09));if(!wool&&!/panda|tapir/.test(sp))F(el(0,78,38,46),m[1]);if(ex=='stripes')for(const q of[-1,1])for(let i=0;i<3;i++)F(poly([q*80,34+i*24],[q*80,46+i*24],[q*32,42+i*24]),m[2]);if(ex=='spots'&&sp=='giraffe')for(const[x,y]of[[-48,40],[46,52],[-50,84],[50,92]])F(el(x,y,12,10),m[2]);if(sp=='tapir')F(rr(-90,40,180,60,0),m[1]);if(sp=='panda')F(rr(-90,-12,180,40,0),m[2]);if(sp=='dino'||sp=='dragon')for(let i=0;i<4;i++)L(dk(m[1],.18),3,q=>{q.moveTo(-30,46+i*18);q.quadraticCurveTo(0,54+i*18,30,46+i*18)})})}
const armc=(sp,m)=>/panda|raccoon|skunk/.test(sp)?(sp=='panda'?m[2]:sp=='raccoon'?m[2]:m[0]):sp=='ragdoll'?m[1]:m[0];
const arms=(sp,m,up,w)=>{const c=armc(sp,m);for(const q of[-1,1])if(up)at(q*50,16,q*(q>0||up==2?2.4:-2.4)*(q>0?-1:1)*(q>0?-1:1),()=>{},1);for(const q of[-1,1])at(q*48,up?14:26,up?q*-2.25:q*.62,()=>fs(rr(-14,-8,28,up?58:50,14),c,()=>{if(w)F(rr(-20,34,40,20,0),w)}))};
const feet=(sp,m)=>{const c=sp=='panda'?m[2]:sp=='sheep'||sp=='alpaca'?m[1]:armc(sp,m);for(const q of[-1,1]){fs(el(q*40,112,25,17),c);if(!/horse|zebra|unicorn|deer|sheep|giraffe|elephant|alpaca/.test(sp)){F(el(q*40,114,9,6.5),'#f6a8a4');for(const a of[-12,0,12])F(el(q*40+a,103,3.4,3.4),'#f6a8a4')}}};
function head(sp,c,m,e){const S_=SP[sp],[w,h]=S_.h||[86,74],ex=c[11];
 if(S_.mane)fs(fluff(0,2,112,102,13,.13),m[2],()=>F(fluff(0,8,96,88,13,.1),lt(m[2],.16)));
 if(sp=='hedgehog')fs(poly(...[...Array(34)].map((_,i)=>{const a=-P*1.16+i/33*P*1.32,r=i%2?92:122;return[Math.cos(a)*r,Math.sin(a)*r*.95]})),m[2]);
 if(sp=='unicorn'||sp=='zebra'){(sp=='zebra'?[m[2],m[2],m[2]]:['#ff9ac4','#ffd27a','#9adcf0']).forEach((k,i)=>fs(fluff(-62-i*8,-30+i*42,30,30,7,.12),k,0,3.4))}
 if(S_.e=='up2')for(const q of[-1,1])at(q*34,-56,q*.2,()=>{fs(el(0,-26,13,34),m[0]);F(el(0,-22,6,22),'#f7b8b0')});else if(S_.e)for(const q of[-1,1])EAR[S_.e](q,m);
 if(sp=='giraffe')for(const q of[-1,1])hornG(q);if(sp=='deer')for(const q of[-1,1])antler(q);
 if(sp=='dino'||sp=='dragon')for(const[x,y,r]of[[-38,-66,-.4],[0,-78,0],[38,-66,.4]])at(x,y,r,()=>fs(poly([-14,12],[0,-22],[14,12]),m[2]));
 const fl=S_.fl||sp=='puff';fs(sp=='poodle'?fluff(0,0,w-4,h,12,.06):fl?fluff(0,0,w-2,h,16,.05):pth(p=>{p.moveTo(0,-h);p.bezierCurveTo(w*.74,-h,w*1.04,-h*.4,w,h*.18);p.bezierCurveTo(w*.94,h*.86,w*.46,h,0,h);p.bezierCurveTo(-w*.46,h,-w*.94,h*.86,-w,h*.18);p.bezierCurveTo(-w*1.04,-h*.4,-w*.74,-h,0,-h)}),sp=='sheep'?m[1]:m[0],()=>markHead(sp,sp=='sheep'?[m[1],lt(m[1],.4),m[2],m[3]]:m,ex));
 if(sp=='unicorn'){fs(poly([-13,-66],[0,-134],[13,-66]),'#ffe07a',()=>{for(let i=0;i<4;i++)L('#f0a84a',4,p=>{p.moveTo(-16,-74-i*16);p.lineTo(16,-84-i*16)})});fs(fluff(-26,-58,26,20,7,.14),'#c0a0f0',0,3.4)}
 if(sp=='zebra')fs(fluff(0,-70,24,20,7,.14),m[2],0,3.4);
 if(sp=='sheep')fs(fluff(0,-58,66,34,9,.18),m[0],()=>F(el(20,-40,50,20),m[2]));if(sp=='alpaca'||sp=='poodle')fs(fluff(0,-70,46,32,8,.18),m[0]);
 if(sp=='guinea')fs(fluff(0,-64,20,12,5,.24),m[2],0,3);
 EXM.dk=/raccoon|skunk|tapir/.test(sp);EXM.sk=sp=='sheep'?m[1]:sp=='panda'?m[2]:m[0];const ey=sp=='axolotl'?-4:sp=='hippo'?-18:sp=='elephant'||sp=='capybara'?-10:-2,ed=sp=='axolotl'?58:sp=='hippo'||sp=='elephant'?42:36;
 EXM.ln=0;at(0,ey,0,()=>{for(const q of[-1,1])if(sp=='panda'&&(e==2||e==1))L('#fff',5,p=>{p.moveTo(q*36-11,2);p.quadraticCurveTo(q*36,e==1?-11:11,q*36+11,2)});else EXM.eye(q*ed,e,m[3]);EXM.ln=0});
 EXM.dk=0;snout(sp,sp=='sheep'?[m[1],lt(m[1],.5),m[2]]:m,e);for(const q of[-1,1])F(el(q*(w*.7),sp=='hippo'?10:24,14,9),'#ff7a8a77');
 HD[c[6]]?.()}
/* ===== 特殊體型 ===== */
const face2=(e,m,d,y,b)=>{EXM.sk=b||m[0];at(0,y,0,()=>{for(const q of[-1,1])EXM.eye(q*d,e,m[3])});for(const q of[-1,1])F(el(q*(d+20),y+24,13,8.5),'#ff7a8a77')};
const beak=(y,c,w=17,o)=>{if(o)fs(poly([-w*.7,y+4],[w*.7,y+4],[0,y+24]),'#d8604a',0,3.6);fs(pth(p=>{p.moveTo(-w,y);p.quadraticCurveTo(0,y-17,w,y);p.quadraticCurveTo(0,y+17,-w,y)}),c)};
const ODD={
 bird(c,m,e,k){const up=c[8]==1;for(const q of[-1,1])fs(pth(p=>{for(const a of[-14,0,14]){p.moveTo(q*32,118);p.lineTo(q*32+a,132)}}),m[2],0,9);
  if(k=='phoenix')for(let i=0;i<7;i++)at(0,70,(i-3)*.42,()=>fs(pth(p=>{p.moveTo(-12,0);p.quadraticCurveTo(-34,-150,0,-200+Math.abs(i-3)*8);p.quadraticCurveTo(34,-150,12,0)}),['#f0503c','#ffb03a'][i%2],()=>F(el(0,-168,12,16),'#ffe88a')));
  if(k=='owl')for(const q of[-1,1])fs(poly([q*30,-112],[q*84,-150],[q*84,-80]),m[0]);
  fs(pth(p=>{p.moveTo(0,-140);p.bezierCurveTo(112,-140,112,-20,96,40);p.bezierCurveTo(92,136,-92,136,-96,40);p.bezierCurveTo(-112,-20,-112,-140,0,-140)}),m[0],()=>{F(el(44,60,90,110),dk(m[0],.09));if(k=='penguin'){for(const q of[-1,1])F(el(q*36,-54,44,46),m[1]);F(el(0,46,72,84),m[1])}else F(el(0,62,62,66),m[1]);if(k=='owl'){for(const q of[-1,1])F(el(q*38,-56,42),m[1]);for(let j=0;j<4;j++)for(let i=0;i<5;i++)L(m[2],4,p=>{const x=-40+i*20+(j%2?10:0),y=24+j*22;p.moveTo(x-7,y);p.quadraticCurveTo(x,y+9,x+7,y)})}});
  if(k=='duck'||k=='phoenix')L(LN,5,p=>{p.moveTo(-4,-138);p.quadraticCurveTo(-14,-164,6,-168);p.moveTo(2,-138);p.quadraticCurveTo(10,-160,24,-154)});
  face2(e,m,k=='owl'?38:42,-54,m[1]);beak(-32,k=='penguin'||k=='duck'?m[2]:'#f5a83c',k=='duck'?26:16,e==7||e==3);
  at(0,-52,0,()=>HD[c[6]]?.(),k=='owl'?1.14:1.05);if(c[9])at(0,4,0,()=>wearB(c[9],m),1.5,1);
  if(c[7])at(up?-104:0,up?14:66,0,()=>IT[c[7]](m),up?1.1:1.25);
  for(const q of[-1,1])at(q*92,up?10:20,up&&!(c[7]&&q<0)?q*-1.9:c[7]&&!up?q*.75:q*-.35,()=>fs(pth(p=>{p.moveTo(-15,-8);p.bezierCurveTo(-24,50,-10,78,0,82);p.bezierCurveTo(12,76,24,50,15,-8);p.closePath()}),k=='phoenix'?m[2]:k=='duck'?dk(m[0],.1):m[0]==m[1]?m[0]:dk(m[0],.06)))},
 seal(c,m,e){fs(pth(p=>{p.moveTo(84,96);p.quadraticCurveTo(150,40,168,58);p.quadraticCurveTo(160,86,172,108);p.quadraticCurveTo(130,124,84,116);p.closePath()}),m[0]);fs(pth(p=>{p.moveTo(-10,-90);p.bezierCurveTo(90,-96,142,20,132,82);p.bezierCurveTo(128,124,-116,126,-124,84);p.bezierCurveTo(-134,-20,-90,-86,-10,-90)}),m[0],()=>{F(el(60,90,100,50),dk(m[0],.08));F(el(-10,96,90,34),m[1]);for(const[x,y]of[[70,-20],[92,14],[60,16]])F(el(x,y,8,6),m[2])});at(-12,-6,0,()=>{face2(e,m,44,0);F(el(-15,30,20,16),'#fff');F(el(15,30,20,16),'#fff');F(el(0,18,11,8),LN);mouth(e,30);for(const q of[-1,1])for(const y of[26,36])L('#5b3a3077',3,p=>{p.moveTo(q*40,y);p.lineTo(q*70,y+(y-31))})});for(const q of[-1,1])at(-12+q*92,86,q*-.9,()=>fs(el(0,16,17,36),m[0]))},
 whale(c,m,e){fs(pth(p=>{p.moveTo(110,30);p.quadraticCurveTo(140,-30,120,-78);p.quadraticCurveTo(150,-76,160,-46);p.quadraticCurveTo(180,-72,206,-62);p.quadraticCurveTo(190,-10,140,70);p.closePath()}),m[0]);fs(pth(p=>{p.moveTo(-20,-92);p.bezierCurveTo(100,-96,150,10,140,60);p.bezierCurveTo(128,126,-126,130,-140,50);p.bezierCurveTo(-146,-30,-100,-90,-20,-92)}),m[0],()=>{F(el(0,104,150,60),m[1]);for(let i=0;i<6;i++)L(mix(m[1],m[0],.4),4,p=>{p.moveTo(-120+i*40,64);p.quadraticCurveTo(-112+i*42,96,-90+i*38,126)})});at(-24,-2,0,()=>{face2(e,m,58,0);L(LN,5,p=>{p.moveTo(-22,22);p.quadraticCurveTo(0,40,22,22)})});at(-20,-14,0,HD[c[6]]);for(const[x,q]of[[-104,-1],[92,1]])at(x,78,q*-.7,()=>fs(el(0,26,18,38),m[2]))},
 octopus(c,m,e){for(let i=0;i<8;i++){const q=i-3.5,x=q*24,ex_=q*44,u=i==0||i==7;for(const[k,w]of[[LN,34],[i%2?m[0]:dk(m[0],.1),26]])L(k,w,p=>{p.moveTo(x,46);u?p.bezierCurveTo(ex_,90,ex_*1.1,50,ex_*.98,-4):p.bezierCurveTo(x*1.2,90,ex_*.8,120,ex_*.96,102)});if(!u)for(const t of[0,1])F(el(ex_*(.72+t*.16),108-t*3,4.6),m[1])}fs(pth(p=>{p.moveTo(0,-128);p.bezierCurveTo(118,-128,124,-20,92,50);p.quadraticCurveTo(0,92,-92,50);p.bezierCurveTo(-124,-20,-118,-128,0,-128)}),m[0],()=>{F(el(50,10,90,90),dk(m[0],.08));F(el(-50,-86,20,12,-.5),'#fff7')});face2(e,m,40,-24);fs(el(0,10,13,11),m[2],()=>F(el(0,12,6,5),'#7a2a34'));at(0,-46,0,()=>HD[c[6]]?.(),1.15);at(-150,-24,-.1,()=>IT.pan(m),.95);at(152,-22,0,()=>{fs(el(0,-12,13,17),'#dfe6ee');L(LN,7,p=>{p.moveTo(0,6);p.lineTo(0,34)})})},
 turtle(c,m,e){for(const q of[-1,1]){fs(el(q*84,96,34,20,q*.3),m[0]);fs(el(q*98,34,22,38,q*-.7),m[0])}fs(el(0,46,104,84),m[2],()=>{for(const[x,y]of[[0,10],[-52,26],[52,26],[-34,78],[34,78]])fs(poly(...[0,1,2,3,4,5].map(i=>[x+Math.cos(i*P/3)*27,y+Math.sin(i*P/3)*25])),lt(m[2],.22),0,3)});fs(el(0,78,62,44),m[1],()=>{for(const y of[62,84,104])L(dk(m[1],.16),3,p=>{p.moveTo(-60,y);p.lineTo(60,y)})});at(0,-50,0,()=>{fs(el(0,0,80,68),m[0],()=>F(el(30,34,70,50),dk(m[0],.09)));face2(e,m,36,-4);for(const q of[-1,1])F(el(q*6,14,2.4,3),LN);mouth(e,22);HD[c[6]]?.()});at(0,68,0,()=>IT[c[7]](m),1.1)}};
function animal(c,i){const sp=c[3],m=c[4],e=c[5],ps=c[8];g.save();g.translate(210,322);
 const o={penguin:'bird',duck:'bird',owl:'bird',phoenix:'bird'}[sp]||(ODD[sp]?sp:'');
 F(el(0,132,112,15),'#5b3a3026');
 if(o){const k=sp=='whale'?.94:1.12;if(sp=='whale')g.translate(-22,14);g.scale(k,k);ODD[o](c,m,e,sp);g.restore();return}
 const S_=SP[sp];
 if(sp=='puff'){for(const q of[-1,1])fs(el(q*46,116,30,18),m[2]);at(0,10,0,()=>head(sp,c,m,e),1.24);at(0,96,0,()=>IT.heart(),1.15);for(const q of[-1,1])at(q*74,84,q*.95,()=>fs(rr(-17,-14,34,56,17),m[0]));
  [['#f5a94e',-1],['#ffffff',1],['#a4a9b8',-1],['#ffe070',1]].forEach(([k,q],j)=>at([-152,152,-128,130][j],[96,96,-168,-170][j],0,()=>{for(const s of[-1,1])j==3?0:fs(j==1?el(s*14,-44,9,24,s*.15):el(s*24,-28,12),k,0,4);fs(fluff(0,0,38,35,12,.06),k,0,4);for(const s of[-1,1]){F(el(s*13,-2,4.4,5.4),LN);F(el(s*23,8,7,4.4),'#ff7a8a88')}j==3?fs(poly([-8,5],[8,5],[0,15]),'#f59a3c',0,2.6):L(LN,3,p=>{p.moveTo(-6,7);p.quadraticCurveTo(-3,12,0,7);p.quadraticCurveTo(3,12,6,7)})}));g.restore();return}
 g.scale(1.14,1.14);const lie=ps==2||ps==3,hy=S_.neck?-104:-58;
 if(ps==4){at(0,-20,0,()=>head(sp,c,m,e));fs(rr(-116,46,232,78,18),'#d9a366',()=>{for(let k=0;k<8;k++)L('#b98048',4,p=>{p.moveTo(-100+k*32,46);p.lineTo(-100+k*32,126)});F(rr(-120,64,240,9,0),'#8a5a36');F(rr(-120,102,240,9,0),'#8a5a36')});fs(el(0,48,116,16),'#a6e2de');for(const[x,y]of[[-78,44],[80,46],[52,52]])fs(el(x,y,17,14),'#ffcf3f',()=>F(el(x-5,y-5,4,3),'#fffb'),3.6);for(const q of[-1,1])fs(rr(q*46-15,34,30,24,12),m[0]);g.restore();return}
 if(lie){if(S_.t)at(26,14,.2,()=>TAIL[S_.t](m));fs(sp=='sheep'?fluff(0,62,128,60,13,.1):pth(p=>{p.moveTo(-60,4);p.bezierCurveTo(-150,20,-148,118,-96,118);p.lineTo(96,118);p.bezierCurveTo(148,118,150,20,60,4);p.closePath()}),m[0],()=>{F(el(70,100,110,50),dk(m[0],.09));if(c[11]=='tabby')for(const q of[-1,1])for(let k=0;k<3;k++)F(poly([q*(78+k*20),4],[q*(90+k*20),8],[q*(84+k*18),50]),m[2]);if(c[11]=='patch')F(el(96,50,50,50),m[2]);F(el(0,120,84,22),m[1])});at(0,ps==3?-4:-24,ps==3?.05:0,()=>head(sp,c,m,e));for(const q of[-1,1])fs(rr(q*30-19,92,38,28,14),sp=='sheep'?m[1]:m[0]);if(c[7])at(ps==3?104:0,ps==3?96:84,0,()=>IT[c[7]](m));
  if(ps==3)for(let k=0;k<3;k++)at(96+k*20,-96-k*28,.1,()=>{g.font=`900 ${26+k*9}px sans-serif`;g.fillStyle='#fff';g.strokeStyle=LN;g.lineWidth=5;g.lineJoin='round';g.strokeText('z',0,0);g.fillText('z',0,0)});g.restore();return}
 if(sp=='dragon')for(const q of[-1,1])fs(pth(p=>{p.moveTo(q*40,20);p.quadraticCurveTo(q*90,-60,q*146,-40);p.quadraticCurveTo(q*124,-10,q*132,18);p.quadraticCurveTo(q*106,14,q*98,42);p.quadraticCurveTo(q*70,30,q*40,56);p.closePath()}),m[2]);
 if(S_.neck)g.translate(0,14);
 if(S_.t)TAIL[S_.t](m);feet(sp,m);body(sp,c,m,ps);
 if(S_.neck)fs(rr(-32,-70,64,96,20),m[0],()=>{F(rr(8,-70,30,100,0),dk(m[0],.09));if(sp=='giraffe')for(const[x,y]of[[-18,-26],[18,-2],[-14,14]])F(el(x,y,11,9),m[2])},4);
 const nw=c[9]=='cape'?'':c[9];if(nw&&nw!='longscarf')wearB(nw,m);
 at(0,hy,[-.05,.04,0,.05,-.04][i%5],()=>head(sp,c,m,e));if(nw=='longscarf'||nw=='scarf'||nw=='bell'||nw=='collar')at(0,nw=='longscarf'?10:12,0,()=>wearB(nw,m));
 if(c[9]=='cape')fs(el(0,14,12),'#ffd24a');
 const up=ps==1,it=c[7];
 if(it&&!up){at(it=='splash'?28:it=='sign'?78:0,it=='splash'?-14:it=='joey'?70:it=='sign'?30:it=='starw'?46:66,0,()=>IT[it](m))}
 if(it=='sign'||it=='starw'||it=='joey'||it=='splash'||!it)arms(sp,m,0,sp=='raccoon'?'':0);else for(const q of[-1,1])at(q*50,34,q*.95,()=>fs(rr(-14,-8,28,48,14),armc(sp,m)));
 if(up){for(const q of[-1,1])at(q*50,20,q*-2.2,()=>fs(rr(-14,-8,28,64,14),armc(sp,m)));if(it)at(0,74,0,()=>IT[it](m),it=='heart'?1:.95)}
 g.restore()}
return i=>{if(cache[i])return cache[i];const cv=document.createElement('canvas');cv.width=W;cv.height=H;g=cv.getContext('2d');const c=CARDS[i],ra=c[2];back(c[10],ra);
 const fig=document.createElement('canvas');fig.width=W;fig.height=H;const b=g;g=fig.getContext('2d');animal(c,i);g=b;
 // 貼紙白邊
 const sil=document.createElement('canvas');sil.width=W;sil.height=H;const s=sil.getContext('2d');s.drawImage(fig,0,0);s.globalCompositeOperation='source-in';s.fillStyle='#fff';s.fillRect(0,0,W,H);for(let k=0;k<20;k++)g.drawImage(sil,Math.cos(k*P/10)*8,Math.sin(k*P/10)*8);g.drawImage(fig,0,0);
 for(let j=0;j<3+ra*6;j++){const a=rn(j,i)*P*2,x=210+Math.cos(a)*(176+rn(j,4)*24),y=280+Math.sin(a)*(210+rn(j,5)*50);j%3==0?heart(x,y,8+6*rn(j,6),'#ff9ab0',0):j%3==1?spk(x,y,10+9*rn(j,7),'#fff'):paw(x,y,.6,'#fffc',rn(j,8)*2-1)}
 return cache[i]=cv.toDataURL('image/webp',.88)}})();
