/* ========= 難度、員工體力、挑戰關卡、金鏟子評鑑 ========= */
const GVD={easy:['悠閒','員工不會累，客人也不多。想放鬆看店時選這個。'],norm:['標準','員工會累，要安排輪休，空出來的位置由你補上。'],hard:['大排長龍','客人多四成五、耐心少一成五，每筆收入多兩成五。員工也會累。']};
const gvOn=()=>FL('goal'),gvDf=()=>!gvOn()?'easy':D?.ch?'norm':S?.df||'norm',gvPk=k=>gvOn()&&!!S?.pk?.includes(k),gvC=()=>{const c=S.gv??={sv:(S.hist||[]).reduce((a,h)=>a+h.n,0),hm:0,rf:0,zero:0,hard:0};return c};
/* 員工體力 */
const gvTire=()=>gvOn()&&gvDf()!='easy';
const gvSpd=w=>!w.e||!gvTire()?1:w.br>0?0:w.fa==null||w.fa>=35?1:w.fa>=15?.55:.25;
function gvBreak(w,t,auto){for(const j of w.q)delete D.busy[jobKey(j.k,j.id)];w.q=[];w.act=0;w.th=0;w.br=t*(gvPk('rest')?.5:1);w.zz=0;w.ox??=w.hx;w.oy??=w.hy;w.hx=1100-(D.wk.indexOf(w)%4)*44;w.hy=292;toast(auto?w.e.n+'累壞了，自己跑去休息。這次要休息比較久。':w.e.n+'去休息了，'+ROLE[w.e.role][0]+'先交給你。',auto?'bad':'')}
function gvRest(i){const w=D?.wk[i];if(!w?.e||w.br>0||w.lt)return;gvBreak(w,13);w.e.mo=cl(w.e.mo+2,0,100);sf.tap();render()}
function gvTick(w,dt){if(!w.e||!gvTire()||w.lt)return;w.fa??=100;if(w.br>0){w.br-=dt;w.fa=Math.min(100,w.fa+dt*(w.co?1.9:6));w.ouch='休息中';w.hurt=.3;if(w.br<=0){w.fa=w.co?75:100;w.co=0;w.hurt=0;w.hx=w.ox;w.hy=w.oy;toast(w.e.n+'休息夠了，回來上班。','good')}return}
 const r=w.e.role,busy=r=='cook'?D.tk.length>0:r=='cash'?D.cust.some(c=>c.st=='q'):w.q.length>0;w.fa-=dt*(busy?r=='cook'?1.05:r=='cash'?.95:1.3:.1)*(D.ch?D.ch.dr||1:cl(.3+S.lv*.1,.5,1))*(1-(w.e.xl||1)*.04)*(sxT(w.e,'fast')?1.15:1)*(w.e.mo>75?.88:w.e.mo<35?1.25:1)*(gvPk('sta')?.8:1);
 if(w.fa<=0){w.fa=0;w.co=1;gvBreak(w,38,1)}else if(w.fa<35&&!(w.hurt>0)){w.ouch=w.fa<15?'撐不住了':'好累…';w.hurt=.3}}
