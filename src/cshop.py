def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    z("/* 送餐點換五星 */",open('cshop.js').read()+"\n/* 送餐點換五星 */")
    z(" S.goals=g.sort(()=>R()-.5).slice(0,3)}"," S.goals=g.sort(()=>R()-.5).slice(0,3);cmDay()}")
    z("ST.x=875;tab=S.ph=='pm'?'rev':'prep';hub()}","cmInit();ST.x=875;tab=S.ph=='pm'?'rev':'prep';hub()}")
    z("const A={cbuy(n){","const A={cshop(){csay='';csOpen('buy')},cst(t){csOpen(t)},csx(){close();hub2()},csb(i){csBuy(+i)},css(i){csSell(+i)},csp(n){csPack(+n)},csdup(){csDup()},cshg(k){csHg(k)},csg(v){csGo(v)},csd(i){csHist(+i)},csh2(i){csHist(+i,1)},cbuy(n){")
    z(" if(id=='bank')return open("," if(id=='cs')return csay='',csOpen('buy');\n if(id=='bank')return open(")
    # 賣光的卡留在圖鑑
    z("cKey(s).map(i=>S.cards[i]).reduce((t,n)=>t+n-1,0)","cKey(s).map(i=>S.cards[i]).reduce((t,n)=>t+Math.max(0,n-1),0)")
    z("cft=='own'?S.cards[i]:","cft=='own'?S.cards[i]!=null:")
    z("cardH(i,{lock:!S.cards[i],n:S.cards[i],act:S.cards[i]?1:0})","cardH(i,{lock:S.cards[i]==null,n:S.cards[i],act:S.cards[i]!=null})")
    z("cgot.push([i,!S.cards[i]])","cgot.push([i,S.cards[i]==null])")
    z("${o.n>1?`<span class=\"cx\">×${o.n}</span>`:''}","${o.n>1||o.n===0?`<span class=\"cx\">${o.n?'×'+o.n:'已售出'}</span>`:''}")
    z("${btn('cdup','','5 張重複換 1 包','',d<5)}</div>","${btn('cdup','','5 張重複換 1 包','',d<5)}${btn('cshop','','去卡牌店買賣','teal')}</div>")
    z("持有 ${S.cards[i]||0} 張</p>","持有 ${S.cards[i]||0} 張　市價 $${cF(cMk(i))} ${pct(cChg(i))}</p>")
    z("${SER[cSer(i)].e}</p></div></div>${endRow(btn('x','','關閉'))}`);cFill()}","${SER[cSer(i)].e}</p></div></div>${endRow(btn('csh2',i,'歷史價格'),btn('x','','關閉'))}`);cFill()}")
    z("shoo:['不送'","trade:['卡牌大亨','靠賣卡賺到 $3,000'],shoo:['不送'")
    # 街上的店面
    z("const ST={W:2950,","const ST={W:3450,")
    z("{id:'bank',n:'街角信用社'","{id:'cs',n:CSH,x:2990,w:340,h:250,wall:'#e6defa',col:'#5a3fa8',crowd:4,extra:`<g transform=\"translate(3160,96)\" stroke=\"#2c1613\" stroke-width=\"3\"><rect x=\"-58\" y=\"-40\" width=\"44\" height=\"62\" rx=\"5\" fill=\"#2f6fd0\" transform=\"rotate(-16)\"/><rect x=\"14\" y=\"-40\" width=\"44\" height=\"62\" rx=\"5\" fill=\"#ee8fb4\" transform=\"rotate(16)\"/><rect x=\"-23\" y=\"-52\" width=\"46\" height=\"66\" rx=\"5\" fill=\"#ffc42b\"/></g>`},\n {id:'bank',n:'街角信用社'")
    z("for(let i=0;i<34;i++){const h=","for(let i=0;i<41;i++){const h=");z("for(let i=0;i<9;i++)tree(b,L+5","for(let i=0;i<11;i++)tree(b,L+5")
    z("for(let i=0;i<26;i++){const h=90","for(let i=0;i<31;i++){const h=90")
    z("lamps=[660,1475,2310]","lamps=[660,1475,2310,2950]");z("for(const x of[660,1475,2310])s+=","for(const x of[660,1475,2310,2950])s+=")
    z("m.rotation.x=rx;par.add(m)}","m.rotation.x=rx;par.add(m);return m}")
    z("  if(p.id=='bank')b.a('cyl','#ffc42b'","  if(p.id=='cs')[[3,-1.05,.28],[56,1.05,-.28],[0,0,0]].forEach(([i,X,a],k)=>{b.a('box','#2c1613',X,h+1.35+(k==2?.18:0),-4.9+k*.12,1.5,2.05,.08,0,0,a);const m=cPic(g,i,1.34,1.8,X,h+1.35+(k==2?.18:0),-4.85+k*.12);if(m)m.rotation.z=a});\n  if(p.id=='bank')b.a('cyl','#ffc42b'")
    z(".pk{display:grid;",""".cr{border-bottom:2px solid #2c161322;padding:7px 0;display:flex;gap:8px;align-items:center;flex-wrap:wrap}.ct2{flex:1 1 230px;display:flex;align-items:center;gap:9px;border:0!important;background:none!important;padding:2px;text-align:start;min-height:0;box-shadow:none}.ct2:hover .nm b{text-decoration:underline}.th{flex:none;width:44px;height:58px;border-radius:5px;overflow:hidden;background:var(--fc);display:grid;place-items:center;font-size:22px;color:#8b8078;border:2px solid var(--ink)}.th img{width:100%;height:100%;object-fit:cover}.cr .nm{flex:1;min-width:0;display:flex;flex-direction:column}.cr .nm em{font-style:normal;background:var(--rc);color:#fff;border-radius:4px;padding:0 5px}.pr{flex:none;display:flex;flex-direction:column;align-items:flex-end}.spk{width:74px;height:26px}.chg{font-weight:900}.chg.u{color:#b3202c}.chg.d{color:#1d6b2e}.ra{display:flex;gap:6px;align-items:center;margin-left:auto}.ra>.sm:first-child{margin-right:auto;padding-inline-end:8px}@media(max-width:560px){.cr:not(.pk2) .ra{flex:1 1 100%;padding-left:55px}}.ra button{min-height:40px;padding:2px 11px}.ok2{color:var(--ok);font-weight:900}.trs{display:grid;grid-template-columns:auto 1fr auto;gap:9px;align-items:center;margin:9px 0 4px}.trs .bar{height:13px}.csh .tabs2{margin:9px 0 6px}.nws{background:#f3ecd8;border-radius:8px;padding:7px 10px;margin:6px 0}.chx{width:100%;max-width:560px;display:block;margin:4px 0;touch-action:pan-y;cursor:crosshair}
.pk{display:grid;""")
    return s
