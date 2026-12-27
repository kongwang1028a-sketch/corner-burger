/* ========= 吐槽播報與自動試玩 ========= */
// 一男一女搭檔。A 女 B 男，用 / 分句；{n} 會換成名字
const ROL=[
[/^(.+?)累壞了/,['A{n}累倒了！/B他有說什麼嗎？/A他說，老闆，換你了。','B{n}去休息了。/A誰批准的？/B他的腳。']],
[/^(.+?)休息夠了/,['A{n}回來了，精神很好！/B他剛剛在幹嘛？/A跟牆壁聊天。']],
[/^(.+?)又在滑手機/,['A{n}又在滑手機了！/B這關真的很難嘛。/A他的工作是上班！/B喔，那關更難。','A手機，放下！/B他說再一分鐘。/A他昨天也這樣說。','A{n}在幹嘛？/B看起來很認真。/A認真什麼？/B……認真破關。','B欸，{n}的手機幾趴？/A關你什麼事？/B快沒電的話，我們就有救了。']],
[/^(.+?)偷吃了一份(.+?)。/,['A{n}，嘴巴張開。/B他說他沒吃。/A那你在嚼什麼？','A{m}又少了一份。/B有老鼠嗎？/A有，會打卡上班的那種。','B{n}說他在幫客人試毒。/A試幾份了？/B他說樣本數還不夠。','A連{m}都要偷吃？/B沒煮過的耶。/A……好，我有點尊敬他了。']],
[/^(.+?)遲到了 (\d+) 分鐘/,['A{n}到了！遲到{m}分鐘。/B他有說原因嗎？/A他說，早安。','B{n}進來了，用跑的。/A從哪裡開始跑？/B門口。']],
[/跑到櫃台抱怨/,['A他說不喜歡這張卡。/B那漢堡呢？/A吃完了。/B喔，那就是滿意。','A又一個來退卡的。/B我們是賣漢堡的吧？/A我也越來越不確定了。','B先生，卡片是隨機的。/A他說他的人生也是。/B……給他換一張吧。']],
[/滿意地走了/,['A換一張，他就笑了。/B人類，真好哄。','B他笑了！/A快，趁他還沒反悔。']],
[/他還是不滿意/,['A換了，還是不滿意。/B他到底想要什麼？/A愛吧。']],
[/砸走了|自己走掉了/,['A人走了！/B店裡在鼓掌耶。/A這算客訴處理嗎？/B算，很有效率。']],
[/等不下去/,['A啊，走了一個。/B沒關係，還有。/A又走一個。/B……沒關係。','B他等了多久？/A久到他開始想念自己的廚房。']],
[/稽查/,['A稽查員來過了！/B有發現什麼嗎？/A別問，笑就對了。']],
[/蟑螂/,['A有蟑螂！/B牠有取號嗎？/A現在是開玩笑的時候嗎！']],
[/抽到 (SSR|UR)/,['A哇！抽到稀有的！/B全店都圍過去了。/A那誰在顧煎台？/B……沒有人。']],
[/送到了$/,['A急叫的貨到了。/B多少錢？/A你不會想知道的。']],
[/解鎖成就/,['A解鎖成就！/B我們做了什麼？/A不知道，先拍手。']],
[/任務完成/,['A任務完成！/B老闆今天有在做事耶。/A噓，他聽得到。']],
[/^新面孔：(.+?)走進店裡/,['A新客人，{n}！/B快，推最正常的員工出去。/A……我們有嗎？']],
[/不再進客/,['A八點，打烊了！/B終於。/A店裡還有人。/B喔不。']],
[/抱怨了一整天/,['A有人抱怨了一整天。/B抱怨什麼？/A抱怨大家都在抱怨。']],
[/受不了，離職了/,['A有人離職了……/B是因為薪水嗎？/A他說，是因為我們兩個很吵。']],
[/現金不夠/,['A錢不夠了。/B那怎麼辦？/A從你的主持費扣。']]];
const ROI=['B現在好安靜。/A你不要講！/B什麼？/A每次講完就會爆單。','A你覺得老闆為什麼穿聖誕老人裝？/B因為送餐也算送禮物。/A那帳單呢？/B……也是驚喜。','B這家店評價幾顆星？/A{s}顆。/B零點幾那顆，看起來很可憐。','A你看那個煎台。/B怎麼了？/A它是這間店最認真的員工。','B我餓了。/A你沒有嘴巴。/B所以才餓啊。','A如果你是客人，你會點什麼？/B點外送。/A……點別家的？/B我沒說喔。','B隔壁咕咕霸生意好像也不錯。/A不要看隔壁！/B我只是路過，用眼神路過。','A店裡現在有{c}個客人。/B他們知道我們在講話嗎？/A希望不知道。'];
const ROD={am:['A早安，第{d}天！/B今天會順利嗎？/A你昨天也這樣問。/B所以才要再問一次。'],op:['A開店了！/B深呼吸。/A你沒有肺。/B謝謝提醒喔。'],cl:['A收工，開始打掃。/B地板是誰弄的？/A大家。/B大家是誰？/A別問了，拖就對了。'],pm:['A結帳！今天服務{v}位客人。/B走掉幾位？/A{l}位。/B我們還是聊聊那{v}位吧。']};
const RO={on:0,q:[],busy:0,ix:{},cd:{},last:0},AUT={on:0,t:0,st:0,id:0,wd:0,m:''};
const roVs=()=>{try{const v=speechSynthesis.getVoices().filter(v=>/^zh|^cmn/i.test(v.lang)&&!/HK|yue/i.test(v.lang)),tw=v.filter(x=>/TW|Hant/i.test(x.lang)),l=tw.length?tw:v,nat=l.filter(x=>/Natural|Online/i.test(x.name)),p=nat.length?nat:l,f=p.find(x=>/HsiaoChen|HsiaoYu|Xiaoxiao|Hanhan|Mei-?Jia|Yating/i.test(x.name))||p[0],m=p.find(x=>/YunJhe|Yunxi|Yunyang|Zhiwei/i.test(x.name))||p.find(x=>x!=f)||f;return{f,m,n:nat.length}}catch{return{}}};
const roKind=()=>{const v=roVs();return v.n?'自然語音，聲音很像真人。':v.f?'電腦內建語音，比較像機器人。用 Microsoft Edge 開會自然很多。':'這個瀏覽器沒有中文語音，只會顯示字幕。用 Microsoft Edge 開就有聲音。'};
function roShow(w,t){let e=$('#rosub');if(!e){e=document.createElement('div');e.id='rosub';document.body.append(e)}e.className=w=='B'?'b on':'on';e.textContent=t}
const roPos=()=>{const st=$('#stage'),r=st&&!st.hidden?st.getBoundingClientRect():null,t=r&&r.height?Math.max(4,r.top+50):110;for(const[i,o]of[['#auc',0],['#rosub',46]]){const e=$(i);if(e){e.style.top=t+o+'px';if(i=='#rosub'){e.style.left=(r&&r.height?r.left+r.width/2:innerWidth/2)+'px';e.style.maxWidth=(r&&r.height?r.width:innerWidth)-24+'px'}}}};
const roHide=()=>$('#rosub')?.classList.remove('on');
function roNext(){if(!RO.on||!RO.q.length){RO.busy=0;RO.last=Date.now();setTimeout(()=>{if(!RO.busy)roHide()},1300);return}
 RO.busy=1;const l=RO.q.shift(),w=l[0],t=l.slice(1),V=roVs(),vo=w=='B'?V.m:V.f;roShow(w,t);let done=0;const go=()=>{if(done)return;done=1;clearTimeout(tm);setTimeout(roNext,90)},tm=setTimeout(go,vo?t.length*420+4500:t.length*170+900);
 if(vo){try{const u=new SpeechSynthesisUtterance(t);RO.u=u;u.voice=vo;u.lang=vo.lang;u.rate=(w=='B'?1.04:1.14)+(/！$/.test(t)?.08:0);u.pitch=(w=='B'?.96:1.06)+(/？$/.test(t)?.08:0);let st=0;const rd=()=>{if(!done){clearTimeout(tm);setTimeout(go,t.length*170+700)}};u.onstart=()=>{st=1;RO.mute=0};u.onend=()=>{if(st)go();else{if(!RO.mute){RO.mute=1;toast('聲音沒有播出來，看看這個分頁是不是被靜音了。先用字幕吐槽。')}rd()}};u.onerror=rd;speechSynthesis.speak(u)}catch{setTimeout(go,t.length*170+700)}}}
