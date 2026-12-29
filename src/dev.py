# 開發版：在正式版之上加新功能，存檔和設定用自己的一份
import os
H=os.path.dirname(os.path.abspath(__file__))+'/dev/'
F=lambda n:open(H+n).read()
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:110],c);s=s.replace(a,k)
    s=s.replace("'corner-burger-","'corner-burger-dev-")
    s=s.replace("<title>街角速食店</title>","<title>街角速食店 開發版</title>")
    z("em{font-style:normal}\n","em{font-style:normal}\n"+F('dev.css'))
    js=''.join(F(n+'.js') for n in['core','battle','ride','drive','market','contest','party','branch','photo','farm','roast'])
    # 3D
    z(" return{cardArt,",F('w3dev.js')+F('w3beast.js')+F('w3farm.js')+" return{cardArt,") if s.count(" return{cardArt,")==1 else z("\n return{dcLook",(F('w3dev.js')+F('w3beast.js')+F('w3farm.js')).join(["\n","\n return{dcLook"]))
    z("tickFx(dt);rd.render(sc,cam)","tickFx(dt);dvPre(dt);if(!fmOn())rd.render(sc,cam)",2)
    z("g.userData.hat=c.look.hat;hit(g,1,2.3,.9);return g}","g.userData.hat=c.look.hat;if(c.look.hat=='pty')ptHat(g,c.look.htc);if(c.sc)g.scale.setScalar(c.sc);hit(g,1,2.3,.9);return g}")
    z("setBar(g,c.st=='out'||c.st=='eat'?null:","setBar(g,c.st=='out'||c.st=='eat'||c.st=='pt'?null:")
    z("  dcOs().forEach((k,i)=>k&&ornB(","  if(drOn())driveDeco(b,gl);\n  dcOs().forEach((k,i)=>k&&ornB(")
    z("['煎台',-4.7,1.15,-6.12,3.7,2.35]]","['煎台',-4.7,1.15,-6.12,3.7,2.35],['得來速',13.2,1.5,-2.2,9.5,6.4]]")
    z("else if(focus==(wb3()?3:4)){auto=true}else focus++;","else if(focus==5||focus==(wb3()?3:4)&&!drOn()){auto=true}else if(focus==(wb3()?3:4))focus=5;else focus++;")
    # 每一格
    # 得來速
    z(" oven:{n:'恆溫保溫櫃'"," drive:{n:'得來速車道',d:'開車的客人從窗口點餐，出餐快有小費',c:[2400],lv:4},\n oven:{n:'恆溫保溫櫃'")
    z("Object.keys(UP).map(k=>{const u=UP[k],l=upg(k)","Object.keys(UP).filter(k=>k!='drive'||FL('drive')).map(k=>{const u=UP[k],l=upg(k)")
    z("else if(c.st!='out'){const first=","else if(c.st!='out'&&c.st!='pt'){const first=")
    z("D.cust=D.cust.filter(c=>c.st!='out'||c.x>-45);","D.cust=D.cust.filter(c=>c.st!='out'||(c.car?c.y>-140:c.x>-45));")
    z("c.st='out';c.tx=-50;c.ty=330}","c.st='out';c.tx=-50;c.ty=330;if(c.car){c.tx=c.x;c.ty=-150}}")
    z("c.tb.st='food';c.et=9+R()*8}else finish(c)","c.tb.st='food';c.et=9+R()*8}else{if(c.car)drServed(c,t);finish(c)}")
    z("if(c.tb){c.st='eat';","if(c.pty)ptServe(c);else if(c.tb){c.st='eat';")
    z("hate=ty!='app'&&","hate=ty!='app'&&ty!='car'&&ty!='pty'&&")
    z("const tn=t=>t.ty=='dine'","const tn=t=>t.ty=='car'?'得來速':t.ty=='pty'?'派對':t.ty=='dine'")
    z("(t.ty=='dine'?' '+tn(t):","(t.ty=='car'?'得來速窗口':t.ty=='pty'?'生日派對':t.ty=='dine'?' '+tn(t):")
    i=s.index("function jobPos(k,id){if(k=='deliver')");a="if(!t||!ready(t))return;";j=s.index(a,i);assert j-i<140
    s=s[:j+len(a)]+"if(t.c.car)return[1205,314];"+s[j+len(a):]
    z("function storm(c){","function storm(c){if(c.pty)ptFail(c);")
    # 寵物
    # 員工
    z("const toast=(t,c='')=>{","const toast=(t,c='')=>{if(mode!='title')setTimeout(()=>roHear(t),0);if(dlg.open){const q=$('#toast');if(q.showPopover){q.popover='manual';try{q.hidePopover();q.showPopover()}catch{}}}")
    z("const tPos=()=>{const Q=$('#toast');","const tPos=()=>{const Q=$('#toast');if(dlg.open){Q.style.left=Q.style.maxWidth='';Q.style.bottom=$('.fmsd')?'150px':'14px';return}")
    z("if($('#toast').firstChild)tPos();","if($('#toast').firstChild)tPos();roPos();")
    # 疊在正式版的寵物、員工功能上
    z("toss,portrait,petPic,fp,K,setView(v)","toss,portrait,petPic,ride,farm,hunt,farmPick,shot,phCam,focusTo(i){auto=false;focus=i;nav.az=0;nav.el=.62;nav.z=1;const b=$('[data-a=focus]');if(b)b.textContent='對準：'+FO[i][0]},fp,K,setView(v)")
    z("petAct(dt);let qn=0;for(const c of D.cust){const w=c.x!=c.tx","petAct(dt);partyTick();let qn=0;for(const c of D.cust){if(c.car){carAct(c,dt);continue}const w=c.x!=c.tx")
    z("const pm=D.clk;petStep(dt);","const pm=D.clk;petStep(dt);carStep(dt);if(D.pty==null&&S.dv?.pt&&FL('party')&&!D.end&&D.clk>=(D.ptAt??=Math.max(780,D.clk+12)))D.pty=ptStart()||null;")
    z("eff:.7+e.mo/250})}sxLate();","eff:.7+e.mo/250})}D.wk=D.wk.filter(w=>!w.e||!brAway(w.e));sxLate();")
    z("${sxCard(e)}`","${sxCard(e)}${brAway(e)?'<b>今天在分店當店長</b>':''}`")
    z("D.wk.forEach((w,i)=>{if(w.zz>0)a.push","for(const c of D.cust)if(c.car&&c.st=='car'&&c.y<=309)a.push(btn('drv',c.id,'得來速點餐','glow'));D.wk.forEach((w,i)=>{if(w.zz>0)a.push")
    z("pet:'店寵物',lab:'自創漢堡',deco:'裝潢',","ev:'活動',fm:'後山農場',pet:'店寵物',lab:'自創漢堡',br:'分店',deco:'裝潢',")
    z("const PG={goal:pgGoal,pet:pgPet,","const PG={goal:pgGoal,ev:pgEv,fm:pgFm,br:pgBr,pet:pgPet,")
    # 新的一天
    z("S.day++;const ww=S.war;newDay();","brDay(news);fmGrow(news);S.day++;const ww=S.war;newDay();if(S.dv?.pt&&FL('party'))news.push('提醒：'+S.dv.pt.n+'的生日會在今天下午一點。');")
    z("petG=(k,col)=>{","petG=(k,col)=>{return pet2(k,col);")
    # 後山農場：新食材、限定餐點、店在背景繼續營業
    z("cocoa:{n:'熱可可粉',c:6}};","cocoa:{n:'熱可可粉',c:6},tomato:{n:'番茄片',c:6,sp:.15,fm:1},egg:{n:'溏心蛋',c:7,sp:.1,fm:1},boar:{n:'山豬肉排',c:24,sp:.1,fm:1}};")
    z("r:['beef','bacon','onion','cheese','teri']}};","r:['beef','bacon','onion','cheese','teri']},\n farmb:{n:'農場番茄蛋堡',p:149,lv:99,fm:1,k:'b',r:['beef','egg','tomato','lettuce','mayo']},boarb:{n:'野味山豬堡',p:189,lv:99,fm:1,k:'b',r:['boar','onion','tomato','teri']}};")
    z("bacon:{at:'grill',t:4,b:7},","bacon:{at:'grill',t:4,b:7},boar:{at:'grill',t:6,b:8},")
    z("SIDE={beef:3.4,bacon:2.2}","SIDE={beef:3.4,bacon:2.2,boar:3.6}")
    z("k=='chefb'?rgP('ma'):","k=='chefb'?rgP('ma'):MENU[k].fm?fmUn()&&!!S.fm:")
    z("filter(k=>has(k)&&S.act[k]&&!(","filter(k=>has(k)&&S.act[k]&&fmAct(k)&&!(")
    z("&&!D.mn.includes(k)));","&&!D.mn.includes(k)&&(D.ch||!MENU[k].r?.some(i=>ING[i]?.fm))));")
    z("function genOrder(t){const a=active();","function genOrder(t){const a=active().filter(k=>fmGot(k,1));")
    z("MENU[k].r.forEach(i=>ING[i]&&s.add(i))}}return Object","MENU[k].r.forEach(i=>ING[i]&&!ING[i].fm&&s.add(i))}}return Object")
    z("MENU[k].r.forEach(i=>ING[i]&&add(i,nb/w.length))","MENU[k].r.forEach(i=>ING[i]&&!ING[i].fm&&add(i,nb/w.length))")
    z(" bacon:[7,y=>"," tomato:[6,y=>`<rect x=\"12\" y=\"${y-6}\" width=\"36\" height=\"6\" rx=\"3\" fill=\"#e23a26\"/><rect x=\"52\" y=\"${y-6}\" width=\"36\" height=\"6\" rx=\"3\" fill=\"#e23a26\"/><path d=\"M18 ${y-3}h24M58 ${y-3}h24\" stroke=\"#ffb09a\" stroke-width=\"2\" stroke-dasharray=\"4 3\"/>`],\n egg:[8,y=>`<path d=\"M10 ${y-4}q8-4 18-3 22-8 44 0 10-1 18 3-4 5-14 4H22q-9 0-12-4z\" fill=\"#fffdf4\"/><path d=\"M36 ${y-6}q14-9 28 0z\" fill=\"#ffb52a\"/>`],\n boar:[12,y=>`<path d=\"M10 ${y-7}q6-6 16-5h48q12-1 16 5 0 7-9 7H19q-9 0-9-7z\" fill=\"#7a3a26\"/><path d=\"M24 ${y-10}l6 8M42 ${y-11}l6 9M60 ${y-11}l6 9\" stroke=\"#4a1f12\" stroke-width=\"3\"/>`],\n bacon:[7,y=>")
    z("cran:['cyl','#a3122a',.05,.47]};","cran:['cyl','#a3122a',.05,.47],tomato:['cyl','#e23a26',.07,.5],egg:['cyl','#fffdf4',.09,.5],boar:['cyl','#7a3a26',.17,.5]};\n const fmLay=(l,b,x,y,z)=>{if(l=='tomato')for(const[a,e,v]of[[-.19,.1,0],[.2,.06,.012],[.01,-.2,.022]]){b.a('cyl','#d42a1e',x+a,y+.035+v,z+e,.25,.055,.25).a('cyl','#f0685a',x+a,y+.038+v,z+e,.205,.055,.205);for(let k=0;k<5;k++)b.a('dot','#ffd98a',x+a+Math.cos(k*1.26)*.11,y+.068+v,z+e+Math.sin(k*1.26)*.11,.03,.008,.045,0,-k*1.26)}else if(l=='egg'){for(let k=0;k<7;k++)b.a('sph','#fffdf4',x+Math.cos(k*.9)*.27,y+.04,z+Math.sin(k*.9)*.25,.2+(k%3)*.03,.045,.19);b.a('sph','#fffdf4',x,y+.045,z,.36,.055,.34).a('sph','#ffa826',x+.03,y+.085,z,.16,.085,.16).a('dot','#fff',x-.03,y+.155,z+.05,.03,.012,.03)}else{b.a('sph2','#7a3a26',x,y+.085,z,.5,.09,.46);for(let k=0;k<4;k++)b.a('box','#451c10',x-.24+k*.16,y+.165,z,.04,.02,.62-Math.abs(k-1.5)*.12,0,.35);for(let k=0;k<10;k++)b.a('sphS','#8e4a32',x+Math.cos(k*.63)*.44,y+.08,z+Math.sin(k*.63)*.4,.09,.07,.09)}return b};")
    z("const[g,c,h,r]=FL[l],my=y+h/2;if(l=='bacon'){b.a('strip','#c4735a',0-.16","const[g,c,h,r]=FL[l],my=y+h/2;if(ING[l]?.fm)fmLay(l,b,0,y,0);else if(l=='bacon'){b.a('strip','#c4735a',0-.16")
    z("function layB(l,b,y,i=0,x=0,z=0){","function layB(l,b,y,i=0,x=0,z=0){if(ING[l]?.fm)return fmLay(l,b,x,y,z);")
    z("function rawB(k,b,x=0,y=0,z=0,s=1,i=0){","function rawB(k,b,x=0,y=0,z=0,s=1,i=0){if(k=='boar'){b.a('sph2','#c4584a',x,y+.07*s,z,.33*s,.075*s,.29*s).a('sph2','#f0c8b8',x-.2*s,y+.085*s,z,.12*s,.07*s,.24*s);for(let j=0;j<4;j++)b.a('capS','#eeb7aa',x+(j*.09-.06)*s,y+.14*s,z+(j%2*.1-.05)*s,.012*s,.09*s,.012*s,P/2,0,.4);return b}")
    z("raw=['beef','bacon','potato'","raw=['beef','bacon','boar','potato'")
    z("top=['bun','cheese','lettuce',","top=['bun','cheese','egg','tomato','lettuce',")
    z("hold=['beef','bacon','chicken'","hold=['beef','bacon','boar','chicken'")
    z("top.length==6?6:5","top.length==6||top.length>10?6:5")
    z("NM={beef:'牛肉',","NM={tomato:'番茄片',egg:'溏心蛋',boar:'山豬',beef:'牛肉',")
    z("['peanut',7],['cran',1]],","['peanut',7],['tomato',1],['egg',1],['boar',1],['cran',1]],")
    z("lbHas=k=>","lbHas=k=>ING[k]?.fm?fmUn()&&!!S.fm:")
    z("LBP=[","LBP=[['beef','egg',7,'溏心蛋的蛋黃流下來，跟牛肉絕配'],['tomato','lettuce',4,'番茄和生菜一口咬下很多汁'],['egg','mayo',4,'蛋和美乃滋很滑順'],['boar','onion',8,'洋蔥壓住了山豬的野味'],['boar','teri',8,'照燒山豬越嚼越香'],['bacon','egg',7,'培根配蛋，早餐店的靈魂'],['cheese','tomato',5,'起司配番茄很義式'],['boar','fishf',-10,'山和海在嘴裡吵架'],['ketchup','tomato',-3,'番茄加番茄醬有點重複'],")
    z("p=sum(['beef','chicken','fishf','bacon']),v=sum(['lettuce','onion','pickle'])","p=sum(['beef','chicken','fishf','bacon','boar']),v=sum(['lettuce','onion','pickle','tomato'])")
    z("bacon:['煙燻','香香','早安']}","bacon:['煙燻','香香','早安'],boar:['野味','山林','獵人']}")
    z("s-=(c.T.pk||0);s-=R()*.35;","s-=(c.T.pk||0);s-=R()*.35;if(fmFresh(c))s+=.25;")
    z("pick(c.card!=null&&key=='good'&&R()<.4?CTXT.g:","pick(c.fsh&&key=='good'&&R()<.4?FTXT:c.card!=null&&key=='good'&&R()<.4?CTXT.g:")
    z("for(const k in MENU){S.price[k]??=","for(const k in ING){S.raw[k]??=0;S.rdy[k]??=0;S.mk[k]??=1}for(const k in MENU){S.price[k]??=")
    z("if(!dcP)tickStreet(dt)","if(!dcP&&!fmOn())tickStreet(dt)")
    z("if(!D.pause&&!dlg.open&&!document.hidden)for(","if(!D.pause&&(!dlg.open||fmOn())&&!document.hidden)for(")
    z("function hud(){document.body.className='m-'+mode","function hud(){document.body.className='m-'+mode+(S&&fmUn()&&!D?.ch?' fmy':'')")
    # 分頁
    z("Object.keys(TB).filter(k=>am||k!='prep')","Object.keys(TB).filter(k=>(am||k!='prep')&&(k!='pet'||FL('pet'))&&(k!='goal'||FL('goal'))&&(k!='br'||FL('branch'))&&(k!='fm'||fmUn()))")
    z("${btn('cshop','','去卡牌店買賣','teal')}","${btn('cshop','','去卡牌店買賣','teal')}${FL('battle')?btn('bth','','卡牌對戰','teal'):''}")
    # 操作
    z("let last=performance.now(),rt=0;",js+F('acts.js')+"let last=performance.now(),rt=0;")
    z("window.__game={","window.__dev={GVS,gvStart,gvEnd,gvV,AUT,RO,auTick,auSet,roSet,DVGO,get mk(){return mk_},get rd(){return rd},get bt(){return btS},get ct(){return ct},get ph(){return ph},get hn(){return hn},hnPj,fmGrow,fmGot,get g(){return dvG},cStat,CARDS,FL};window.__game={")
    z("""<div class="tt"><h1>街角速食店</h1>""","""<div class="tt"><h1>街角速食店<br><span style="font-size:.5em;background:var(--ink);color:var(--mus);border-radius:8px;padding:2px 12px">開發版</span></h1>""")
    z("""<div class="row" style="margin:18px 0 8px">${o?.day""","""<div class="row" style="margin:18px 0 0">${btn('dvp','','打開測試面板，挑功能體驗','pri big')}${btn('aut','','看遊戲自己玩＋吐槽','teal big')}</div><div class="row" style="margin:10px 0 8px">${o?.day""")
    return s