const gvBar=w=>gvTire()&&w.e&&mode=='open'&&!w.lt?(w.fa??100)/100:null;
const gvBtns=()=>!gvTire()||!D?'':D.wk.map((w,i)=>[w,i]).filter(([w])=>w.e&&!w.lt&&!(w.br>0)&&w.fa<55).sort((a,b)=>a[0].fa-b[0].fa).slice(0,2).map(([w,i])=>btn('gvr',i,'讓'+w.e.n+'休息',w.fa<35?'glow':'')).join('');
/* 親手做 */
function gvHand(t){const n=t.it.filter(i=>i.me).length;if(!n||!gvOn())return;const m=Math.round(t.it.reduce((a,i)=>a+(i.me?S.price[i.k]:0),0)*.2*(gvPk('tip')?2:1));S.cash+=m;D.tips+=m;D.hm=(D.hm||0)+n;t.c.me=1;t.c.hurt=1.4;t.c.yum=1;t.c.ouch='店長做的！'}
/* 新客人：難度和挑戰會改耐心 */
function gvCust(){for(const c of D.cust)if(!c.gv){c.gv=1;const k=(D.ch?.pt||1)*(gvDf()=='hard'?.85:1)*(gvPk('pat')?1.1:1);c.mx*=k;c.pt*=k}}
const gvRate=()=>gvDf()=='easy'?1:gvDf()=='hard'?1.45:S.lv>7?1.18:S.lv>5?1.08:1,gvPay=p=>Math.round(p*(gvDf()=='hard'?1.25:1)*(gvPk('rev')?1.05:1));
/* 挑戰關卡：另外開一場，不動到原本的店 */
const GVA=(l)=>l.map(([role,tr,sp,cr],i)=>({role,tr,sp:sp||3,cr:cr||3,i}));
const GVS=[
 {id:'one',n:'一個人的店',lv:2,d:'沒有任何員工。點餐、煎肉、送餐，全部自己來。',sec:130,r:.11,mn:['classic','fries','cola'],up:{grill:1},m:'serve',g:[2,5,8]},
 {id:'chef',n:'漢堡師傅',lv:3,d:'有人幫你點餐和送餐，漢堡全部由你親手做。',st:GVA([['cash','sun',4,5],['floor','neat',4]]),sec:140,r:.17,mn:['classic','crispy','double'],up:{grill:1,fry:1},m:'hm',g:[5,9,13]},
 {id:'star',n:'五星堅持',lv:4,d:'至少服務 6 位客人，平均評分越高越好。',st:GVA([['cash','sun'],['clean','neat']]),sec:150,r:.13,up:{grill:1,fry:1},m:'avg',min:6,g:[3.8,4.3,4.7]},
 {id:'kids',n:'放學人潮',lv:4,d:'一大群學生湧進來。走掉的客人越少越好，至少要服務 12 位。',st:GVA([['cook','fast',4],['cash','fast',4],['floor','sun']]),sec:130,r:.34,t:'stu',up:{grill:1,fry:1,drink:1},m:'lost',min:12,g:[7,3,0]},
 {id:'fryer',n:'炸鍋壞了',lv:5,d:'炸鍋不能用，菜單只剩牛肉堡和飲料。煎台要顧好。',st:GVA([['cash','cute',4,4],['floor','fast']]),sec:140,r:.17,off:1,mn:['classic','double','teriyaki','cola','tea'],up:{grill:2},m:'serve',g:[6,10,14]},
 {id:'karen',n:'奧客同樂會',lv:5,d:'今天來的全是奧客，沒耐心又愛挑剔。至少服務 8 位，平均評分越高越好。',st:GVA([['cook','perf',4,5],['cash','grump',4]]),sec:140,r:.21,t:'karen',up:{grill:1,fry:1,drink:1},m:'avg',min:8,g:[2.5,3.2,3.8]},
 {id:'bug',n:'蟑螂大作戰',lv:5,d:'蟑螂一直跑出來，沒有清潔人員。至少服務 10 位，結束時店裡越乾淨越好。',st:GVA([['cook','neat',4],['cash','sun',4],['floor','fast']]),sec:130,r:.21,ro:4.5,up:{grill:1,fry:1},m:'clean',min:10,g:[40,65,85]},
 {id:'crew',n:'問題員工',lv:6,d:'四位員工，四種壞習慣。看你怎麼帶。',st:GVA([['cook','lazy',5,4],['cash','glut',4],['floor','phone',4],['clean','late',4]]),sec:160,r:.27,dr:2.2,up:{grill:1,fry:1,drink:1},m:'serve',g:[14,22,30]},
 {id:'push',n:'推銷大賽',lv:6,d:'由你站櫃台。按「推薦加點」，讓客人多點一樣。',st:GVA([['cook','fast',5,4],['cook','neat',5,4],['floor','fast',4]]),sec:140,r:.2,up:{grill:2,fry:2,drink:1},m:'ups',g:[6,11,16]},
 {id:'rush',n:'大客滿',lv:8,d:'客人一波接一波，中間不會停。',st:GVA([['cook','fast',5,4],['cash','sun',5,4],['floor','fast',5],['clean','neat',4]]),sec:170,r:.46,dr:1.8,up:{grill:2,fry:2,drink:1,table:2},m:'serve',g:[28,40,50]},
 {id:'boss',n:'店長的考驗',lv:9,d:'一個人，完整菜單，至少服務 6 位，平均評分越高越好。',sec:210,r:.095,up:{grill:2,fry:2,drink:1},m:'avg',min:6,g:[3.5,4.1,4.6]},
 {id:'end',n:'無盡尖峰',lv:10,d:'客人越來越多，走掉 5 位就結束。看你能撐多久。',st:GVA([['cook','fast',5,5],['cash','sun',5,5],['floor','fast',5],['clean','neat',5]]),sec:0,r:.17,up:{grill:2,fry:2,drink:1,table:2,ac:1},m:'serve',g:[25,45,65]}];
