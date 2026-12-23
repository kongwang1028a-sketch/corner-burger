/* ========= 常客 ========= */
const RH=[0,6,16,30,48,70],RG=[
{k:'zhu',f:1,n:'阿珠姨',j:'菜市場攤販',lv:1,cs:1,u:['classic','fries'],pk:'生菜、洋蔥、馬鈴薯、酸黃瓜進貨打 8 折',look:{sk:SK[1],hc:'#4b2b1a',hr:5,sh:'#d8588a',pt:'#4a3a32',o:'dress'},
 c:[['今天高麗菜漲到我都不敢看價錢。你說客人會不會罵我？',['您的菜新鮮，貴一點也值得',2,'哎唷，嘴這麼甜，等等多給你一把蔥。'],['大家都漲，沒辦法',1,'也是啦，天氣又不是我在管的。'],['那我改去別攤買',0,'你去啊，看誰的比較水。']],['我女兒叫我早點退休，你覺得咧？',['您開心最重要，想賣就賣',2,'對嘛！我在家會閒到生病。'],['退休可以出國玩',1,'出國誰幫我顧攤啦。'],['應該要聽女兒的',0,'你們年輕人都一國的。']]],
 s:['阿珠姨把漢堡裡的生菜抽出來，對著燈看了很久。「這葉子可以，沒有偷工減料。」她把葉子放回去，才開始吃。','阿珠姨說，她年輕時想開麵店，招牌都做好了，後來丈夫生病，招牌就拿去當菜攤的桌板。「還在用喔，很耐。」','阿珠姨搬來一塊舊木板，翻過來，背面是褪色的「阿珠麵店」。「放你店裡。我看你做，就像我也開成了。」從今天起，她用自己人的價錢供菜給你。']},
{k:'zhe',n:'小哲',j:'國中生',lv:1,cs:0,u:['crispy','fries','cola'],pk:'每天早上送你 1 包聯名卡',look:{sk:SK[0],hc:'#171717',hr:0,sh:'#fdfdfb',pt:'#2c3a5c',o:'uniform',gl:1},
 c:[['老闆，你覺得機兵的駕駛員會不會怕？',['會怕還是出擊，才厲害',2,'對！第八集就是這樣演的！'],['應該不會吧',1,'嗯……我覺得有一點點會。'],['那是動畫而已',0,'喔。']],['數學考 58 分，要不要跟我媽說？',['說吧，順便說下次的計畫',2,'好，那我先把計畫想出來。'],['等她心情好再說',1,'她心情好的時候不多耶。'],['把考卷藏起來',0,'上次藏冰箱被找到了。']]],
 s:['小哲數了三次零錢才點餐，剛好差五塊。你幫他補上。他很小聲地說：「我明天還。」隔天早上，櫃台上真的有一枚五元硬幣。','小哲說他在班上沒什麼人可以聊卡片。今天他帶了一個同學來，兩個人為了哪台機兵比較強，吵了整整一份薯條的時間。','小哲跟同學組了「卡片研究社」，社員七個，社辦暫定是你們家二號桌。他們說好，每天一起湊一包卡送給老闆。']},
{k:'fu',n:'福伯',j:'里長',lv:1,cs:0,u:['classic','cola'],pk:'對手派人來搗亂的機會減半',look:{sk:SK[2],hc:'#a9a29b',hr:3,sh:'#4a7a5a',pt:'#4a3a32',o:'vest'},
 c:[['路口那盞燈壞了三個禮拜，我每天打電話，他們會不會嫌我煩？',['您繼續打，我也幫忙打',2,'好！兩個人一起煩，效果加倍。'],['應該快修好了吧',1,'他們上禮拜也是這樣說。'],['壞了就繞路走',0,'繞路？這是我的里耶。']],['里民大會，你覺得要準備什麼點心？',['薯條，大家邊吃邊講比較不會吵架',2,'高招！嘴巴塞住就不會吵了。'],['水果吧',1,'每年都水果，每年都吵架。'],['不用準備吧',0,'沒點心就沒人來啦。']]],
 s:['福伯遞來一張名片，上面寫「里長」，下面手寫一行：「有事打給我，沒事也可以。」他說印的時候忘了加，只好一張一張寫。','福伯今天沒有巡邏，坐在窗邊看街。「三十年前這條街晚上是黑的。現在有你們這些店亮著，我走路都不用帶手電筒。」','福伯在里民公布欄貼了張告示：「本街店家，里長每日巡視。」他拍拍胸口說：「誰再來你店裡放蟑螂，先問過我。」']},
{k:'wei',f:1,n:'維維',j:'廣告公司上班族',lv:2,cs:1,u:['crispy','tea'],pk:'所有客人的耐心多 8%',look:{sk:SK[3],hc:'#7a4a22',hr:2,sh:'#4a5a8a',pt:'#2f2f35',o:'suit'},
 c:[['客戶說「感覺不太對」，但說不出哪裡不對。怎麼辦？',['先吃飯，回去放三個版本給他選',2,'你要不要來我們公司上班？'],['再改一次看看',1,'這已經是第九版了。'],['跟他說你才不對',0,'我每天都在心裡說。']],['我已經連續加班十二天了。',['那你今天坐久一點，我不催',2,'……謝謝。你是今天第一個對我說這種話的人。'],['加班費應該不少？',1,'哈哈哈哈哈。沒有那種東西。'],['年輕就是要拚',0,'你跟我主管講的一模一樣。']]],
 s:['維維邊吃邊開視訊會議，鏡頭只拍到額頭。掛掉以後她嘆了口氣：「剛才那三分鐘，是我今天唯一吃到熱的東西。」','維維說她小時候想當插畫家。她在餐巾紙上畫了你煎肉的樣子，把鍋鏟畫得像一把劍。你把它貼在收銀機旁邊。','維維換工作了，新公司六點準時下班。她幫你畫了一排等候區的小插畫，客人看著看著就笑了，等起來也不覺得久。']},
{k:'qing',f:1,n:'小晴',j:'夜班護理師',lv:2,cs:1,u:['nugget','tea'],pk:'每天的體力多 1 點',look:{sk:SK[0],hc:'#2a1a14',hr:6,sh:'#8fc8d8',pt:'#33415c',o:'shirt'},
 c:[['我剛下班，現在算早餐還是晚餐？',['算你辛苦了的那一餐',2,'那我以後每天都要吃這餐。'],['算午餐，取中間',1,'很公平，我接受。'],['隨便啦都一樣',0,'嗯，反正都是雞塊。']],['你有沒有好好睡覺？黑眼圈很重喔。',['被你發現了，今天會早點睡',2,'這才對。我會問的喔。'],['開店哪有時間睡',1,'每個來急診的人都這樣講。'],['你的比較重',0,'……我去照一下鏡子。']]],
 s:['小晴吃到一半睡著了，手裡還拿著雞塊。你把音樂關小聲。二十分鐘後她驚醒，第一句話是：「幾號床按鈴？」','小晴說，昨晚有位老先生出院，臨走前握著她的手說謝謝。「就那一句，我大概可以再撐半年。」','小晴送你一個小急救箱，裡面放了貼紙，每一格都寫著用法。最後一格寫：「累了就休息。這是護理師的命令。」']},
{k:'ke',n:'老K',j:'計程車司機',lv:3,cs:0,u:['double','cola'],pk:'每天多載大約 2 位客人來',look:{sk:SK[2],hc:'#171717',hr:3,sh:'#e0a020',pt:'#33415c',o:'shirt',hat:'cap',htc:'#2f2f35'},
 c:[['剛剛載到一個客人，上車就說「跟著前面那台車」！',['結果呢？',2,'結果前面那台是他老婆叫的車，他忘了帶手機。'],['好像電影',1,'對吧！我等這句話等了二十年。'],['你有超速嗎',0,'當然沒有，我很守法的。']],['導航叫我左轉，我偏要右轉，結果快了五分鐘。',['還是老司機厲害',2,'哈！機器哪知道那條巷子有賣豆花。'],['運氣好吧',1,'開三十年，叫經驗啦。'],['下次還是聽導航',0,'它又沒有考過執照。']]],
 s:['老K把車停在門口，後座放著一個布偶。「客人忘了拿，三年了。我想說哪天他又上我的車。」','老K說，他最喜歡載深夜回家的人。「他們上車都很累，下車的時候會說謝謝。我一天就等那幾句。」','那個布偶的主人找到了，是個已經上小學的女生。老K高興得在車裡放了一疊你們的菜單。「現在每個客人上車，我都問他吃飯沒。」']},
{k:'mi',f:1,n:'米米',j:'美食部落客',lv:4,cs:1,u:['teriyaki','shake'],pk:'每天幫你宣傳，人氣持續增加',look:{sk:SK[3],hc:'#c2557a',hr:1,sh:'#7b4b94',pt:'#2f2f35',o:'dress',gl:1},
 c:[['照片要拍漢堡切面，還是拍整顆？',['拍咬一口的，比較誠實',2,'天啊，標題有了：「誠實的一口」。'],['切面吧',1,'大家都拍切面，我再想想。'],['先吃啦要冷了',0,'……你跟我媽一樣。']],['有人留言說我寫的都是業配。',['會一直來的人就知道不是',2,'嗯。我確實是自己付錢，第幾次了都。'],['不要理他們',1,'我知道，但半夜還是會看。'],['所以是業配嗎',0,'你很敢問耶。']]],
 s:['米米拍了四十分鐘的照片，奶昔都融了。她喝了一口融掉的奶昔，愣了一下：「欸，這樣也好喝。」','米米說她開始寫食記，是因為外婆的店收了以後，網路上一張照片都找不到。「所以我現在看到喜歡的店，就趕快寫下來。」','米米的新文章只有一張照片，是你在擦桌子的背影。標題寫著：「我希望這家店，很久以後還在。」那天的訂位電話響了一整晚。']},
{k:'ma',n:'馬叔',j:'退休主廚',lv:4,cs:0,u:['teriyaki','fries'],pk:'教你做專屬餐點「馬叔秘傳堡」',look:{sk:SK[1],hc:'#a9a29b',hr:0,sh:'#8a3a30',pt:'#2f2f35',o:'suit'},
 c:[['你煎肉的時候，聽聲音還是看時間？',['先聽聲音，再看顏色',2,'嗯。你有在做菜，不是在顧爐子。'],['看時間最準',1,'時間會騙人，肉不會。'],['都沒在看',0,'我剛剛吃的那塊，是運氣好？']],['現在的年輕人，還有人願意學切洋蔥嗎？',['願意，但會邊哭邊學',2,'哈！我當年也是，師傅說那叫誠意。'],['有機器了',1,'機器切的，味道不一樣。'],['洋蔥不重要吧',0,'……我們改天再聊。']]],
 s:['馬叔吃完，把盤子推回來，上面一粒洋蔥都沒剩。「火候差十秒。」他說完就走了，隔天又坐在同一個位子。','馬叔說他開了四十年的餐廳，收店那天，最後一道菜是煮給自己吃的。「結果太鹹了。一個人吃飯，舌頭會變遲鈍。」','馬叔拿出一本油漬漬的筆記本，翻到折角的那頁。「這道我沒教過別人。」他看著你做了三次，第三次終於點頭：「可以了，賣吧。」']},
{k:'mei',f:1,n:'阿美姐',j:'清潔隊員',lv:5,cs:1,u:['fish','shake'],pk:'店裡變髒的速度慢 25%',look:{sk:SK[1],hc:'#4b2b1a',hr:4,sh:'#f0802a',pt:'#33415c',o:'vest',hat:'cap',htc:'#f0802a'},
 c:[['我掃這條街掃了十五年，你猜最常掃到什麼？',['落葉？還是心事？',2,'哈哈哈，心事不歸我們管，要收費的。'],['菸蒂',1,'答對，唉，希望有一天會猜錯。'],['我們家的包裝紙',0,'……你知道就好。']],['手洗乾淨了，還是有人不想坐我旁邊。',['這個位子永遠幫您留著',2,'你這孩子。……奶昔給我大杯的。'],['別理他們',1,'我是不理，但看得到嘛。'],['要不要坐角落',0,'嗯，也好。']]],
 s:['阿美姐進門前，在外面把鞋底刷了三遍。你說不用這樣。她說：「我知道打掃的人多累。」','阿美姐撿到一個錢包，在你店裡等失主等了兩個小時。失主是個快哭出來的大學生。她只說：「快數一數，有沒有少。」','阿美姐教你一套十五年的打掃順序：先上後下，先裡後外，最後才掃門口。「門口留給自己看，看完才下班。」']},
{k:'mr',n:'帽子先生',j:'？？？',lv:6,cs:0,u:['double','shake'],pk:'每天留下一則有份量的五星評論',look:{sk:SK[0],hc:'#2a1a14',hr:0,sh:'#3a3a4a',pt:'#2f2f35',o:'suit',hat:'tall',htc:'#2b2433',gl:1},
 c:[['請問，這個位子看得到廚房嗎？',['看得到，歡迎看',2,'很好。不怕人看的廚房不多了。'],['可以，但有點油煙',1,'無妨，油煙也是資訊。'],['為什麼要看廚房',0,'……隨口問問。']],['你覺得，什麼叫做好吃？',['吃完會想到要帶誰來',2,'（他拿出小本子，寫了很久。）'],['新鮮、熱的',1,'正確，但不完整。'],['貴的',0,'（他把小本子收了起來。）']]],
 s:['帽子先生從不脫帽子，每次都坐同一個位子，吃完會把餐巾紙折成一隻鶴。你收集到第三隻了。','帽子先生忘了拿小本子。你沒有翻，放在櫃台等他。他回來時看了看本子，又看了看你：「你沒有好奇？」「有，但那是你的。」','帽子先生脫下帽子，放在桌上。「我替指南寫了三十年評鑑，從來沒跟店家說過話。」他把第一百隻紙鶴交給你。「從今天起，我只是個常客。」']}];
