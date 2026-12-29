/* ========= 開發版：測試面板 ========= */
const DVL=[
 ['battle','卡牌對戰','用自己的卡組五張牌，跟街坊比大小。',['先看這回合比哪一項，再出牌','試試「換題目」和系列相剋','贏一場，確認有拿到獎金和卡包','按「調整牌組」換掉一張卡'],1],
 ['pet','店寵物','領養一隻動物，在店裡走動幫忙。',['挑一隻領養、取名字','餵食、摸摸、玩球、洗澡各一次','開店後看牠在店裡走動，點牠會有反應','貓抓蟑螂、狗迎賓、兔子加分、鸚鵡拉客'],2],
 ['ride','外送騎車','騎機車閃障礙，把餐點趁熱送到。',['左右滑或按箭頭換車道','撞到東西，餐點會變涼','經過黃色光圈時要在右邊車道才送得到','三家送完看結算'],3],
 ['drive','得來速','開車的客人從窗口點餐。',['車子停在店右側窗口後，按「得來速點餐」','對講機有雜音，選出正確的餐點','餐點做好後送到車窗，越快小費越多'],4],
 ['market','夜市擺攤','晚上推車去夜市賣炸物。',['點食材下鍋，變金黃色再撈','裝袋後撒上客人要的粉','拿給客人，連續做對有加成'],2],
 ['contest','廚藝大賽','跟三位老闆比賽做漢堡。',['看主題和評審口味','限時組出一個漢堡','抓準火候按三次','看評分和名次'],4],
 ['party','生日派對','替小朋友包場辦生日會。',['在「活動」接下預約、挑主題','開店後下午一點，壽星和朋友會進來','把派對套餐做好送過去','吹蠟燭：把火全部點熄'],3],
 ['staffx','員工技能與個性','每位員工有個性，升級能學技能。',['在「員工」看個性和經驗值','跟員工聊聊，選一個回應','升級後從兩個技能挑一個','雇一位紅色標籤（負面個性）的人，看他上班出狀況','跟他選「好好談」的選項 4 次，改掉壞習慣'],3],
 ['branch','開分店','在別的地方開第二家、第三家店。',['選地點開分店','設定定價和主打餐點、派店長','按「巡店」找出三個問題','睡一晚，看早報的分店收入'],7],
 ['farm','後山農場與打獵','種菜、養雞養牛、上山打獵，收成做成限定漢堡。',['點一塊地走過去鋤地、播種、澆水，手指滑過去可以連做','收成後到「倉庫」送廚房，或賣掉','去打獵：按住拉弓、放開射箭，別射到保育類','開店後按左邊「去後山」，看店裡有沒有繼續營業','睡一晚，看作物有沒有長大'],3],
 ['photo','拍照模式','幫店裡或街上拍照留念。',['換濾鏡、相框、姿勢','轉動鏡頭找角度','按快門，存下照片','看相簿'],1],
 ['goal','挑戰與難度','員工會累、三種難度、12 個挑戰關卡和金鏟子評鑑。',['開店後看員工頭上的體力條，按「讓他休息」','自己做漢堡，看有沒有多拿小費','在「挑戰」分頁玩一關，結束後確認原本的店沒變','把難度換成悠閒和大排長龍各玩一天'],2]];