const GVM={serve:['服務',' 位'],hm:['親手做',' 個漢堡'],avg:['平均',' 星'],lost:['走掉不超過',' 位'],clean:['整潔',''],ups:['推銷成功',' 次']};
const gvV=()=>{const s=D.stars,m=D.ch.m;return m=='serve'?D.serve:m=='hm'?D.hm||0:m=='avg'?s.length?Math.round(s.reduce((a,b)=>a+b,0)/s.length*10)/10:0:m=='lost'?D.lost:m=='clean'?Math.round(S.clean):D.ups};
const gvSt=(c,v,sv)=>c.min&&sv<c.min?0:c.g.filter(x=>c.m=='lost'?v<=x:v>=x).length;
const gvStars=()=>Object.values(S.ch||{}).reduce((a,x)=>a+x.s,0),gvS3=n=>'<span class="stars">'+'★'.repeat(n)+'</span><span class="dim">'+'☆'.repeat(3-n)+'</span>';
const gvGoal=(c,i)=>GVM[c.m][0]+' '+(c.m=='avg'?c.g[i].toFixed(1):c.g[i])+GVM[c.m][1]+(c.m=='lost'?'':c.m=='serve'||c.m=='hm'||c.m=='ups'?'':'以上');
let gvSnap=null;
function gvAsk(id){const c=GVS.find(c=>c.id==id),o=S.ch?.[id];open(`<h2>${c.n}</h2><p>${c.d}</p><table class="gvt">${c.g.map((x,i)=>`<tr><td>${gvS3(i+1)}</td><td>${gvGoal(c,i)}</td></tr>`).join('')}</table><p class="sm">${c.sec?'時間約 '+Math.round(c.sec/60*10)/10+' 分鐘。':'沒有時間限制。'}食材和設備都準備好了，結束後會回到原本的店，錢、日期和員工都不受影響。${o?'<br>目前最好成績：<b>'+(c.m=='avg'?o.b.toFixed(1):o.b)+GVM[c.m][1]+'</b>':''}</p>${endRow(btn('x','','先不要'),btn('gvgo',id,'開始挑戰','pri'))}`)}
function gvStart(id){const c=GVS.find(c=>c.id==id);if(!c||mode!='hub'||S.lv<c.lv)return;save();gvSnap=JSON.stringify(S);close();
 Object.assign(S,{ph:'am',clk:600,ev:'none',wx:'sun',clean:92,oil:100,tut:0,cbon:0,dv:{},q:[],rq:[],up:{...c.up},staff:[],my:{},loan:0});for(const k in S.rdy){S.rdy[k]=60;S.raw[k]=0}for(const k in MENU){S.price[k]=MENU[k].p;S.act[k]=1}mySync();S.rv=S.rv.map(r=>({...r,host:0}));
 S.staff=(c.st||[]).map((x,i)=>({id:'gv'+i,n:cName(),sp:x.sp,cr:x.cr,role:x.role,tr:x.tr,rf:0,mo:70,xl:1,xe:0,sks:[],pd:0,look:mk({gl:R()<.2})}));
 openShop();D.ch={...c,b0:0,rt:c.ro||0};D.rgs=[];D.atk=null;D.pty=false;D.acc=1;if(c.off)D.off=1;const mn=(c.mn||Object.keys(MENU).filter(k=>S.lv>=MENU[k].lv&&!MENU[k].x&&!S.my?.[k])).filter(k=>MENU[k]&&S.lv>=MENU[k].lv);D.mn=mn;close();render();
 open(`<h2>${c.n}</h2><p>${c.d}</p><p><b>一顆星：</b>${gvGoal(c,0)}</p>${endRow(btn('x','','開始','pri'))}`,true);sf.bell()}
