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
    js=''.join(F(n+'.js') for n in['core','battle','ride','drive','market','contest','party','branch','photo','goal','roast'])
    # 3D
    z(" return{cardArt,",F('w3dev.js')+" return{cardArt,") if s.count(" return{cardArt,")==1 else z("\n return{dcLook",F('w3dev.js').join(["\n","\n return{dcLook"]))
    z("tickFx(dt);rd.render(sc,cam)","tickFx(dt);dvPre(dt);rd.render(sc,cam)",2)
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
    z("const toast=(t,c='')=>{","const toast=(t,c='')=>{if(mode!='title')setTimeout(()=>roHear(t),0);")
    z("if($('#toast').firstChild)tPos();","if($('#toast').firstChild)tPos();roPos();")
    # 疊在正式版的寵物、員工功能上
    z("toss,portrait,petPic,fp,K,setView(v)","toss,portrait,petPic,ride,shot,phCam,focusTo(i){auto=false;focus=i;nav.az=0;nav.el=.62;nav.z=1;const b=$('[data-a=focus]');if(b)b.textContent='對準：'+FO[i][0]},fp,K,setView(v)")
    z("petAct(dt);let qn=0;for(const c of D.cust){const w=c.x!=c.tx","petAct(dt);partyTick();let qn=0;for(const c of D.cust){if(c.car){carAct(c,dt);continue}const w=c.x!=c.tx")
    z("const pm=D.clk;petStep(dt);","const pm=D.clk;petStep(dt);carStep(dt);if(D.pty==null&&S.dv?.pt&&FL('party')&&!D.end&&D.clk>=(D.ptAt??=Math.max(780,D.clk+12)))D.pty=ptStart()||null;")
    z("eff:.7+e.mo/250})}sxLate();","eff:.7+e.mo/250})}D.wk=D.wk.filter(w=>!w.e||!brAway(w.e));sxLate();")
    z("${sxCard(e)}`","${sxCard(e)}${brAway(e)?'<b>今天在分店當店長</b>':''}`")
    z("D.wk.forEach((w,i)=>{if(w.zz>0)a.push","for(const c of D.cust)if(c.car&&c.st=='car'&&c.y<=309)a.push(btn('drv',c.id,'得來速點餐','glow'));D.wk.forEach((w,i)=>{if(w.zz>0)a.push")
    z("pet:'店寵物',lab:'自創漢堡',deco:'裝潢',","ev:'活動',pet:'店寵物',lab:'自創漢堡',br:'分店',deco:'裝潢',")
    z("const PG={pet:pgPet,lab:pgLab,","const PG={ev:pgEv,br:pgBr,pet:pgPet,lab:pgLab,")
    # 難度、體力、挑戰
    z("const save=()=>{if(!S||mode!='hub')return;","const save=()=>{if(!S||mode!='hub'||gvSnap)return;")
    z("const ach=k=>{if(S.ach[k])return;","const ach=k=>{if(S.ach[k]||gvSnap)return;")
    z("const gainXP=n=>{","const gainXP=n=>{if(gvSnap)return;")
    z("D.acc+=expect()*wave(D.clk)*dt*3/630;","if(!D.ch)D.acc+=expect()*gvRate()*wave(D.clk)*dt*3/630;")
    z("petStep(dt);carStep(dt);","petStep(dt);carStep(dt);gvStep(dt);")
    z("const p=price(c.o);S.cash+=p;","const p=gvPay(price(c.o));S.cash+=p;")
    z("if(kind=='stu')T=CT[1];","if(kind=='stu')T=CT[1];if(D.ch?.t)T=CT.find(t=>t.k==D.ch.t);")
    z("if(w.e)sxTick(w,dt);if(w.e&&(w.cd-=dt*w.eff*sxSpd(w))<=0&&!w.lt&&!(w.zz>0))ai(w)","if(w.e&&!(w.br>0))sxTick(w,dt);gvTick(w,dt);if(w.e&&(w.cd-=dt*w.eff*sxSpd(w)*gvSpd(w))<=0&&!w.lt&&!(w.zz>0)&&!(w.br>0))ai(w)")
    z("*(w.eff||1)*sxWalk(w);","*(w.eff||1)*sxWalk(w)*(w.br>0?1:Math.max(.55,gvSpd(w)));")
    z("setTag(g,w.hurt>0?w.ouch:'','#fff','#c8281f',2.9);if(!cl0)e.md!==(w.hurt>0?0:2)&&mood(g,e.md=w.hurt>0?0:2)","setBar(g,gvBar(w));setTag(g,w.hurt>0?w.ouch:'',w.br>0?'#dff3e4':'#fff',w.br>0?'#1d5e22':'#c8281f',2.9);{const m=w.hurt>0&&!(w.br>0)?0:2;if(!cl0)e.md!==m&&mood(g,e.md=m)}")
    z("*(.8+e.cr*.04)*sxQ(e)","*(gvTire()?.74+e.cr*.03:.8+e.cr*.04)*sxQ(e)")
    z("f.d=1;D.bld=[];sfx('wrap')","f.d=1;f.me=1;D.bld=[];sfx('wrap')")
    z("function deliver(t){const c=t.c;","function deliver(t){const c=t.c;gvHand(t);")
    z("s+=.24*petB('rab')","s+=(c.me?.45:0)+.24*petB('rab')")
    z("return a.concat(later).join('')}","return gvHud()+a.join('')+gvBtns()+later.join('')}")
    z("sxSettle();S.hist.push","sxSettle();gvSettle();S.hist.push")
    z("e.tr=b;delete e.rf;","e.tr=b;delete e.rf;gvC().rf++;")
    z("hub2();save();setTimeout(nextQ,0)}","hub2();save();setTimeout(()=>{nextQ();gvIntro()},0)}")
    z("reg:'常客',card:'聯名卡'","goal:'挑戰',reg:'常客',card:'聯名卡'")
    z("const PG={ev:pgEv,","const PG={goal:pgGoal,ev:pgEv,")
    z("  if(p.id=='me'&&mode=='hub'&&cOn()){","  if(p.id=='me'&&S?.gk)for(let i=0;i<S.gk;i++){const x=-w/2+.8+i*.56,y=h+.72;gl.a('box','#2c1613',x,y,-3.3,.5,.76,.06).a('box',GVI[i],x,y,-3.26,.4,.66,.05);b.a('box','#2c1613',x,y+.12,-3.22,.2,.24,.03).a('box','#2c1613',x,y-.12,-3.22,.05,.28,.03)}\n  if(p.id=='me'&&mode=='hub'&&cOn()){")
    # 新的一天
    z("S.day++;const ww=S.war;newDay();","brDay(news);S.day++;const ww=S.war;newDay();if(S.dv?.pt&&FL('party'))news.push('提醒：'+S.dv.pt.n+'的生日會在今天下午一點。');")
    # 分頁
    z("Object.keys(TB).filter(k=>am||k!='prep')","Object.keys(TB).filter(k=>(am||k!='prep')&&(k!='pet'||FL('pet'))&&(k!='goal'||FL('goal'))&&(k!='br'||FL('branch')))")
    z("${btn('cshop','','去卡牌店買賣','teal')}","${btn('cshop','','去卡牌店買賣','teal')}${FL('battle')?btn('bth','','卡牌對戰','teal'):''}")
    # 操作
    z("let last=performance.now(),rt=0;",js+F('acts.js')+"let last=performance.now(),rt=0;")
    z("window.__game={","window.__dev={GVS,gvStart,gvEnd,gvV,AUT,RO,auTick,auSet,roSet,DVGO,get mk(){return mk_},get rd(){return rd},get bt(){return btS},get ct(){return ct},get ph(){return ph},get g(){return dvG},cStat,CARDS,FL};window.__game={")
    z("""<div class="tt"><h1>街角速食店</h1>""","""<div class="tt"><h1>街角速食店<br><span style="font-size:.5em;background:var(--ink);color:var(--mus);border-radius:8px;padding:2px 12px">開發版</span></h1>""")
    z("""<div class="row" style="margin:18px 0 8px">${o?.day""","""<div class="row" style="margin:18px 0 0">${btn('dvp','','打開測試面板，挑功能體驗','pri big')}${btn('aut','','看遊戲自己玩＋吐槽','teal big')}</div><div class="row" style="margin:10px 0 8px">${o?.day""")
    return s
