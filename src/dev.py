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
    js=''.join(F(n+'.js') for n in['core','battle','pet','ride','drive','market','contest','party','staffx','branch','photo','roast'])
    # 3D
    z("toss,portrait,fp,K,setView(v)","toss,portrait,petPic,ride,shot,phCam,focusTo(i){auto=false;focus=i;nav.az=0;nav.el=.62;nav.z=1;const b=$('[data-a=focus]');if(b)b.textContent='對準：'+FO[i][0]},fp,K,setView(v)")
    z(" return{cardArt,",F('w3dev.js')+" return{cardArt,") if s.count(" return{cardArt,")==1 else z("\n return{dcLook",F('w3dev.js').join(["\n","\n return{dcLook"]))
    z("tickFx(dt);rd.render(sc,cam)","tickFx(dt);dvPre(dt);rd.render(sc,cam)",2)
    z("let qn=0;for(const c of D.cust){const w=c.x!=c.tx","devActs(dt);let qn=0;for(const c of D.cust){if(c.car){carAct(c,dt);continue}const w=c.x!=c.tx")
    z("g.userData.hat=c.look.hat;hit(g,1,2.3,.9);return g}","g.userData.hat=c.look.hat;if(c.look.hat=='pty')ptHat(g,c.look.htc);if(c.sc)g.scale.setScalar(c.sc);hit(g,1,2.3,.9);return g}")
    z("setBar(g,c.st=='out'||c.st=='eat'?null:","setBar(g,c.st=='out'||c.st=='eat'||c.st=='pt'?null:")
    z("  dcOs().forEach((k,i)=>k&&ornB(","  if(drOn())driveDeco(b,gl);\n  dcOs().forEach((k,i)=>k&&ornB(")
    z("['煎台',-4.7,1.15,-6.12,3.7,2.35]]","['煎台',-4.7,1.15,-6.12,3.7,2.35],['得來速',13.2,1.5,-2.2,9.5,6.4]]")
    z("else if(focus==(wb3()?3:4)){auto=true}else focus++;","else if(focus==5||focus==(wb3()?3:4)&&!drOn()){auto=true}else if(focus==(wb3()?3:4))focus=5;else focus++;")
    # 每一格
    z(" if(stealth)tickStealth(dt);"," if(stealth)tickStealth(dt);if(dvG&&dlg.open&&!document.hidden)dvG.tick(dt);")
    z("if(dlg.open)return;stealth=null;","if(dlg.open)return;stealth=null;dvStop();")
    z("function step(dt){D.t+=dt;const pm=D.clk;","function step(dt){D.t+=dt;const pm=D.clk;petStep(dt);carStep(dt);if(D.pty==null&&S.dv?.pt&&FL('party')&&!D.end&&D.clk>=(D.ptAt??=Math.max(780,D.clk+12)))D.pty=ptStart()||null;")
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
    z("for(const r of D.roach)j('roach',r.id,'抓蟑螂','pri');","for(const c of D.cust)if(c.car&&c.st=='car'&&c.y<=309)a.push(btn('drv',c.id,'得來速點餐','glow'));for(const r of D.roach)j('roach',r.id,'抓蟑螂','pri');")
    i=s.index("function jobPos(k,id){if(k=='deliver')");a="if(!t||!ready(t))return;";j=s.index(a,i);assert j-i<140
    s=s[:j+len(a)]+"if(t.c.car)return[1205,314];"+s[j+len(a):]
    z("function storm(c){","function storm(c){if(c.pty)ptFail(c);")
    # 寵物
    z("if(c.card!=null)s+=CARDS[c.card][2]>1?.8:.25;","s+=.24*petB('rab')-(c.gr?.8:0);if(c.card!=null)s+=CARDS[c.card][2]>1?.8:.25;")
    # 員工
    z("eff:.7+e.mo/250})}","eff:.7+e.mo/250})}D.wk=D.wk.filter(w=>!w.e||!brAway(w.e));sxLate();")
    z("v=w.v*dt*(w.eff||1);","v=w.v*dt*(w.eff||1)*sxWalk(w);")
    z("if(w.e&&(w.cd-=dt*w.eff)<=0)ai(w)","if(w.e)sxTick(w,dt);if(w.e&&(w.cd-=dt*w.eff*sxSpd(w))<=0&&!w.lt&&!(w.zz>0))ai(w)")
    z("w.th>=6.5-e.sp*.95)","w.th>=(6.5-e.sp*.95)*(sxH(e,'qk')?.7:1))")
    z("const it=[...o];if(R()<(5-e.cr)*.03)it[0]=pick(active());takeOrder(c,it);","if(sxH(e,'up')&&R()<.4){const x=active().filter(k=>MENU[k].k!='b'&&!o.includes(k)&&canMake(k));if(x.length){o.push(pick(x));w.ouch='多點一樣！';w.hurt=1}}const it=[...o];if(!sxH(e,'re')&&R()<(5-e.cr)*.03+(sxT(e,'cute')||sxT(e,'fast')?.05:0))it[0]=pick(active());if(sxH(e,'re'))c.pt=Math.min(c.mx,c.pt+c.mx*.15);takeOrder(c,it);sxGr(w,c);if(sxH(e,'tip')||sxT(e,'cute'))sxTip(w,.3,ri(8,24));")
    z("*(.8+e.cr*.04);return}}","*(.8+e.cr*.04)*sxQ(e);if(sxH(e,'sv')&&R()<.3)S.rdy.bun++;return}}")
    z("if(t&&ready(t))deliver(t);return}","if(t&&ready(t)){const c=t.c;if(w.e&&sxH(w.e,'sm')){c.pt=Math.min(c.mx,c.pt+c.mx*.3);c.hurt=1;c.yum=1;c.ouch='謝謝！'}if(w.e&&(sxH(w.e,'gf')||sxT(w.e,'cute')))sxTip(w,.35,ri(10,30));sxGr(w,c);deliver(t);if(w.e&&sxH(w.e,'cl')){const d=D.tables.find(t=>t.st=='dirty');if(d)addJob(w,'table',d.i)}}return}")
    z("if(w.own)sf.tap()}\nfunction deliver","if(w.e&&sxH(w.e,'sh')&&k!='roach')S.clean=cl(S.clean+2.5,0,100);if(w.own)sf.tap()}\nfunction deliver")
    z("if(r=='clean'&&!w.q.length){","if(r=='clean'&&sxH(e,'bg')&&D.roach.length){const b=D.roach.shift();S.clean=cl(S.clean+1,0,100);w.ouch='抓到了';w.hurt=1}if(r=='clean'&&!w.q.length){")
    z("S.clean-dt*(rgP('mei')?.75:1)*","S.clean-dt*(rgP('mei')?.75:1)*sxDirt()*")
    z("c.pt-=dt*(c.st=='q'?1.05:.8)*","c.pt-=dt*(c.st=='q'?sxAny('sun')?.9:1.05:.8)*")
    z("解雇')}</div>`:btn('hire'","解雇')}</div>${sxCard(e)}${brAway(e)?'<b>今天在分店當店長</b>':''}`:sxNew(e)+btn('hire'")
    z("S.hist.push({d:S.day,","sxSettle();S.hist.push({d:S.day,")
    z("const wage=e=>80+(e.sp+e.cr)*14;","const wage=e=>Math.round((80+(e.sp+e.cr)*14)*(sxBad(e)?.75:1));")
    z("得來速點餐','glow'));","得來速點餐','glow'));D.wk.forEach((w,i)=>{if(w.zz>0)a.push(btn('sxw',i,'叫'+w.e.n+'專心','glow'))});")
    z("const toast=(t,c='')=>{","const toast=(t,c='')=>{if(mode!='title')setTimeout(()=>roHear(t),0);")
    z("if($('#toast').firstChild)tPos();","if($('#toast').firstChild)tPos();roPos();")
    # 新的一天
    z("S.day++;const ww=S.war;newDay();","brDay(news);S.day++;const ww=S.war;newDay();if(S.dv?.pt&&FL('party'))news.push('提醒：'+S.dv.pt.n+'的生日會在今天下午一點。');")
    z(" cmDay();qNew();"," cmDay();qNew();petDay();")
    # 分頁
    z("lab:'自創漢堡',deco:'裝潢',","ev:'活動',pet:'店寵物',lab:'自創漢堡',br:'分店',deco:'裝潢',")
    z("Object.keys(TB).filter(k=>am||k!='prep')","Object.keys(TB).filter(k=>(am||k!='prep')&&(k!='pet'||FL('pet'))&&(k!='br'||FL('branch')))")
    z("const PG={lab:pgLab,","const PG={ev:pgEv,pet:pgPet,br:pgBr,lab:pgLab,")
    z("${btn('cshop','','去卡牌店買賣','teal')}","${btn('cshop','','去卡牌店買賣','teal')}${FL('battle')?btn('bth','','卡牌對戰','teal'):''}")
    # 操作
    z("let last=performance.now(),rt=0;",js+F('acts.js')+"let last=performance.now(),rt=0;")
    z("window.__game={","window.__dev={AUT,RO,auTick,auSet,roSet,DVGO,get mk(){return mk_},get rd(){return rd},get bt(){return btS},get ct(){return ct},get ph(){return ph},get g(){return dvG},cStat,CARDS,FL};window.__game={")
    z("""<div class="tt"><h1>街角速食店</h1>""","""<div class="tt"><h1>街角速食店<br><span style="font-size:.5em;background:var(--ink);color:var(--mus);border-radius:8px;padding:2px 12px">開發版</span></h1>""")
    z("""<div class="row" style="margin:18px 0 8px">${o?.day""","""<div class="row" style="margin:18px 0 0">${btn('dvp','','打開測試面板，挑功能體驗','pri big')}${btn('aut','','看遊戲自己玩＋吐槽','teal big')}</div><div class="row" style="margin:10px 0 8px">${o?.day""")
    return s