// 每一格：客人、蟑螂、時間
function gvStep(dt){const c=D.ch;gvCust();if(!c||c.over)return;D.clk=Math.min(D.clk,1150);c.b0+=dt;if(!c.sec)c.r=GVS.at(-1).r*(1+c.b0/110);if((D.acc+=c.r*dt)>=1){D.acc-=1;spawn('')}
 if(c.ro&&(c.rt-=dt)<=0){c.rt=c.ro;if(D.roach.length<6)D.roach.push({id:D.id++,x:ri(200,1050),y:ri(340,405),vx:60})}for(const k in S.rdy)if(S.rdy[k]<10)S.rdy[k]=40;
 if(c.sec?c.b0>=c.sec:D.lost>=5){c.over=1;D.pause=true;setTimeout(()=>gvEnd(),0)}}
const gvLeft=()=>{const c=D.ch,s=Math.max(0,Math.ceil(c.sec-c.b0));return c.sec?`剩 ${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`:`走掉 ${D.lost}／5 位`};
const gvHud=()=>{const c=D?.ch;if(!c)return'';const v=gvV(),n=gvSt(c,v,D.serve),nx=c.m=='lost'?c.g[Math.max(0,n-1)]:c.g[Math.min(2,n)];return`<span class="gvh"><b>${gvLeft()}</b>${GVM[c.m][0].replace('不超過','')} ${c.m=='avg'?v.toFixed(1):v}${c.m=='lost'?GVM.lost[1]:'／'+nx}${c.min&&D.serve<c.min?`　服務 ${D.serve}／${c.min}`:''}　${gvS3(n)}</span>${btn('gvq','','放棄')}`};
function gvBack(){if(use3&&W3.bon)W3.setBench(false);const s=gvSnap;gvSnap=null;D=null;S=JSON.parse(s);mySync();lvQ=[];tab='goal';hub()}
function gvEnd(){const c=D.ch,v=gvV(),sv=D.serve,n=gvSt(c,v,sv),lo=D.lost;close();gvBack();const o=(S.ch??={})[c.id]??={s:0,b:null},up=Math.max(0,n-o.s),better=o.b==null||(c.m=='lost'?v<o.b:v>o.b);if((!c.min||sv>=c.min)&&better)o.b=v;o.s=Math.max(o.s,n);o.t=(o.t||0)+1;const cash=up*600;S.cash+=cash;let pk='';if(up&&n==3){S.cp+=2;S.cp2+=2;S.cp3+=2;S.cp4+=2;pk='，四種卡包各 2 包'}
 n?sf.up():sf.bad();if(n)sfx('clap');hub2();save();open(`<div style="text-align:center"><h2>${c.n}</h2><div class="gvb">${[1,2,3].map(i=>`<i class="${i<=n?'on':''}" style="--d:${i*.25}s">★</i>`).join('')}</div><p>${c.min&&sv<c.min?`只服務了 ${sv} 位，至少要 ${c.min} 位才算數。`:n==3?'完美達成！':n?`再${c.m=='lost'?'少走幾位':'加把勁'}，下一顆星是「${gvGoal(c,n)}」。`:`還差一點，第一顆星是「${gvGoal(c,0)}」。`}</p><p><b>${GVM[c.m][0].replace('不超過','')} ${c.m=='avg'?v.toFixed(1):v}${GVM[c.m][1]}</b>${c.m=='serve'?'':`　服務 ${sv} 位`}${c.m=='lost'?'':`　走掉 ${lo} 位`}</p>${up?`<p class="ok"><b>獎金 ${$$(cash)}${pk}</b></p>`:''}${endRow(btn('gvs',c.id,'再挑戰一次'),btn('x','','回店裡','pri'))}</div>`)}
