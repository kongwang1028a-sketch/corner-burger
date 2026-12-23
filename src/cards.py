# 《星燼機兵》聯名卡：在聖誕造型之後套上
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    z("/* ========= 聖誕造型 ========= */",open('cards_data.js').read()+"\n/* ========= 聖誕造型 ========= */")
    z(" return{thumb,benchDo,reskin,gridTurn,",open('mech.js').read()+"\n return{cardArt,thumb,benchDo,reskin,gridTurn,")
    z("/* 送餐點換五星 */",open('cards_ui.js').read()+"\n/* 送餐點換五星 */")
    z("const TB={prep:'備料',","const TB={prep:'備料',card:'聯名卡',")
    z("TB[k]+(k=='rev'&&un?`（${un}）`:'')","TB[k]+(k=='rev'&&un?`（${un}）`:k=='card'?`（${S.cp}）`:'')")
    z("put('#pg','<div class=\"pn\">'+PG[tab]()+'</div>',1)}","put('#pg','<div class=\"pn\">'+PG[tab]()+'</div>',1);if(tab=='card')cFill()}")
    z("const PG={","const PG={card:pgCard,")
    z("const A={","const A={cbuy(n){n=+n;const c=n==50?690:150;if(S.cash<c)return;S.cash-=c;if(S.ph=='am')S.spent+=c;S.cp+=n;sf.coin();toast('進了 '+n+' 包聯名卡。','good');hub2();save()},cbon(){S.cbon=S.cbon?0:1;toast(S.cbon?'聯名活動開始，套餐送卡。':'聯名活動暫停，不會再送卡。');if(use3)drawStreet();hub2();save()},copen(n){cOpen(+n)},ctear(){cTear()},cok(){close();hub2()},cview(i){cView(+i)},cft(k){cft=k;hub2()},cdup(){let n=5;while(n>0){const k=Object.keys(S.cards).sort((a,b)=>S.cards[b]-S.cards[a])[0];if(S.cards[k]<2)return;S.cards[k]--;n--}S.cp++;sf.ok();toast('5 張重複卡換到 1 包。','good');hub2();save()},gripe(id){gripeDlg(+id)},\n cshoo(id){close();const go=()=>{const c=D?.cust.find(c=>c.id==id);if(!c||c.st!='gripe')return;if(S.rdy.bun<1&&!D.bld.length&&!Object.values(D.hold).some(h=>h.length))return landed('c'+id,{k:'rag',n:'抹布',c:'#9fb3ba'},[c.x,c.y]);D.cdn=0;D.shoo=1;if(use3)W3.toss('c'+id);else{const a=getAmmo();a&&landed('c'+id,a,[c.x,c.y])}render()};if(use3&&W3.bon)A.bench(false);use3?setTimeout(go,380):go()},\n cswap(id){close();const c=D.cust.find(c=>c.id==id);if(!c||S.cp<1)return;S.cp--;c.card=cDraw();const r=CARDS[c.card][2];if(r>0||R()<.5){c.emo='4★';c.mood=2;D.stars.push(4);D.rv.push(review(4,'店員很有耐心，還幫我換了一張卡。',c.w));leave(c);sf.ok();toast(c.T.n+'換到「'+CARDS[c.card][0]+'」，滿意地走了。','good')}else{c.gt=Math.max(c.gt,14);c.gn=0;toast('換到「'+CARDS[c.card][0]+'」，他還是不滿意。','bad')}render()},")
    # 存檔欄位；第一次送 10 包試水溫
    z("S=o;for(const k in ING){","S=o;S.cp??=10;S.cards??={};S.cbon??=1;for(const k in ING){")
    z(",tut:1,look:mk(",",tut:1,cp:10,cards:{},cbon:1,look:mk(")
    z("xmas:['聖誕大餐'","shoo:['不送','把奧客趕走 3 次'],cds:['收藏家','收集 25 種聯名卡'],cdall:['全卡制霸','50 種聯名卡全部收齊，獎金 $5,000'],xmas:['聖誕大餐'")
    # 客流與點餐
    z("*(S.war?.8:1))};","*(S.war?.8:1)*(cOn()?1.12:1))};")
    z("genOrder(t){const a=active();","genOrder(t){const a=active();if(cOn()&&!t.big&&R()<.38){const g=k=>a.filter(x=>MENU[x].k==k),q=['b','f','d'].map(g);if(q.every(x=>x.length))return xm&&R()<.4&&XSET.every(k=>a.includes(k))?[...XSET]:q.map(pick)}")
    z("t0:D.t};D.tk.push(t);","t0:D.t};D.tk.push(t);cGive(c,items,ty);")
    # 抱怨流程
    z("function finish(c){","function finish(c){if(c.cdis&&!c.hit&&!griper()){c.cdis=0;return gripe(c)}")
    z("s=cl(Math.round(s),1,5);if(c.gf)","if(c.card!=null)s+=CARDS[c.card][2]>1?.8:.25;s=cl(Math.round(s),1,5);if(c.gf)")
    z("pick(xm&&key=='good'","pick(c.card!=null&&key=='good'&&R()<.4?CTXT.g:xm&&key=='good'")
    z("let qi=0,wi=0;","let qi=0,wi=griper()?1:0;")
    z("(c.et-=dt)<0)finish(c)}else if(c.st!='out')","(c.et-=dt)<0)finish(c)}else if(c.st=='gripe')gripeTick(c,dt);else if(c.st!='out')")
    z("if(R()<.7)sp();if(c.st=='out')","if(R()<.7)sp();if(c.st=='gripe')return shoo(c,a.n);if(c.st=='out')")
    z("c.st!='out'&&c.T.k!='karen'&&!c.hit","c.st!='out'&&c.st!='gripe'&&c.T.k!='karen'&&!c.hit")
    z("if(c.T.k=='karen'){S.buzz+=3;for(const o of D.cust)if(o!=c&&o.st!='out')o.pt=Math.min(o.mx,o.pt+o.mx*.12);storm(c);toast('奧客被'+a.n+'砸走了，全店鼓掌！人氣上升。','good');sfx('clap');return}","if(c.T.k=='karen'){S.buzz+=3;if(c.paid&&D.tk.some(t=>t.c==c)){S.cash-=c.paid;D.rev-=c.paid}return shoo(c,a.n)}")
    z("let a;if(D.bld.length){a={k:'burger'","let a;if(D.shoo&&S.rdy.bun>0){S.rdy.bun--;a={k:'bun',n:'麵包'}}else if(D.bld.length){a={k:'burger'")
    z("sfx('throw');return a}","sfx('throw');D.shoo=0;return a}")
    z("function toss(k,pt){if(vw()&&!pt){","function toss(k,pt){if(k&&!acts.get(k))return;if(vw()&&!pt&&!k){")
    z("for(const t of D.tk)if(ready(t))j('deliver'","{const g=griper();if(g)a.push(btn('gripe',g.id,'奧客在抱怨卡片','glow'))}for(const t of D.tk)if(ready(t))j('deliver'")
    z("else if(c.emo)T0=c.emo,fg='#b45f00';","else if(c.st=='gripe')T0='抱怨',bg='#c8281f',fg='#fff';else if(c.emo)T0=c.emo,fg='#b45f00';")
    z("canAsk(c)&&!w?'ask|'+c.id:''","c.st=='gripe'?'gripe|'+c.id:canAsk(c)&&!w?'ask|'+c.id:''",2)
    z("const md=c.st=='out'?c.mood:","const md=c.st=='gripe'?0:c.st=='out'?c.mood:")
    z("setBar(g,c.st=='out'||c.st=='eat'?null:p)","setBar(g,c.st=='out'||c.st=='eat'?null:c.st=='gripe'?cl(c.gt/30,0,1):p)")
    z("else if(c.emo)b=bub(","else if(c.st=='gripe')b=bub(bt('抱怨','#fff'),'#c8281f');else if(c.emo)b=bub(")
    # 結帳
    z("位，走掉 <b>${D2.lost}</b> 位","位，走掉 <b>${D2.lost}</b> 位${D2.cg?`，送出 <b>${D2.cg}</b> 張聯名卡`:''}")
    z("row('食材',$$(-S.spent))","row('食材與卡包',$$(-S.spent))")
    # 店裡與街上的宣傳
    z("  // 兩側矮牆，門在左邊","  if(cOn()){[[1,-4.95],[7,-2.75],[14,-.55]].forEach(([i,x])=>{b.a('box','#2c1613',x,.47,-1.63,.74,.9,.05);cPic(sc,i,.66,.82,x,.47,-1.595)});b.a('box','#2c1613',-8.5,1.12,-6.35,1.36,2.1,.08,-.06);cPic(sc,0,1.24,1.62,-8.5,1.0,-6.29,-.06);const t=sign(CSN+' 聯名',1.24,.3,'#c8281f');t.position.set(-8.5,1.98,-6.35);t.rotation.x=-.06;sc.add(t)}\n  // 兩側矮牆，門在左邊")
    z("  g.add(b.m(),gl.m(BM));const gz=","  if(p.id=='me'&&mode=='hub'&&cOn()){cPic(g,0,.95,1.25,-w/2+1.7,1.32,-3.5);cPic(g,7,.95,1.25,-w/2+2.8,1.32,-3.5)}\n  g.add(b.m(),gl.m(BM));const gz=")
    z(" const LH=l=>FL[l][2];"," const LH=l=>FL[l][2];\n const cTx={},cPic=(par,i,w,h,x,y,z_,rx=0)=>{if(!cTx[i]){const u=cardArt(i);if(!u)return;cTx[i]=new T.TextureLoader().load(u);cTx[i].colorSpace=T.SRGBColorSpace}const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:cTx[i]}));m.position.set(x,y,z_);m.rotation.x=rx;par.add(m)};") if s.count(" const LH=l=>FL[l][2];")==1 else z("LH=l=>FL[l][2]","LH=l=>FL[l][2],cTx={},cPic=(par,i,w,h,x,y,z_,rx=0)=>{if(!cTx[i]){const u=cardArt(i);if(!u)return;cTx[i]=new T.TextureLoader().load(u);cTx[i].colorSpace=T.SRGBColorSpace}const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:cTx[i]}));m.position.set(x,y,z_);m.rotation.x=rx;par.add(m)}")
    z("em{font-style:normal}","""em{font-style:normal}
.cd{position:relative;display:flex;flex-direction:column;padding:4px;gap:0;aspect-ratio:3/4.45;min-height:0;min-width:0;width:100%;border:0;border-radius:9px;background:linear-gradient(160deg,var(--rc),#1b1620 160%);color:#fff;overflow:hidden;box-shadow:0 2px 0 #2c1613,0 0 0 2px #2c1613;font-weight:900;text-align:start}
button.cd:hover{transform:translateY(-2px)}.cd .ct{display:flex;justify-content:space-between;align-items:center;font-size:11px;line-height:1.35;padding:0 3px}.cd .ct em{background:#fff;color:var(--rc);border-radius:4px;padding:0 4px}
.cd .ca{flex:1;min-height:0;display:grid;place-items:center;background:var(--fc);border-radius:5px;overflow:hidden;position:relative}.cd .ca img{width:100%;height:100%;object-fit:cover;display:block}.cd .cn{font-size:12px;line-height:1.55;text-align:center;white-space:nowrap;overflow:hidden}
.cd .cx{position:absolute;right:7px;bottom:24px;background:#2c1613;border-radius:5px;padding:0 5px;font-size:12px;line-height:1.5}.cd.un.un{background:#cfcac3;color:#6d645d;box-shadow:0 0 0 2px #b3aca4}.cd.un .ca{background:#e4e0da}.cd.un .ca::after{display:none}.cd .q{font-style:normal;font-size:34px;color:#b3aca4}
.cd.r3 .ca::after,.cd.r4 .ca::after,.cd.r2 .ca::after{content:'';position:absolute;inset:0;background:linear-gradient(115deg,#0000 30%,#fff9 45%,#9ff6 50%,#f9f6 55%,#0000 70%) 0 0/300% 100%;mix-blend-mode:overlay;animation:holo 3.6s linear infinite}.cd.r4{background:linear-gradient(120deg,#ff5a4a,#ffd34d,#4fd07a,#5cc8ff,#c06aff,#ff5a4a)}.cd.r3{background:linear-gradient(150deg,#ffe28a,#c97a00 55%,#ffe28a)}@keyframes holo{from{background-position:140% 0}to{background-position:-160% 0}}
.cg{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px;margin-top:10px}.tabs2{display:flex;flex-wrap:wrap;gap:6px}.tabs2 button{min-height:38px;padding:2px 11px}
.chd{display:flex;gap:10px;justify-content:space-between;align-items:flex-start}.chd button{flex:none}.cst{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}.cst div{border:2px solid var(--ink);border-radius:8px;padding:4px 8px;background:#fff;text-align:center}.cst span{display:block;font-size:13px}.cst b{font-size:21px;line-height:1.2}
.cv{display:grid;grid-template-columns:minmax(150px,240px) minmax(0,1fr);gap:16px;align-items:start}.cv .cd .cn{font-size:15px}.cs{display:grid;grid-template-columns:auto 1fr 28px;gap:8px;align-items:center;font-size:14px}.cs .bar{height:10px}.gdl{display:grid;grid-template-columns:minmax(110px,170px) minmax(0,1fr);gap:14px;margin-top:10px;align-items:start}.gdl .row{gap:4px}.gdl .row .sm{margin-bottom:6px}
@media(max-width:480px){.cv{grid-template-columns:1fr}.cv>.cd{max-width:210px;margin:auto}.cg{grid-template-columns:repeat(4,1fr);gap:7px}.cd .cn{font-size:10.5px}.cd .ct{font-size:10px}}
.pk{display:grid;place-items:center;gap:10px;padding:6px 0;text-align:center;font-weight:700}.pack{position:relative;width:190px;height:270px;padding:26px 12px 10px;display:flex;flex-direction:column;align-items:center;border:3px solid var(--ink);border-radius:6px;background:linear-gradient(160deg,#1d2c55,#37509a 45%,#1d2c55);color:#fff;overflow:visible;animation:pkf 1.6s ease-in-out infinite}.pack b{font-size:27px;line-height:1.1;font-weight:900;text-shadow:0 2px 0 #c8281f}.pack small{font-size:11px;font-weight:700}.pack img{flex:1;min-height:0;width:100%;object-fit:cover;object-position:50% 20%;border-radius:4px;margin:6px 0 4px}.pack i{font-style:normal;font-size:13px}.pz{position:absolute;left:-3px;right:-3px;top:-3px;height:20px;background:repeating-linear-gradient(90deg,#c9d2da 0 6px,#eef2f5 6px 12px);border:3px solid var(--ink);border-radius:6px 6px 0 0;transition:transform .35s,opacity .35s;transform-origin:0 50%}
.pack.t3,.pack.t4{box-shadow:0 0 26px 6px #ffc42b}.pack.t2{box-shadow:0 0 20px 4px #b98aff}.pack.go{animation:pkx .42s forwards}.pack.go .pz{transform:translate(60px,-40px) rotate(24deg);opacity:0}@keyframes pkf{50%{transform:translateY(-5px) rotate(.6deg)}}@keyframes pkx{40%{transform:scale(1.07) rotate(-2deg)}100%{transform:scale(.7) translateY(40px);opacity:0}}
.rv{grid-template-columns:repeat(auto-fill,minmax(104px,1fr))}.rv.one{grid-template-columns:minmax(0,210px);justify-content:center}.rv.one .cn{font-size:16px}.fl{position:relative;animation:flp .5s var(--d) both}@keyframes flp{from{transform:perspective(600px) rotateY(110deg) scale(.8);opacity:0}}.nw{position:absolute;top:-6px;right:-5px;background:var(--red);color:#fff;font-weight:900;font-size:11px;border-radius:5px;padding:1px 6px;border:2px solid var(--ink)}@media(max-width:480px){.rv:not(.one){grid-template-columns:repeat(4,1fr);gap:8px 6px}}@media (prefers-reduced-motion:reduce){.pack,.fl,.cd .ca::after{animation:none!important}}""")
    return s
