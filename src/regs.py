def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    z("/* ========= 聯名卡：發卡、抱怨、開包與圖鑑 ========= */",open('regs.js').read()+"/* ========= 聯名卡：發卡、抱怨、開包與圖鑑 ========= */")
    # 專屬餐點
    z("r:['beef','bacon','cheese','peanut']}};","r:['beef','bacon','cheese','peanut']},\n chefb:{n:'馬叔秘傳堡',p:149,lv:99,k:'b',r:['beef','bacon','onion','cheese','teri']}};")
    z("const has=k=>k=='secret'?!!S.secret:","const has=k=>k=='secret'?!!S.secret:k=='chefb'?rgP('ma'):")
    z("filter(k=>(k!='secret'||S.secret)&&","filter(k=>(MENU[k].lv<99||has(k))&&")
    # 好處
    z("(S.mk[k]??1)*(S.disc?.75:1)","(S.mk[k]??1)*(S.disc?.75:1)*(rgP('zhu')&&['lettuce','onion','potato','pickle'].includes(k)?.8:1)")
    z("S.ap=3+(S.lv>=5)+(S.lv>=8);","S.ap=3+(S.lv>=5)+(S.lv>=8)+rgP('qing');")
    z("S.goals=g.sort(()=>R()-.5).slice(0,3);cmDay()}","cmDay();qNew();if(rgP('zhe'))S[pick(SER).k]++;if(rgP('mi'))S.buzz+=2.5;for(const k in S.rg){const o=S.rg[k];if(o.wd&&S.day>=o.wd)rgWish(rgO(k),o)}}")
    i=s.index(" const g=[['serve',6+S.day");j=s.index("\n",i);s=s[:i]+s[j+1:]
    z("(S.war?.8:1)*(cOn()?1.12:1))};","(S.war?.8:1)*(cOn()?1.12:1))+(rgP('ke')?2:0)};")
    z("*(upg('cam')?.3:1))D.atk","*(upg('cam')?.3:1)*(rgP('fu')?.5:1))D.atk")
    z("const mx=T.pt*(1+upg('ac')*.2)*(S.day<3?1.25:1),","const mx=T.pt*(1+upg('ac')*.2)*(S.day<3?1.25:1)*(rgP('wei')?1.08:1),")
    z("S.clean=cl(S.clean-dt*(","S.clean=cl(S.clean-dt*(rgP('mei')?.75:1)*(")
    # 上門、點餐、用餐
    z("D.wk.push({own:1,","D.rgs=rgPlan();D.wk.push({own:1,")
    z("  if(D.school&&D.clk>730)","  if(D.rgs.length&&!D.end&&D.clk>=D.rgs[0].at){const r=D.rgs.shift();if(!rgSpawn(r.k)){r.at=D.clk+12;D.rgs.unshift(r)}}\n  if(D.school&&D.clk>730)")
    z("const dine=tb&&(R()<.75);","const dine=tb&&(c.rg||R()<.75);")
    z("<p>${P.msg||'我要 '+","<p>${P.msg||(c.rm&&!c.pk?rgSay(c):'')||'我要 '+")
    z("<span class=\"sm dim\">${c.T.n}</span></p></div>","<span class=\"sm dim\">${c.T.n}${c.rg?`　<span class=\"ht\">${hts(rgH(c.rg))}</span>`:''}</span></p></div>${c.rm&&!c.pk?`<div class=\"row\" style=\"margin-bottom:6px\">${btn('rgp',c.id,'想不起來，翻手帳')}</div>`:''}")
    z(" ok(){const c=D.cust.find(c=>c.id==D.posId);if(!c||!D.pos.e.length)return;"," ok(){const c=D.cust.find(c=>c.id==D.posId);if(!c||!D.pos.e.length)return;if(c.rg&&!rgOk(c))return render();")
    z("c.o=c.o.map(x=>x==k?n:x);c.sold=1;D.pos.e=[]}","c.o=c.o.map(x=>x==k?n:x);c.sold=1;c.pk=1;c.us=0;D.pos.e=[]}")
    z("bad?`<div style=\"margin-bottom:8px\">${btn('sold',bad","bad&&!(c.rm&&!c.pk)?`<div style=\"margin-bottom:8px\">${btn('sold',bad")
    z("&&c.w==1&&R()<([.24,.07]","&&c.w==1&&!c.rg&&R()<([.24,.07]")
    z("D.serve++;D.stars.push(s);if(s==5){D.five++;","D.serve++;qP('serve');if(c.rg)rgDone(c,s);D.stars.push(s);if(s==5){D.five++;qP('five');")
    z("c.w>1?'美食網紅小霓':''","c.rg?c.T.n:c.w>1?'美食網紅小霓':''")
    z("function storm(c){","function storm(c){if(c.rg)rgAdd(c.rg,-3);")
    z("if(c.hurt>0)T0=c.ouch,","if(!T0&&c.rg&&c.st!='eat')T0=c.T.n,bg='#ffdfea';if(!w&&c.rg&&!c.cht&&(c.st=='eat'||c.st=='seat'&&!(tk&&ready(tk))))T0='聊聊',bg='#ffdfea';if(c.hurt>0)T0=c.ouch,")
    z(":canAsk(c)&&!w?'ask|'+c.id:''",":c.rg&&!c.cht&&/eat|seat/.test(c.st)&&!w?'rgk|'+c.id:canAsk(c)&&!w?'ask|'+c.id:''",2)
    z("{const e=D.cust.filter(c=>c.st=='eat'&&canAsk(c));","for(const c of D.cust)if(c.rg&&!c.cht&&(c.st=='eat'||c.st=='seat')&&c.x==c.tx)later.push(btn('rgk',c.id,'跟'+c.T.n+'聊聊','rgb'));{const e=D.cust.filter(c=>c.st=='eat'&&canAsk(c));")
    # 任務計數
    z("D.rev+=p;c.paid=p}","D.rev+=p;c.paid=p;qS('rev',D.rev)}")
    z("assign();return t}\nfunction takeOrder","assign();qO(items);return t}\nfunction takeOrder")
    z("D.ups++;","D.ups++;qP('up');")
    z("function resultUI(k,h){","function resultUI(k,h){qP('prep');")
    z("if(n<1)return;S[Q.k]-=n;","if(n<1)return;S[Q.k]-=n;qP('pack',n);")
    z("if(!x||S.cash<p)return;S.cash-=p;x.n--;","if(!x||S.cash<p)return;S.cash-=p;x.n--;qP('shop');")
    z("if(!p)return;trG('s'+i,1);","if(!p)return;qP('shop');trG('s'+i,1);")
    z("function csPack(n){const p=csPackP(n);if(S.cash<p)return;","function csPack(n){const p=csPackP(n);if(S.cash<p)return;qP('shop');")
    # 結帳
    z(" S.cash-=w+rent+int;const inc="," if(!D.lost&&D.serve)qS('lost',1);qS('clean',Math.round(S.clean));S.cash-=w+rent+int;const inc=")
    i=s.index(" let gh='',gx=0;for(const[k,n,t]of S.goals)");j=s.index("\n",i);s=s[:i]+" const gh=S.q.map(q=>qRow(q,1)).join(''),gr=Object.entries(D.rgl||{});if(rgP('mr'))D.rv.push(review(5,'每次來都一樣好。這種穩定，比驚喜更難。',2,0,'帽子先生'));\n"+s[j+1:]
    i=s.index('<h3 style="margin-top:12px">每日目標${gx');j=s.index("${gh}</ul>",i)+len("${gh}</ul>")
    s=s[:i]+"""<h3 style="margin-top:12px">今日任務　${qN()}／3</h3>${gh}${gr.length?`<h3 style="margin-top:10px">今天來的常客</h3><p>${gr.map(([k,n])=>`${rgO(k).n} <span class="ht">${hts(rgH(k))}</span> 好感 ${n<0?'−'+-n:'＋'+n}`).join('<br>')}</p>`:''}"""+s[j:]
    z("function nextQ(){if(dlg.open||!lvQ.length","function nextQ(){if(!dlg.open&&mode=='hub'&&S?.rq?.length)return rgStory(...S.rq.shift());if(dlg.open||!lvQ.length")
    z("nextQ()}\nconst TB=","setTimeout(nextQ,0)}\nconst TB=")
    # 頁籤
    z("const TB={prep:'備料',card:","const TB={prep:'備料',quest:'任務',reg:'常客',card:")
    z("const PG={card:pgCard,","const PG={card:pgCard,quest:pgQ,reg:pgReg,")
    z("k=='card'?`（${cPk()}）`","k=='quest'?`（${qN()}/3）`:k=='card'?`（${cPk()}）`")
    z("h+='<p>沒有客人在櫃台。趁空檔先煎肉、收桌子。</p>';","h+='<p>沒有客人在櫃台。趁空檔先煎肉、收桌子。</p>'+`<h3 style=\"margin-top:10px\">今日任務　${qN()}／3</h3>`+S.q.map(q=>qRow(q,1)).join('');")
    z("const A={cshop()","const A={rgp(id){const c=D.cust.find(c=>c.id==id);if(c){c.pk=1;render()}},rgk(id){rgTalk(+id)},rgs(v){const[i,a]=v.split(':');rgTalk(+i,a);render()},rgv(k){rgView(k)},rgt(v){const[k,h]=v.split(':');rgStory(k,+h,1)},rgc(k){rgCard(k)},cshop()")
    # 存檔
    z("cmInit();ST.x=875;tab=S.ph","cmInit();S.rg??={};S.rq??=[];delete S.goals;if(!S.q||!S.qw)qNew();ST.x=875;tab=S.ph")
    z(",cp:10,cp2:10,",",rg:{},rq:[],cp:10,cp2:10,")
    z("xmas:['聖誕大餐'","reg1:['自己人','跟一位常客滿 5 顆心'],regall:['整條街的客廳','跟 10 位常客都滿 5 顆心'],quest:['任務達人','完成 30 個任務'],xmas:['聖誕大餐'")
    z(".svw{display:grid;",""".ht{color:#e0406a;letter-spacing:1px;white-space:nowrap;font-weight:400}.ht i{font-style:normal;color:#2c161333}
.rgg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px;margin-top:10px}.rgc{display:flex;gap:10px;align-items:center;text-align:start;padding:8px 10px;min-height:92px;background:#fff}.rgc>img,.rgc>svg{width:62px;height:68px;flex:none;border-radius:10px;background:#ffdfea}.rgc>span{flex:1;display:grid;gap:2px}.rgc b{font-size:18px;line-height:1.25}.rgc small{font-weight:500;font-size:13px;line-height:1.35}.rgc em{font-style:normal;font-size:13px;color:#1d5e22;font-weight:700}.rgc .bar{margin:2px 0}.rgc.no{border:2px dashed #2c161366;border-radius:9px;background:none}
.rgst{display:flex;gap:14px;align-items:center;margin-bottom:8px}.rgst>img,.rgst>svg{width:92px;height:100px;border-radius:12px;background:#ffdfea;flex:none}.rgst h2{margin:0}.rgt{font-size:18px;line-height:1.75;margin:10px 0}.rgr{color:#1d5e22}.rgo{display:grid;gap:8px;margin-top:12px}.rgo button{text-align:start;min-height:48px;white-space:normal;line-height:1.35}#dlg h3{margin-top:10px}button.rgb{background:#ffdfea;color:var(--ink)}
.qr{display:flex;gap:10px;align-items:center;padding:7px 0;border-bottom:2px solid #2c161318}.qr>div{flex:1;font-weight:700}.qr small{text-align:end;font-size:13px;line-height:1.35;white-space:nowrap}.qr .bar{display:block;margin-top:3px}.qk{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--mus);font-size:14px}.qr.ok .qk{background:var(--ok);color:#fff}.qr.ok>div{opacity:.6}
.wst{display:grid;grid-template-columns:repeat(9,1fr);gap:5px;max-width:460px;margin-top:8px}.wst i{aspect-ratio:1;border:2px dashed #2c161355;border-radius:50%;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:14px}.wst .gf{border:2px solid var(--red);color:var(--red)}.wst .on{background:var(--red);color:var(--mus);border:2px solid var(--red);font-size:18px}.cst .got{background:#dff0d8}
.svw{display:grid;""")
    return s