const DVK='corner-burger-dev-panel';let DVF={f:{},r:{},n:{}};try{Object.assign(DVF,JSON.parse(localStorage.getItem(DVK)||'{}'))}catch{}
const dvSv=()=>{try{localStorage.setItem(DVK,JSON.stringify(DVF))}catch{}};FL=k=>DVF.f[k]!==0;
const dvS=()=>{const v=S.dv??={};v.bt??={};v.rd??={best:0};v.mk??={best:0,lv:1};v.ct??={n:0,w:0};v.br??=[];return v};
const dvBtn=(a,v,t,c,d)=>btn(a,v,t,c,d);
let dvO='';
function dvPanel(){dvStop();const n=DVL.filter(d=>DVF.r[d[0]]).length;open(`<div class="dvp"><h2>開發版測試面板</h2><p class="sm">這裡的存檔和正式版分開，怎麼玩都不會影響原本的進度。已標記 ${n}／${DVL.length} 項。</p>
 <div class="dvi"><h3 style="margin:0">讓遊戲自己玩</h3><p class="sm">自動備料、開店、打烊，一天接一天玩下去，旁邊有兩位主持人吐槽。<br><span id="rok">${roKind()}</span></p><div class="row">${btn('aut','',AUT.on?'停止自動玩':'開始自動玩＋吐槽','pri')}${btn('rot','',RO.on?'吐槽：開':'吐槽：關')}${btn('rotry','','試聽')}</div></div>
 <div class="dvl">${DVL.map(([k,t,d,st],i)=>{const r=DVF.r[k],on=FL(k),o=dvO==k;return`<div class="dvi ${r=='ok'?'ok':r=='ng'?'ng':''}"><button data-a="dvo" data-v="${k}" class="dvh" aria-expanded="${o}"><b>${i+1}. ${t}</b><span>${r=='ok'?'沒問題':r=='ng'?'有問題':on?'':'已關閉'}</span></button><p class="sm">${d}</p><div class="row">${btn('dvgo',k,'直接體驗','pri',!on)}${btn('dvo',k,o?'收起':'怎麼測')}</div>${o?`<ol>${st.map(x=>`<li>${x}</li>`).join('')}</ol><div class="row">${btn('dvr',k+':ok','沒問題',r=='ok'?'on':'')}${btn('dvr',k+':ng','有問題',r=='ng'?'on':'')}${btn('dvf',k,on?'關閉這個功能':'開啟這個功能')}</div>${r=='ng'?`<input class="dvn" data-k="${k}" maxlength="80" aria-label="${t}的問題" placeholder="寫下哪裡怪怪的" value="${esc(DVF.n[k]||'')}">`:''}`:''}</div>`}).join('')}</div>
 <h3>測試工具</h3><div class="row">${btn('dvt','cash','＋$10,000')}${btn('dvt','lv','升 1 級')}${btn('dvt','max','升到 10 級')}${btn('dvt','ap','體力補滿')}${btn('dvt','stock','食材補滿')}${btn('dvt','cards','隨機拿 20 張卡')}${btn('dvt','talk','員工可再聊一次')}${btn('dvt','day','直接到隔天')}${btn('dvt','night','跳到晚上')}${btn('hmo','','新人物試看')}</div>
 ${endRow(btn('dvc','','複製測試結果'),btn('x','','關閉','pri'))}</div>`)}
document.addEventListener('input',e=>{const k=e.target.dataset?.k;if(k&&e.target.classList.contains('dvn')){DVF.n[k]=e.target.value;dvSv()}});
// 沒有存檔就開一家測試店；等級、錢、食材不夠就補
function dvReady(lv,o={}){dvStop();lvQ=[];if(!S)fresh('開發測試店');S.tut=0;if(S.lv<lv){S.lv=lv;S.xp=Math.max(S.xp,XP[lv-1])}S.cash=Math.max(S.cash,o.cash||8000);S.day=Math.max(3,S.day);S.ap=Math.max(S.ap,5);S.rq=[];
 if(mode=='open'||mode=='closing'){D=null;S.ph=o.ph||'am'}if(o.ph)S.ph=o.ph;if(S.ph=='am')S.clk=Math.min(S.clk,600);mySync();cmInit();if(!S.q||!S.qw)qNew();dvS();tab=o.tab||(S.ph=='pm'?'rev':'prep');close();hub();lvQ=[];if(o.tab)setTimeout(()=>{const b=$('#tb');if(!b||mode!='hub')return;b.scrollIntoView({block:'start'});const n=b.querySelector('.on');if(n)b.scrollLeft=n.offsetLeft-b.clientWidth/2+n.offsetWidth/2},60)}
const dvStock=()=>{for(const k of inUse()){S.rdy[k]=Math.max(S.rdy[k],40);S.raw[k]=Math.max(S.raw[k],24)}};
function dvOpen(){dvStock();S.ph='am';S.clk=600;S.ev='none';S.wx='sun';openShop();close()}
function dvCards(n){for(let i=0;i<n;i++){const c=cDraw(0,ri(0,SER.length-1));S.cards[c]=(S.cards[c]||0)+1}cAch()}
const DVGO={
 battle(){dvReady(1);if(cOwn()<12)dvCards(16);dvBtHome()},
 pet(){dvReady(2,{tab:'pet',ph:'am'})},
 ride(){dvReady(3);dvRide()},
 drive(){dvReady(4);S.up.drive=1;dvOpen();D.carT=1;if(use3)W3.focusTo(5);toast('第一台車馬上就到，看店的右邊。')},
 market(){dvReady(2,{ph:'pm'});dvMk()},
 contest(){dvReady(4);dvCt()},
 party(){dvReady(3,{ph:'am'});if(upg('table')<1)S.up.table=1;if(!dvS().pt)dvPtMake();dvPtDlg()},
 staffx(){dvReady(Math.max(4,SLOTS.findIndex(n=>n>=5)),{tab:'staff',ph:'am'});if(!S.staff.length){for(const r of['cook','floor']){const e=cand(1);e.role=r;S.staff.push(e)}}for(const e of S.staff){sxI(e);if(e.xl<2&&!e.sks.length){e.xe=SXT[1];sxUp(e)}}if(!S.staff.some(sxBad)){const e=cand(1);sxI(e);e.tr='phone';e.rf=0;e.role='clean';S.staff.push(e)}while(S.cand.length<3)S.cand.push(cand());S.cand.forEach((e,i)=>{sxI(e);if(i<2&&!sxBad(e)){e.tr=SXN.filter(k=>!S.cand.some(c=>c.tr==k)&&k!='phone')[ri(0,3)];e.rf=0}});hub2();save()},
 branch(){dvReady(7,{tab:'br',cash:20000})},
 farm(){dvReady(3,{tab:'fm',ph:'am'});dvFm()},
 photo(){dvReady(1);dvPh()},
 goal(){dvReady(10,{tab:'goal',ph:'am'});S.df??='norm';hub2();save()}};