const rgO=k=>RG.find(g=>g.k==k),rgS=k=>S.rg?.[k],rgH=k=>rgS(k)?.s||0,ta=g=>g.f?'她':'他',rgP=k=>rgH(k)>=5,RL=['初次見面','記得你了','熟面孔','朋友','老朋友','自己人'],hts=h=>'♥'.repeat(h)+'<i>'+'♥'.repeat(5-h)+'</i>';
const rgWish=(g,o)=>{const r=R()<.7?0:1,l=CARDS.map((c,i)=>i).filter(i=>cSer(i)==g.cs&&CARDS[i][2]==r);o.w=pick(l);o.wd=0};
// 今天有哪些常客會來：很久沒來的優先
function rgPlan(){const l=RG.filter(g=>S.lv>=g.lv).sort((a,b)=>(rgS(a.k)?.d||0)+R()*2.5-(rgS(b.k)?.d||0)-R()*2.5),n=S.day==1?1:2+(S.lv>=4)+(S.lv>=7),a=Math.max(D.clk+35,640),w=(1120-a)/n;return w<20?[]:l.slice(0,n).map((g,i)=>({k:g.k,at:a+w*(i+R()*.8)}))}
function rgSpawn(k){const g=rgO(k),a=active();if(!a.length||D.cust.filter(c=>c.st=='q').length>=5)return 0;const o=S.rg[k]??={p:0,v:0,s:0,t:ri(0,1)};if(o.w==null)rgWish(g,o);
 const us=g.u.every(k=>a.includes(k))&&(o.v<2||R()<.8),T={k:'rg',n:g.n,pt:96,tip:o.s>=2},mx=T.pt*(1+upg('ac')*.2)*(S.day<3?1.25:1)*(rgP('wei')?1.08:1);
 D.cust.push({id:D.id++,T,w:1,look:g.look,x:-20,y:320,mx,pt:mx,o:us?[...g.u]:genOrder(T),st:'q',sold:0,rg:k,us,rm:us&&o.s>=1&&!!o.kn});o.d=S.day;if(!o.v)toast('新面孔：'+g.j+'「'+g.n+'」走進店裡。','good');else toast('常客'+g.n+'來了。');return 1}