function roSay(l,k,o={}){if(!RO.on)return;const i=RO.ix[k]=RO.ix[k]==null?ri(0,l.length-1):(RO.ix[k]+1)%l.length,x={d:S?.day,s:S?rating().toFixed(1):'',c:D?.cust?.filter(c=>c.st!='out').length??0,v:D?.serve??S?.hist?.at(-1)?.n??0,l:D?.lost??0,...o};RO.q.push(...l[i].replace(/\{(\w)\}/g,(a,k)=>x[k]??'').split('/'));if(!RO.busy)roNext()}
function roHear(t){if(!RO.on)return;const i=ROL.findIndex(r=>r[0].test(t));if(i<0||RO.busy||RO.cd[i]>Date.now())return;RO.cd[i]=Date.now()+14000;const m=t.match(ROL[i][0]);roSay(ROL[i][1],i,{n:(m[1]||'').replace(/[「」]/g,' '),m:m[2]})}
const roStop=()=>{RO.q=[];RO.busy=0;try{speechSynthesis.cancel()}catch{}roHide()};
function roSet(on){RO.on=on?1:0;roStop();if(on){RO.last=Date.now();roSay(['A各位觀眾好，我們是你的吐槽播報員。/B今天也沒有人請我們來。/A但我們還是來了！'],'hi')}auChip()}
setInterval(()=>{if(RO.on&&!RO.busy&&mode=='open'&&D&&!D.pause&&!document.hidden&&Date.now()-RO.last>16000)roSay(ROI,'idle')},1000);
try{speechSynthesis.getVoices();speechSynthesis.addEventListener?.('voiceschanged',()=>{const e=$('#rok');if(e)e.textContent=roKind()})}catch{}
function auChip(){let e=$('#auc');if(!RO.on&&!AUT.on){e?.remove();return}if(!e){e=document.createElement('div');e.id='auc';document.body.append(e)}e.innerHTML=(AUT.on?btn('aut','','停止自動玩','pri'):'')+btn('rot','',RO.on?'吐槽：開':'吐槽：關')}
// 自動試玩：店裡缺人就補一組有個性的員工
function auSet(on){AUT.on=on?1:0;clearInterval(AUT.id);if(!on){auChip();toast('換你接手。');return}
 if(!S||mode=='title'){let ok=0;try{const t=store.get();if(t){load(t);ok=1}}catch{}if(!ok)S=null}
 if(!S||(mode!='open'&&mode!='closing')){const pm=S?.ph=='pm';dvReady(10,{ph:pm?'pm':'am'})}
 const n=SLOTS[S.lv];for(const[r,t]of[['cook','fast'],['cash','glut'],['floor','cute'],['clean','phone'],['cook','late']])if(S.staff.length<n&&S.staff.filter(e=>e.role==r).length<(r=='cook'&&t=='late'?2:1)){const e=cand(1);e.role=r;e.tr=t;sxI(e);S.staff.push(e)}
 S.up.grill=UP.grill.c.length;S.up.fry=UP.fry.c.length;S.up.drink=1;if(mode=='hub')hub2();
 AUT.st=0;AUT.m='';AUT.wd=0;AUT.id=setInterval(()=>{try{auTick()}catch(e){console.error(e)}},900);close();auChip();roSet(1);save()}