const DVT={cash(){S.cash+=10000},lv(){if(S.lv<10){S.lv++;S.xp=Math.max(S.xp,XP[S.lv-1])}},max(){S.lv=10;S.xp=Math.max(S.xp,XP[9])},ap(){S.ap=9},stock(){dvStock()},cards(){dvCards(20)},day(){if(S.ph=='am')S.ph='pm';sleep();return 1},talk(){for(const e of S.staff)e.tk=0},night(){S.ph='pm';tab='rev';hub()}};
function dvTool(k){if(!S||mode!='hub')dvReady(1);const r=DVT[k]();if(!r){hub2();save();dvPanel()}toast({cash:'現金加了 $10,000。',lv:'現在 '+S.lv+' 級。',max:'已經 10 級。',ap:'體力補滿了。',stock:'食材補滿了。',cards:'拿到 20 張卡。',talk:'每位員工今天都可以再聊一次。',day:'隔天了。',night:'現在是晚上。'}[k],'good')}
function dvCopy(){const t='【街角速食店 開發版測試結果】\n'+DVL.map(([k,n],i)=>`${i+1}. ${n}：${DVF.r[k]=='ok'?'沒問題':DVF.r[k]=='ng'?'有問題'+(DVF.n[k]?'，'+DVF.n[k]:''):'還沒測'}`).join('\n');const f=()=>{open(`<h2>測試結果</h2><p class="sm">長按全選，複製後貼給我。</p><textarea rows="12" readonly>${esc(t)}</textarea>${endRow(btn('dvp','','回測試面板','pri'))}`);$('#dlg textarea')?.select()};try{navigator.clipboard.writeText(t).then(()=>toast('複製好了，直接貼給我就行。','good'),f)}catch{f()}}
/* 活動分頁 */
function pgEv(){const v=dvS(),pm=S.ph=='pm',it=(k,h,d,b)=>FL(k)?`<div class="it"><h3>${h}</h3><span class="sm">${d}</span>${b}</div>`:'',lk=(n,b)=>S.lv<n?`<b>${n} 級解鎖</b>`:b;
 return`<h2>活動</h2><p class="sm" style="margin-bottom:10px">開店以外也能賺錢、打響名號。</p><div class="hg">${
 it('party','生日派對包場',v.pt?`已接下 ${esc(v.pt.n)} 的 ${v.pt.a} 歲生日會，${pm?'明天':'今天'}下午一點到。`:'有家長想包場辦生日會，套餐多、時間趕，酬勞也高。',lk(3,btn('ptd','',v.pt?'看預約':'接預約','teal')))}${
 it('contest','廚藝大賽',`跟三位老闆同台較量。目前 ${v.ct.w} 座獎盃。報名費 $300、1 點體力。`,lk(4,btn('ctg','','報名','teal',S.cash<300||S.ap<1)))}${
 it('ride','外送騎車',`自己騎車送三家，趁熱送到小費多。最高紀錄 ${$$(v.rd.best)}。花 1 點體力。`,lk(3,btn('rdg','','出發','teal',S.ap<1)))}${
 it('market','夜市擺攤',`晚上推車去賣炸物。最高紀錄 ${$$(v.mk.best)}。花 1 點體力。`,lk(2,pm?btn('mkg','','去擺攤','teal',S.ap<1):'<b>打烊後才能去</b>'))}${
 it('battle','卡牌對戰','帶五張卡去跟街坊較量，每位對手每天有一次獎勵。',btn('bth','','找人對戰','teal'))}${
 it('photo','拍照模式','幫店面或街景拍張照，可以存下來。',btn('phg','','開始拍照','teal'))}</div>`}