function rgAdd(k,n){const g=rgO(k),o=S.rg[k];o.p=cl(o.p+n,0,RH[5]);if(D)(D.rgl??={})[k]=(D.rgl[k]||0)+n;while(o.s<5&&o.p>=RH[o.s+1]){o.s++;const h=o.s;toast(g.n+' ♥'+h+'！'+['','記住你了，下次會說「老樣子」。','之後會多給小費。','變成朋友了。','開始幫你介紹朋友，人氣上升。','把你當自己人了！'][h],'good');if(h==4)S.buzz+=6;if(h%2)(S.rq??=[]).push([k,h]);if(h==5){ach('reg1');if(RG.every(x=>rgP(x.k)))ach('regall')}}}
function rgDone(c,s){const o=S.rg[c.rg];o.v++;if(c.us&&!c.bad)o.kn=1;rgAdd(c.rg,c.hit?-6:s>=5?3:s==4?2:s==3?1:-1);qP('reg')}
const rgSay=c=>{const x=c.o.slice(rgO(c.rg).u.length);return`老樣子${x.length?'，再加'+x.map(k=>MENU[k].n).join('、'):''}。`};
// 點餐確認：老樣子要憑記憶
function rgOk(c){if(!c.rm)return 1;if(same(D.pos.e,c.o)){if(!c.pk){c.pk=1;rgAdd(c.rg,2);toast('你記得'+c.T.n+'的老樣子！好感增加。','good');sf.ok()}return 1}c.pk=1;D.pos.e=[];c.pt-=5;toast(c.T.n+'笑著搖頭：「不是啦，我都吃'+c.o.map(k=>MENU[k].n).join('配')+'。」','bad');return 0}
function rgTalk(id,a){const c=D?.cust.find(c=>c.id==id);if(!c||!c.rg||(c.cht&&a==null))return;const g=rgO(c.rg),o=S.rg[c.rg],q=g.c[o.t%g.c.length];
 if(a==null){const l=[0,1,2].map(i=>[R(),i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);return open(`<div class="say">${head(c.look,2)}<div style="flex:1"><h2 style="margin:0">${g.n}</h2><p>「${q[0]}」</p></div></div><div class="rgo">${l.map(i=>btn('rgs',id+':'+i,q[i+1][0])).join('')}</div>`)}
 if(c.cht)return;c.cht=1;o.t++;const x=q[+a+1];rgAdd(c.rg,x[1]);qP('chat');sfx('talk',c.look);open(`<div class="say">${head(c.look,x[1])}<div style="flex:1"><h2 style="margin:0">${g.n}</h2><p>「${x[2]}」</p></div></div><p class="sm">${['好感沒有變化。','好感 ＋1','好感 ＋2，聊得很開心。'][x[1]]}</p>${endRow(btn('x','','回去工作','pri'))}`)}
function rgStory(k,h,again){const g=rgO(k),i=h>>1;let r='';if(!again){if(h==3){const m=300+S.lv*40;S.cash+=m;S.cp+=2;S.cp2+=2;r=`${ta(g)}留下謝禮：${$$(m)} 和 4 包聯名卡。`}else if(h==5){r='從今天起：'+g.pk+'。';if(k=='ma'){S.act.chefb=1;S.price.chefb??=MENU.chefb.p}}else r=`下次來，${ta(g)}會直接說「老樣子」。記得${ta(g)}吃什麼嗎？`}
 open(`<div class="rgst">${head(g.look,2)}<div><span class="ht">${hts(h)}</span><h2>${g.n}</h2><span class="sm">${g.j}</span></div></div><p class="rgt">${g.s[i]}</p>${r?`<p class="rgr"><b>${r}</b></p>`:''}${endRow(btn(again?'rgv':'x',k,again?'返回':'收下這段故事','pri'))}`);if(!again){sf.ok();hud();save()}}
function pgReg(){const met=RG.filter(g=>rgS(g.k)),W=RG.filter(g=>!rgS(g.k)).length;
 return`<h2>常客手帳 <span class="sm">認識 ${met.length}／${RG.length} 位</span></h2><p class="sm">餐點做得好、記得他們的老樣子、趁用餐時聊兩句，好感都會上升。滿 5 顆心會永久幫你的忙。</p><div class="rgg">${met.sort((a,b)=>rgS(b.k).p-rgS(a.k).p).map(g=>{const o=rgS(g.k),h=o.s,w=S.cards[o.w]>0&&!o.wd;return`<button class="rgc" data-a="rgv" data-v="${g.k}">${head(g.look,2)}<span><b>${g.n}</b><span class="ht">${hts(h)}</span><span class="bar"><i style="width:${h>4?100:(o.p-RH[h])/(RH[h+1]-RH[h])*100}%"></i></span><small>${h>4?g.pk:RL[h]+'・來過 '+o.v+' 次'}</small>${w?'<em>你有'+ta(g)+'想要的卡</em>':''}</span></button>`}).join('')}${W?`<div class="rgc no"><span><b>還有 ${W} 位沒見過</b><small>店的等級越高，越多街坊會上門。</small></span></div>`:''}</div>`}
function rgView(k){const g=rgO(k),o=rgS(k);if(!o)return;const h=o.s,cd=CARDS[o.w],ok=S.cards[o.w]>0;
 open(`<div class="rgst">${head(g.look,2)}<div><span class="ht">${hts(h)}</span><h2>${g.n}</h2><span class="sm">${g.j}・${RL[h]}・來過 ${o.v} 次${h<5?`・再 ${Math.max(1,Math.ceil(RH[h+1]-o.p))} 點升下一顆心`:''}</span></div></div>
 <h3>老樣子</h3><p>${o.kn?g.u.map(k=>MENU[k].n).join('、'):`還不知道，等${ta(g)}點過就會記下來。`}</p>
 <h3>滿 5 顆心</h3><p>${h>4?'已生效：'+g.pk:h>=2?g.pk:'再熟一點就會知道。'}</p>
 <h3>想要的卡</h3>${o.wd?`<p>剛換到喜歡的卡，正在開心。過 ${Math.max(1,o.wd-S.day)} 天會有新的願望。</p>`:`<p>《${SER[cSer(o.w)].n}》${cNo(o.w)}「${cd[0]}」（${RAR[cd[2]][0]}）${ok?`，你有 ${S.cards[o.w]} 張。`:'，你還沒有。'}</p>${ok?btn('rgc',k,'跟'+ta(g)+'換卡','teal'):''}<p class="sm">${ta(g)}會拿一張同稀有度、你沒有的卡來換，好感也會大增。</p>`}
 ${h?`<h3>一起經歷過的事</h3><div class="row">${[1,3,5].filter(x=>x<=h&&!(S.rq||[]).some(q=>q[0]==k&&q[1]==x)).map((x,i)=>btn('rgt',k+':'+x,'第'+'一二三'[i]+'段故事')).join('')}</div>`:''}${endRow(btn('x','','關閉','pri'))}`)}
function rgCard(k){const g=rgO(k),o=rgS(k);if(!o||o.wd||!(S.cards[o.w]>0))return;const i=o.w,r=CARDS[i][2],l=CARDS.map((c,j)=>j).filter(j=>CARDS[j][2]==r&&S.cards[j]==null&&j!=i);S.cards[i]--;let t;if(l.length){const j=pick(l);S.cards[j]=1;t=`${ta(g)}拿「${CARDS[j][0]}」跟你換，圖鑑又多一張。`;cAch()}else{S[SER[g.cs].k]+=3;t=`同稀有度的卡你都有了，所以${ta(g)}送你 3 包卡。`}
 o.wd=S.day+3;rgAdd(k,6);sf.ok();open(`<div class="say">${head(g.look,2)}<div style="flex:1"><h2 style="margin:0">${g.n}</h2><p>「就是這張！我找好久了！」</p></div></div><p>${t}</p><p class="sm">好感 ＋6</p>${endRow(btn('x','','太好了','pri'))}`);hub2();save()}
/* ========= 每日任務與集章卡 ========= */
const QT={serve:'服務 # 位客人',set:'賣出 # 份套餐（漢堡＋點心＋飲料）',prep:'親手備料 # 次',chat:'跟 # 位常客聊天',reg:'讓 # 位常客用完餐',five:'拿到 # 個五星',rev:'營業額達到 $#',dish:'賣出 # 份',up:'成功推薦加點 # 次',pack:'自己開 # 包聯名卡',shop:'到星塵卡牌店買賣 # 次',lost:'整天沒有客人等不及離開',clean:'打烊時整潔 # 以上'},QG={rev:1,clean:1,lost:1};
const QM=[[6,'5 包聯名卡'],[12,'現金獎勵'],[18,'SR 以上卡片 1 張']];
function qNew(){const L=S.lv,E=8.5+L*2.3,wk=Math.floor((S.day-1)/7);if(S.qw?.w!=wk)S.qw={w:wk,n:0,g:0};const N=(x,m)=>Math.max(m,Math.round(E*x)),ds=active().filter(k=>MENU[k].k!='d'),A_=[['serve',N(.45,4)],['prep',3],['set',2],['reg',1]],B_=[['five',N(.28,2)],['rev',Math.round(E*.55*1.7)*100],['set',N(.26,3)],['up',2],['pack',3],['shop',1]],C_=[['serve',N(.9,8)],['five',N(.55,4)],['rev',Math.round(E*.9*1.8)*100],['lost',1],['clean',85]];
 if(S.day>1)A_.push(['chat',1]);if(ds.length)B_.push(['dish',N(.3,3),pick(ds)]);if(!use3)A_.splice(1,1);
 const l=S.day==1?[['serve',3],['set',1],['five',2]]:(()=>{const a=pick(A_),b=pick(B_.filter(x=>x[0]!=a[0])),c=pick(C_.filter(x=>x[0]!=a[0]&&x[0]!=b[0]));return[a,b,c]})();
 S.q=l.map(([k,n,d],i)=>({k,n,d,v:0,ok:0,t:i,c:[80+L*20,120+L*25,200+L*40][i],p:[0,2,4][i]}))}
const qTx=q=>q.k=='dish'?`賣出 ${q.n} 份${MENU[q.d]?.n||'餐點'}`:QT[q.k].replace('#',q.k=='rev'?q.n.toLocaleString():q.n),qN=()=>(S.q||[]).filter(q=>q.ok).length;
function qChk(q){if(q.ok||q.v<q.n)return;q.ok=1;S.cash+=q.c;if(D&&(mode=='open'||mode=='closing'))D.tips+=q.c;if(q.p)S[pick(SER).k]+=q.p;S.qw.n++;S.qt=(S.qt||0)+1;gainXP(15+q.t*10);toast('任務完成：'+qTx(q)+'。＋'+$$(q.c)+(q.p?'、卡包 '+q.p+' 包':''),'good');sf.coin();if(S.qt>=30)ach('quest');qWeek()}
function qWeek(){QM.forEach(([n],i)=>{if(S.qw.n<n||S.qw.g>>i&1)return;S.qw.g|=1<<i;if(i==0){S.cp+=3;S.cp2+=2;toast('集滿 6 章，拿到 5 包聯名卡！','good')}else if(i==1){const m=800+S.lv*60;S.cash+=m;if(D&&(mode=='open'||mode=='closing'))D.tips+=m;toast('集滿 12 章，獎金 '+$$(m)+'！','good')}else{const c=cDraw(2,ri(0,1));S.cards[c]=(S.cards[c]||0)+1;cAch();toast('集滿 18 章，拿到 '+RAR[CARDS[c][2]][0]+'「'+CARDS[c][0]+'」！','good')}})}
const qP=(k,n=1,d)=>{for(const q of S.q||[])if(q.k==k&&!q.ok&&(d==null||q.d==d)){q.v+=n;qChk(q)}},qS=(k,v)=>{for(const q of S.q||[])if(q.k==k&&!q.ok){q.v=v;qChk(q)}};
const qO=o=>{if(isSet(o))qP('set');o.forEach(k=>qP('dish',1,k))};
const qRow=(q,m)=>`<div class="qr ${q.ok?'ok':''}"><b class="qk">${q.ok?'✓':['易','中','難'][q.t]}</b><div><span>${qTx(q)}</span>${QG[q.k]&&q.k!='rev'||q.ok?'':`<span class="bar"><i style="width:${Math.min(100,q.v/q.n*100)}%"></i></span>`}</div><small>${q.ok?'完成':QG[q.k]&&q.k!='rev'?'結帳時算':(q.k=='rev'?Math.max(0,Math.round(q.v)).toLocaleString():q.v)+'／'+q.n.toLocaleString()}${m?'':`<br>${$$(q.c)}${q.p?'＋'+q.p+' 包卡':''}`}</small></div>`;
function pgQ(){const w=S.qw,d=7-(S.day-1)%7,m=['卡包 5 包',$$(800+S.lv*60),'SR 以上卡 1 張'];return`<h2>今日任務 <span class="sm">完成 ${qN()}／3</span></h2><p class="sm">完成當下就會拿到獎勵。睡覺前都還可以做，隔天會換新的。</p>${S.q.map(q=>qRow(q)).join('')}
 <h3 style="margin-top:16px">本週集章卡 <span class="sm">每完成一個任務蓋一章，還有 ${d} 天</span></h3><div class="wst">${[...Array(18)].map((_,i)=>`<i class="${i<w.n?'on':''} ${(i+1)%6?'':'gf'}">${i<w.n?'★':(i+1)%6?'':i+1}</i>`).join('')}</div><div class="cst">${QM.map(([n],i)=>`<div class="${w.g>>i&1?'got':''}"><span>${n} 章${w.g>>i&1?'・已領':''}</span><b style="font-size:16px">${m[i]}</b></div>`).join('')}</div>`}