function gvQuit(){if(!D?.ch)return;D.ch.over=1;close();gvBack();toast('挑戰結束，回到你的店。')}
/* 金鏟子評鑑：沒有期限的長期目標 */
const GVK={rest:['好休息室','員工休息時間減半'],sta:['人體工學鞋','員工體力少耗兩成'],pat:['舒服的候位區','客人耐心多一成'],tip:['招牌手藝','親手做的獎金加倍'],rev:['老字號','每筆收入多百分之五']};
const gvRk=()=>S.gk||0,gvReg=()=>Object.values(S.rg||{}).filter(o=>o.s>=5).length;
const GVG=[['銅鏟子',()=>[['服務過的客人',gvC().sv,150],['親手做的漢堡',gvC().hm,20],['挑戰星星',gvStars(),4]]],['銀鏟子',()=>[['店家評價',+rating().toFixed(1),4.2],['一天服務 20 位以上，沒有人走掉',gvC().zero,1],['挑戰星星',gvStars(),10]]],['金鏟子',()=>[['親手做的漢堡',gvC().hm,100],['幫員工改掉壞習慣',gvC().rf,2],['挑戰星星',gvStars(),18]]],['白金鏟子',()=>[['「大排長龍」難度一天最多服務',gvC().hard,75],['五顆心的常客',gvReg(),3],['挑戰星星',gvStars(),26]]],['傳說鏟子',()=>[['店家評價',+rating().toFixed(1),4.7],['無盡尖峰最高紀錄',S.ch?.end?.b||0,55],['挑戰星星',gvStars(),33]]]];
const gvIco=(c='#ffc42b')=>`<svg viewBox="0 0 40 60" aria-hidden="true"><path d="M8 4h24q4 0 4 5l-3 20q-1 5-6 5h-4v20q0 4-3 4t-3-4V34h-4q-5 0-6-5L4 9q0-5 4-5z" fill="${c}" stroke="#2c1613" stroke-width="3"/><path d="M14 11v15M20 11v15M26 11v15" stroke="#2c1613" stroke-width="3" stroke-linecap="round"/></svg>`,GVI=['#c98a4b','#cfd6da','#ffc42b','#bfe6ea','#ff8fb0'];
const gvOkk=()=>{const g=GVG[gvRk()];return!!g&&g[1]().every(x=>x[1]>=x[2])};
function pgGoal(){const r=gvRk(),g=GVG[r],df=gvDf();return`<h2>挑戰</h2><p class="sm">都沒有期限，也不會重置，想玩的時候再玩。</p>
 <div class="gvk"><div class="gvi">${GVI.map((c,i)=>`<span class="${i<r?'on':''}">${gvIco(i<r?c:'#e4dccb')}</span>`).join('')}</div><h3>${g?'金鏟子評鑑：下一級「'+g[0]+'」':'金鏟子評鑑：全部拿到了！'}</h3>${g?g[1]().map(([n,v,m])=>`<div class="cs gvc"><span>${v>=m?'✓ ':''}${n}</span><div class="bar"><i style="width:${Math.min(100,v/m*100)}%;background:${v>=m?'var(--ok)':'var(--mus)'}"></i></div><b>${v}／${m}</b></div>`).join('')+btn('gvup','','領取評鑑，選一個永久加成','pri'+(gvOkk()?' glow':''),!gvOkk()):'<p>整條街都知道，這裡有一間傳說中的速食店。</p>'}${S.pk?.length?`<p class="sm">已有加成：${S.pk.map(k=>`<b>${GVK[k][0]}</b>（${GVK[k][1]}）`).join('、')}</p>`:''}</div>
 <h3 style="margin-top:14px">挑戰關卡　<span class="stars">★</span> ${gvStars()}／${GVS.length*3}</h3><div class="gvg">${GVS.map(c=>{const o=S.ch?.[c.id],l=S.lv<c.lv;return`<button data-a="gvs" data-v="${c.id}" ${l?'disabled':''}><b>${c.n}</b><span>${l?c.lv+' 級解鎖':gvS3(o?.s||0)}</span><small>${o?.b!=null?'最佳 '+(c.m=='avg'?o.b.toFixed(1):o.b)+GVM[c.m][1]:l?'':'還沒挑戰'}</small></button>`}).join('')}</div>
 <h3 style="margin-top:14px">平常營業的難度</h3><p class="sm">隨時可以換，下次開店生效。</p><div class="gvd">${Object.entries(GVD).map(([k,x])=>`<button data-a="gvdf" data-v="${k}" class="${df==k?'on':''}" aria-pressed="${df==k}"><b>${x[0]}</b><span>${x[1]}</span></button>`).join('')}</div>`}
