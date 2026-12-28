/* AI 事務所共用：機器人零件 */
const TX=(t,x,y,s,c=LN,r=0,a='center')=>at(x,y,r,()=>{g.font=`900 ${s}px ${FN}`;g.fillStyle=c;g.textAlign=a;g.textBaseline='middle';g.fillText(t,0,1);g.textBaseline='alphabetic'});
const mitt=(x,y,c='#ffc42b',r=17)=>{fs(el(x,y,r),c,()=>F(el(x-5,y-6,5,3.6),'#fff8'))};
const BH={round:[104,86,50],tv:[106,80,20],cap:[84,96,84],sq:[96,84,28],wide:[124,72,36],orb:[96,94,95]};
// o: c 主色 a 配件色 s 螢幕 e 眼色 h 頭型 k 眼神 m 嘴 L/R 手 [cx,cy,x,y] ear ant leg tilt dy
function bot(o){const c=o.c||'#eef4f8',a=o.a||'#ff8a5a',s=o.s||'#23404e',e=o.e||'#8ffbe0',d=dk(c,.14),[w,hh,r]=BH[o.h||'round'],hy=o.hy??212,lim=(q)=>{curve(LN,28,...q);curve(d,18,...q)};
 if(o.leg!==0)for(const q of[-1,1]){fs(rr(210+q*42-16,430,32,58,10),d);fs(el(210+q*48,492,32,16),a)}
 if(o.body!==0)fs(rr(132,300,156,146,o.br||34),c,()=>{shade(286,396,56,90,dk(c,.3)+'55');o.bel?.()});
 if(o.body!==0&&hy+hh<306)fs(rr(184,hy+hh-12,52,316-hy-hh+4,6),d,()=>{for(let y=hy+hh;y<310;y+=11)F(rr(184,y,52,4,0),'#0002')});const arms=()=>{if(o.L){lim([142,340,...o.L]);mitt(o.L[2],o.L[3],o.g||a)}if(o.R){lim([278,340,...o.R]);mitt(o.R[2],o.R[3],o.g||a)}};if(!o.af)arms();
 at(210,hy,o.t||0,()=>{o.back?.();if(o.ant!==0)for(const x of o.ant==2?[-46,46]:[0]){L(LN,9,p=>{p.moveTo(x,-hh+4);p.lineTo(x*1.12,-hh-26)});fs(el(x*1.12,-hh-32,12),a)}
  if(o.ear!==0)for(const q of[-1,1])fs(rr(q*(w+10)-13,-28,26,56,11),a);fs(rr(-w,-hh,w*2,hh*2,r),c,()=>{F(el(-w*.45,-hh+16,w*.5,11,-.1),'#fff9');shade(w*.7,hh*.6,w*.5,hh*.7,dk(c,.3)+'44')});
  if(o.s!==0)fs(rr(-w+20,-hh+22,w*2-40,hh*2-44,Math.max(12,r-16)),s,()=>F(poly([-w,-hh],[-w*.2,-hh],[-w*.7,hh],[-w,hh]),'#ffffff14'));
  const ed=o.ed||w*.38,er=o.er||16,k=o.k||'dot';if(k=='x')for(const q of[-1,1])L(e,7,p=>{p.moveTo(q*ed-11,-17);p.lineTo(q*ed+11,5);p.moveTo(q*ed+11,-17);p.lineTo(q*ed-11,5)});else if(k=='heart')for(const q of[-1,1])heart(q*ed,-6,16,'#ff5a8a',0);else if(k=='star')for(const q of[-1,1])star(q*ed,-6,19,'#ffe07a',0);else if(k=='line')for(const q of[-1,1])L(e,7,p=>{p.moveTo(q*ed-13,-6);p.lineTo(q*ed+13,-6)});else if(k=='mad')for(const q of[-1,1]){F(el(q*ed,-2,er*.8,er),e);L(e,7,p=>{p.moveTo(q*(ed-16),-20);p.lineTo(q*(ed+16),-30)})}else if(k=='sad')for(const q of[-1,1]){F(el(q*ed,0,er*.8,er*.95),e);L(e,6,p=>{p.moveTo(q*(ed-14),-28);p.lineTo(q*(ed+14),-19)})}else if(k=='dot')for(const q of[-1,1]){F(el(q*ed,-6,er*.85,er*1.1),e);F(el(q*ed-5,-12,er*.3),'#fff')}else if(k!='none')eyes(0,-6,ed,er,k,e);
  if(o.ck!==0&&k!='none')cheek(0,18,w*.6,11,'#ff8aa099');const m=o.m??0;if(m==0)L(e,5.4,p=>{p.moveTo(-14,18);p.quadraticCurveTo(0,34,14,18)});if(m==1)fs(B(p=>{p.moveTo(-18,14);p.quadraticCurveTo(0,18,18,14);p.quadraticCurveTo(14,42,0,42);p.quadraticCurveTo(-14,42,-18,14)}),'#ff6a7a',()=>F(el(0,40,11,8),'#ffb0b8'),3);if(m==2)L(e,5.4,p=>{p.moveTo(-14,22);p.lineTo(14,22)});if(m==3)L(e,5.4,p=>{p.moveTo(-14,30);p.quadraticCurveTo(0,14,14,30)});if(m=='o')L(e,5.4,p=>p.ellipse(0,26,8,10,0,0,7));if(m=='w')L(e,5,p=>{p.moveTo(-20,22);for(let i=0;i<4;i++)p.quadraticCurveTo(-15+i*10,i%2?30:14,-10+i*10,22)});
  o.hat?.(hh,w)});if(o.af)arms()}
const paper=(x,y,w,h,r=0,n=4,c='#fff')=>at(x,y,r,()=>{fs(rr(-w/2,-h/2,w,h,5),c,()=>{for(let i=0;i<n;i++)F(rr(-w/2+10,-h/2+12+i*(h-18)/n,(w-20)*(i%2?.65:.95),5,2),'#b8c4cc')},3.4)});
const night=(a='#141a44',b='#3a3a86',c='#6a5ab0',k=3)=>{grad(a,b,c);for(let i=0;i<54;i++)F(el(rn(i,k)*W,rn(i,k+1)*360,1+rn(i,k+2)*2),'#fffc')};
const rays=(a,b,x=210,y=250)=>{grad(a,b);g.save();g.globalAlpha=.22;for(let i=0;i<14;i++){const t=i/14*P*2;F(poly([x,y],[x+Math.cos(t)*640,y+Math.sin(t)*640],[x+Math.cos(t+.22)*640,y+Math.sin(t+.22)*640]),'#fff')}g.restore();F(el(210,512,140,17),'#0003')};
const twk=(n,k,c='#fff2a8')=>{for(let i=0;i<n;i++)star(20+rn(i,k)*380,24+rn(i,k+1)*420,4+rn(i,k+2)*6,c,0)};
