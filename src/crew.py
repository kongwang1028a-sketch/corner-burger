# 店寵物、員工技能與個性（正式版功能，開發版疊在上面）
import os
H=os.path.dirname(os.path.abspath(__file__))+'/'
F=lambda n:open(H+n).read()
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:110],c);s=s.replace(a,k)
    z("em{font-style:normal}\n","em{font-style:normal}\n"+F('crew.css'))
    # 3D
    z("toss,portrait,fp,K,setView(v)","toss,portrait,petPic,fp,K,setView(v)")
    z("\n return{dcLook","\n"+F('pet3.js')+"\n return{dcLook")
    z("let qn=0;for(const c of D.cust){const w=c.x!=c.tx","petAct(dt);let qn=0;for(const c of D.cust){const w=c.x!=c.tx")
    z(" if(stealth)tickStealth(dt);"," if(stealth)tickStealth(dt);if(dvG&&dlg.open&&!document.hidden)dvG.tick(dt);")
    z("if(dlg.open)return;stealth=null;","if(dlg.open)return;stealth=null;dvStop();")
    # 寵物
    z("function step(dt){D.t+=dt;const pm=D.clk;","function step(dt){D.t+=dt;const pm=D.clk;petStep(dt);")
    z("if(c.card!=null)s+=CARDS[c.card][2]>1?.8:.25;","s+=.24*petB('rab')-(c.gr?.8:0);if(c.card!=null)s+=CARDS[c.card][2]>1?.8:.25;")
    z(" cmDay();qNew();"," cmDay();qNew();petDay();")
    z("lab:'自創漢堡',deco:'裝潢',","pet:'店寵物',lab:'自創漢堡',deco:'裝潢',")
    z("const PG={lab:pgLab,","const PG={pet:pgPet,lab:pgLab,")
    # 員工
    z("eff:.7+e.mo/250})}","eff:.7+e.mo/250})}sxLate();")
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
    z("S.hist.push({d:S.day,","sxSettle();S.hist.push({d:S.day,")
    z("const wage=e=>80+(e.sp+e.cr)*14;","const wage=e=>Math.round((80+(e.sp+e.cr)*14)*(sxBad(e)?.75:1));")
    z("解雇')}</div>`:btn('hire'","解雇')}</div>${sxCard(e)}`:sxNew(e)+btn('hire'")
    z("for(const r of D.roach)j('roach',r.id,'抓蟑螂','pri');","D.wk.forEach((w,i)=>{if(w.zz>0)a.push(btn('sxw',i,'叫'+w.e.n+'專心','glow'))});for(const r of D.roach)j('roach',r.id,'抓蟑螂','pri');")
    z("let last=performance.now(),rt=0;",F('pet.js')+F('staffx.js')+F('crew_acts.js')+"let last=performance.now(),rt=0;")
    return s