function gvUp(){if(!gvOkk())return;const l=Object.keys(GVK).filter(k=>!S.pk?.includes(k)).slice(0,3),r=gvRk();open(`<div style="text-align:center"><div class="gvy">${gvIco(GVI[r])}</div><h2>評鑑通過，獲得「${GVG[r][0]}」！</h2><p>選一個永久加成。沒選到的之後還有機會。</p></div><div class="sxo">${l.map(k=>`<button data-a="gvpk" data-v="${k}"><b>${GVK[k][0]}</b><span>${GVK[k][1]}</span></button>`).join('')}</div>`);sf.up();sfx('clap')}
function gvPick(k){if(!gvOkk()||S.pk?.includes(k)||!GVK[k])return;(S.pk??=[]).push(k);S.gk=gvRk()+1;close();toast('獲得「'+GVG[S.gk-1][0]+'」，屋頂立起新的獎牌了！','good');if(use3)drawStreet();hub2();save()}
function gvSettle(){if(!gvOn())return;const c=gvC();c.sv+=D.serve;c.hm+=D.hm||0;if(D.serve>=20&&!D.lost)c.zero++;if(gvDf()=='hard')c.hard=Math.max(c.hard,D.serve)}
// 第一次遇到新規則時說明一次
function gvIntro(){if(!gvOn()||S.df||mode!='hub'||dlg.open||!S.staff.length||S.ph!='am')return;S.df='norm';save();open(`<h2>員工現在會累了</h2><p>忙一陣子，員工頭上的體力條會變短，動作也會變慢。按「讓他休息」，他很快就能回來；放著不管，他會累倒，休息更久。</p><p><b>休息時的空缺由你補上。</b>你親手做的漢堡會多拿小費，評分也比較高。</p><p class="sm">想輕鬆看店，可以到「挑戰」分頁把難度改成「悠閒」。</p>${endRow(btn('gvdf','easy','我想要悠閒'),btn('x','','知道了','pri'))}`)}
Object.assign(A,{gvr(i){gvRest(+i)},gvs(id){gvAsk(id)},gvgo(id){gvStart(id)},gvq(){D.pause=true;open(`<h2>放棄這次挑戰？</h2><p>這次的成績不會記錄，會直接回到你的店。</p>${endRow(btn('gvno','','繼續挑戰','pri'),btn('gvyes','','放棄'))}`,true)},gvno(){close();if(D)D.pause=false;render()},gvyes(){gvQuit()},gvup(){gvUp()},gvpk(k){gvPick(k)},gvdf(k){S.df=k;close();toast('難度改成「'+GVD[k][0]+'」。','good');hub2();save()}});
