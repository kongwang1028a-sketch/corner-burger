# 員工體力、難度、挑戰關卡、金鏟子評鑑（正式版功能，疊在 crew 之後）
import os
H=os.path.dirname(os.path.abspath(__file__))+'/'
F=lambda n:open(H+n).read()
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:110],c);s=s.replace(a,k)
    z("em{font-style:normal}\n","em{font-style:normal}\n"+F('goal.css'))
    # 難度、體力、挑戰
    z("const save=()=>{if(!S||mode!='hub')return;","const save=()=>{if(!S||mode!='hub'||gvSnap)return;")
    z("const ach=k=>{if(S.ach[k])return;","const ach=k=>{if(S.ach[k]||gvSnap)return;")
    z("const gainXP=n=>{","const gainXP=n=>{if(gvSnap)return;")
    z("D.acc+=expect()*wave(D.clk)*dt*3/630;","if(!D.ch)D.acc+=expect()*gvRate()*wave(D.clk)*dt*3/630;")
    z("const pm=D.clk;petStep(dt);","const pm=D.clk;petStep(dt);gvStep(dt);")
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
    z("""+`<h3 style="margin-top:10px">今日任務　${qN()}／3</h3>`+S.q.map(q=>qRow(q,1)).join('');""","""+(D.ch?`<h3 style="margin-top:10px">${D.ch.n}</h3><p>${D.ch.d}</p>${D.ch.g.map((x,i)=>`<p>${gvS3(i+1)}　${gvGoal(D.ch,i)}</p>`).join('')}`:`<h3 style="margin-top:10px">今日任務　${qN()}／3</h3>`+S.q.map(q=>qRow(q,1)).join(''));""")
    z("sxSettle();S.hist.push","sxSettle();gvSettle();S.hist.push")
    z("e.tr=b;delete e.rf;","e.tr=b;delete e.rf;gvC().rf++;")
    z("hub2();save();setTimeout(nextQ,0)}","hub2();save();setTimeout(()=>{nextQ();gvIntro()},0)}")
    z("reg:'常客',card:'聯名卡'","goal:'挑戰',reg:'常客',card:'聯名卡'")
    z("const PG={pet:pgPet,","const PG={goal:pgGoal,pet:pgPet,")
    z("  if(p.id=='me'&&mode=='hub'&&cOn()){","  if(p.id=='me'&&S?.gk)for(let i=0;i<S.gk;i++){const x=-w/2+.8+i*.56,y=h+.72;gl.a('box','#2c1613',x,y,-3.3,.5,.76,.06).a('box',GVI[i],x,y,-3.26,.4,.66,.05);b.a('box','#2c1613',x,y+.12,-3.22,.2,.24,.03).a('box','#2c1613',x,y-.12,-3.22,.05,.28,.03)}\n  if(p.id=='me'&&mode=='hub'&&cOn()){")
    z("let last=performance.now(),rt=0;",F('goal.js')+"let last=performance.now(),rt=0;")
    return s