const auP=k=>{if(S.ph=='am'||k!='prep'){tab=k;hub2();$('#tb .on')?.scrollIntoView({block:'nearest',inline:'center'})}};
function auTick(){if(!AUT.on||document.hidden)return;if(mode=='title'){auSet(0);return}
 if(dlg.open){if(++AUT.wd<4)return;const b=[...dlg.querySelectorAll('button:not([disabled])')],f=a=>b.find(x=>x.dataset.a==a);AUT.dl=(AUT.dl||0)+1;const x=AUT.dl>8?null:f('sxa')||f('sxl')||f('cswap')||(AUT.dl<3&&b.find(x=>/丟東西趕走/.test(x.textContent)))||b.find(x=>x.dataset.a=='x')||b.find(x=>x.classList.contains('pri'))||b.at(-1);AUT.wd=0;if(x)x.click();else{AUT.dl=0;dvStop();close()}return}
 AUT.wd=0;AUT.dl=0;const k=mode+(S.ph||'');if(AUT.m!=k){AUT.m=k;AUT.st=0;if(mode=='hub'&&S.ph=='am')roSay(ROD.am,'am');if(mode=='open')roSay(ROD.op,'op');if(mode=='closing')roSay(ROD.cl,'cl')}
 const st=AUT.st++;
 if(mode=='closing'){if(st==2)A.mopall();['tab','oil','bin','wipe'].forEach((c,i)=>{if(st==4+i*2&&!D.ck[c])A.ck(c)});if(st==13)roSay(ROD.pm,'pm');if(st>=14)A.lock();return}
 if(mode=='hub'){if(S.ph=='pm'){if(st==1)auP('up');if(st==3||st==5){const u=['grill','fry','drink','table','ac','decor','fridge'].find(k=>UP[k].c[upg(k)]&&S.cash>UP[k].c[upg(k)]+2500);if(u)A.upg(u)}if(st>=8)A.sleep();return}
  if(st==1)auP('staff');const bad=FL('staffx')?S.staff.filter(e=>sxBad(e)&&e.tk!=S.day)[0]:0;if(st>=3&&st<9&&bad){sxTalk(bad.id);if(AUT.tk==bad.id+S.day)AUT.st=9;AUT.tk=bad.id+S.day;return}if(st<9&&bad)return;if(st<9)AUT.st=9;
  const o=AUT.st-10;AUT.st=Math.max(AUT.st,10);if(o==0)auP('prep');if(o==2)A.buyall();if(o==4)A.prepall();if(o==5&&S.cbon&&SER.reduce((t,x)=>t+S[x.k],0)<20&&S.cash>1500)A.cbuy(10);if(o>=7)A.openshop();return}
 if(mode!='open'||!D||D.pause)return;
 const T=[...document.querySelectorAll('#tasks button:not([disabled])')],w=T.find(b=>b.dataset.a=='sxw');AUT.sw=w?(AUT.sw||0)+1:0;const b=(AUT.sw>5&&w)||T.find(b=>['gripe','job','rst'].includes(b.dataset.a)||b.dataset.a=='gvr'&&b.classList.contains('glow'))||(st%25==24&&T.find(b=>b.dataset.a=='rgk'));if(b)return b.click();
 if(D.pos.pay)return A.chg(D.pos.pay.g-D.pos.pay.d);const c=D.cust.find(c=>c.st=='q');if(c&&c.x==400&&D.tk.length<9&&D.cust.filter(c=>c.st=='q').length>1&&c.o.every(canMake)&&!D.pos.e.length){render();if(D.posId==c.id){c.o.forEach(k=>A.key(k));A.ok()}}}
Object.assign(A,{aut(){auSet(!AUT.on)},rot(){roSet(!RO.on);if(dlg.open&&$('.dvp'))dvPanel()},rotry(){RO.on=1;roStop();auChip();roSay(['A試音，試音。聽得到嗎？/B聽得到。/A我是問觀眾啦。'],'try')}});
