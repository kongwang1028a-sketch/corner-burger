# 試玩後的修正
import re
MORE="""const TXM={
 good:['每一口都很滿足，吃完直接想外帶一份。','價格合理、餐點又快，已經加入口袋名單。','本來只是路過，結果吃到想辦會員。','老闆動作好俐落，看著就覺得好吃。','點什麼都沒踩雷，下次想試別的口味。','帶爸媽來吃，他們也說讚。'],
 ok:['普通好吃，下雨天懶得走遠就來這。','還可以，沒有特別驚豔但也不會後悔。','中規中矩，吃得飽就好。'],
 wait:['等太久了，午休都快結束才拿到。','排隊排到腿痠，餐點倒是還行。','等太久，旁邊比我晚到的都先吃了。'],
 q:['肉有點柴，要配飲料才吞得下去。','薯條軟軟的，沒有剛炸好的感覺。','味道不太對，可能火候沒抓好。'],
 clean:['桌子黏到袖子都沾上去了。','桌子黏黏的，自己拿衛生紙擦了三次。','地板踩起來會黏腳。','地板有污漬沒拖，走路要繞開。','垃圾桶旁邊有味道，換了個位子坐。','垃圾桶快爆了，我的紙盒只好帶回家。'],
 price:['吃完覺得可以去吃餐廳了，錢包好痛。','價格跟份量不成正比，下次只點飲料。'],
 wrong:['點錯餐了，反映之後也沒換。','點的和拿到的不一樣，店員還說是我記錯。'],
 sold:['專程來吃，結果賣完了，有點可惜。','排到我剛好賣完了，差一點點。'],
 left:['等不到人點餐，肚子更餓了。','站了好久，到離開都沒人招呼我。']};
for(const k in TXM)TXT[k].push(...TXM[k]);
const freshTx=l=>{const u=S.rvw.slice(0,14).map(r=>r.t),n=l.filter(t=>!u.includes(t));return n.length?n:l};
const fixRv=()=>{for(const r of S.rvw||[])if([...String(r.t??'')].length<2)r.t=pick(freshTx(TXT[r.s>=4?'good':r.s==3?'ok':r.s==2?'wait':'left']))};
const dirtTx=()=>{const w=[];if(D){if(D.tables.some(t=>t.st=='dirty'))w.push('桌子');if(D.spill.length)w.push('地板');if(D.trash>=4)w.push('垃圾桶')}const l=TXT.clean.filter(t=>!w.length||w.some(x=>t.startsWith(x)));return freshTx(l)};
"""
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    # 營業中升級：新餐點隔天早上才開賣，避免客人點了卻沒有材料和機器
    # 自己組漢堡：熟料和配料先替這張單留著；離開料理台一陣子就讓廚師接手
    z("!((D.bld.length||D.bb)&&target()?.i==i)","i!=mine")
    z("S.rdy.bun>0&&Object.keys(c).every(k=>SAUCE[k]||(COOK[k]?D.hold[k].length:S.rdy[k])>=c[k])","S.rdy.bun>(mine?1:0)&&Object.keys(c).every(k=>SAUCE[k]||(COOK[k]?D.hold[k].length:S.rdy[k])-(kp[k]||0)>=c[k])")
    z("  for(const t of D.tk)for(const i of t.it)if(!i.d&&MENU[i.k].k=='b'&&i!=mine","  const mine=myB(),kp=myKeep(mine);for(const t of D.tk)for(const i of t.it)if(!i.d&&MENU[i.k].k=='b'&&i!=mine")
    z("function ai(w){","""// 玩家正在組的那個漢堡：先看料對得上哪張單，沒動靜太久就當作放棄
function myB(){const n=D.bld.length+(D.bb?1:0),at=wb3()?W3.bon:!mob()||D.tab!='pos';if(n!=D.bn0||at&&!D.bas){D.bn0=n;D.bat=D.t}D.bas=at;if(!n||D.t-(D.bat||0)>(at?60:10))return null;
 const L=D.bld.map(b=>b.k),fit=r=>{const l=[...r];return L.every(k=>{const i=l.indexOf(k);return i>=0&&l.splice(i,1)})},T0=target();if(!T0||fit(MENU[T0.i.k].r))return T0?.i||null;for(const t of D.tk)for(const i of t.it)if(!i.d&&MENU[i.k].k=='b'&&fit(MENU[i.k].r))return i;return T0.i}
function myKeep(i){const o={};if(i){for(const k of MENU[i.k].r)o[k]=(o[k]||0)+1;for(const b of D.bld)if(o[b.k])o[b.k]--}return o}
function ai(w){""")
    # three.js 載入時會印一行「以後新版不支援」的提醒，只在載入那一刻擋掉
    t='<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>'
    z(t,'<script>window.cw_=console.warn;console.warn=()=>{}</script>'+t+'<script>console.warn=window.cw_;delete window.cw_</script>')
    z("mySync();S.cp??=10;","mySync();fixRv();S.cp??=10;")
    z("const active=()=>Object.keys(MENU).filter(k=>has(k)&&S.act[k]);","const active=()=>Object.keys(MENU).filter(k=>has(k)&&S.act[k]&&!(mode=='open'&&D?.mn&&!D.mn.includes(k)));")
    z(" D.rgs=rgPlan();"," D.mn=active();D.rgs=rgPlan();")
    z("toast('升到 '+S.lv+' 級！','good')}","toast('升到 '+S.lv+' 級！'+(mode=='open'&&Object.values(MENU).some(m=>m.lv==S.lv)?'新餐點明天早上開賣。':''),'good')}")
    # 通知跟著畫面走，不停在舊位置
    i=s.index("const st=$('#stage'),r=st&&!st.hidden&&mode!='title'");j=s.index("Q.append(d);",i);pos=s[i:j]
    s=s[:i]+"tPos();"+s[j:]
    z("const toast=(t,c='')=>{","const tPos=()=>{const Q=$('#toast');"+pos+"};\nconst toast=(t,c='')=>{")
    z("function frame(n){const dt=Math.min(.05,(n-last)/1000);last=n;","function frame(n){const dt=Math.min(.05,(n-last)/1000);last=n;if($('#toast').firstChild)tPos();")
    # 換頁籤回到該頁開頭
    z("tab(v){const o=tab;tab=v;","tab(v){const o=tab;if(o!=v)setTimeout(pgTop,0);tab=v;")
    z("const tPos=()=>{","const pgTop=()=>{const p=$('#pg'),t=$('#tb'),m=$('main');if(!p||!t||!m)return;const d=p.getBoundingClientRect().top-t.getBoundingClientRect().bottom-8;if(d<0){m.scrollBy(0,d);if(getComputedStyle(m).overflowY=='visible')scrollBy(0,d)}};\nconst tPos=()=>{")
    z("cran:'蔓越莓醬'","cran:'紅莓醬'")
    # 備料：提示、手感
    z("'%，會自動轉面。':'% 的皮，會自動轉面。'","'%，來回搓就會自動轉面。':'% 的皮，來回削就會自動轉面。'")
    z("沿著馬鈴薯左右削。","沿著馬鈴薯來回削，會自動轉面。")
    z("if(!cg.pd)cg.phi+=(cg.phT-cg.phi)*Math","cg.phi+=(cg.phT-cg.phi)*Math")
    z("sfx('peel')}}}cg.pp=p}","sfx('peel')}}if(o&&Math.abs(p[0]-o[0])>.015){const d=Math.sign(p[0]-o[0]);if(cg.ds&&d!=cg.ds&&cg.got>.5){peelUp();cg.pd=1;cg.sid++}cg.ds=d}}cg.pp=p}")
    z("`${N[i]}沾了 ${v}%`,k.c[i]>1.5?2:v>=85?1:null)","v>=100?`${N[i]}沾勻了，${i<2?'換下一盤':'可以拿起來了'}。`:`${N[i]}沾了 ${v}%`,k.c[i]>1.5?2:v>=85?1:null)")
    z("return{q,yf:.7+.45*e,h:q>.9?'裹得很均勻'","return{q,yf:.7+.45*Math.min(e,q+.05),h:q>.9?'裹得很均勻'")
    # 文字
    z("」他站在櫃台前，","」客人站在櫃台前，")
    z("或用 WASD 和方向鍵。拖曳","'+(matchMedia('(hover:none)').matches?'按左右箭頭':'用 WASD 和方向鍵')+'。拖曳")
    s,n=re.subn(r"'送餐到'\+\(t\.ty=='dine'\?tn\(t\)","'送餐到'+(t.ty=='dine'?' '+tn(t)",s)
    assert n,'送餐到'
    # 按下去畫面馬上跟著變（原本要等下一輪重畫，快速點餐時會覺得沒反應）
    z("addEventListener('pointerdown',()=>{down=true;","addEventListener('click',()=>{down=false},true);addEventListener('pointerdown',()=>{down=true;")
    # 輕點左右箭頭也會走一小段
    z("if(h)ST.held=+h.dataset.hold});for(const e of['pointerup','pointercancel','blur'])addEventListener(e,()=>{ST.held=ST.hz=0});","if(h){ST.held=+h.dataset.hold;ST.hb=Date.now()}});for(const e of['pointerup','pointercancel','blur'])addEventListener(e,()=>{const b=ST.hb,w=b?360-(Date.now()-b):0;ST.hz=0;if(w>0)setTimeout(()=>{if(ST.hb==b)ST.held=ST.hb=0},w);else ST.held=ST.hb=0});")
    # 應徵者和員工不會撞名
    z("n:pick(SN)+pick(GN),sp:","n:cName(),sp:")
    z("const cand=(b=0)=>","const cName=()=>{const l=[...(S.staff||[]),...(S.cand||[])];let n,i=0;do n=pick(SN)+pick(GN);while(l.some(e=>e.n.slice(1)==n.slice(1))&&++i<60);return n};\nconst cand=(b=0)=>")
    z("S.cand=[0,1,2].map(()=>cand());","S.cand=[];for(let i=0;i<3;i++)S.cand.push(cand());")
    # 評論：每類多幾句、近期不重複；嫌髒時講的是店裡真的髒的地方
    z("const AC={first:",MORE+"const AC={first:")
    z("CTXT.g:xm&&key=='good'&&R()<.45?XTXT:TXT[key])","CTXT.g:xm&&key=='good'&&R()<.45?XTXT:key=='clean'?dirtTx():freshTx(TXT[key]))")
    # 早上可以大掃除
    z(""":'快速備完全部（每批 25 分）','',!u.some(k=>ING[k].prep&&S.raw[k]))}""",""":'快速備完全部（每批 25 分）','',!u.some(k=>ING[k].prep&&S.raw[k]))}${S.ph=='am'&&S.clean<70?btn('scrub','','大掃除（1 體力、30 分鐘）','',S.ap<1):''}""")
    z("""親手備一批要 15 分鐘，手氣好還會多出幾份。'}</p>""","""親手備一批要 15 分鐘，手氣好還會多出幾份。'}</p>${S.ph=='am'&&S.clean<62?`<p style="margin-bottom:10px;color:var(--red)"><b>整潔只剩 ${Math.round(S.clean)}，客人會因為環境髒扣星。</b></p>`:''}""")
    z(" poster(){"," scrub(){if(!useAP())return;S.clean=cl(S.clean+35,0,100);sfx('mop');toast('裡裡外外刷過一遍，整潔 '+Math.round(S.clean)+'。','good');hub2();save()},\n poster(){")
    # 待辦列：好幾塊污漬合成一個按鈕
    z("for(const s of D.spill)j('spill',s.id,'拖地');","{const l=D.spill.filter(s=>!D.busy[jobKey('spill',s.id)]);if(l.length)a.push(btn('job','spills:0','拖地'+(l.length>1?`（${l.length}）`:'')));else if(D.spill.length)a.push('<button disabled>拖地中</button>')}")
    z("const[k,id]=v.split(':');if(addJob(D.wk[0],k,+id))","const[k,id]=v.split(':');if(k=='spills'){let n=0;for(const s of D.spill)n+=addJob(D.wk[0],'spill',s.id)||0;if(n){sf.tap();render()}return}if(addJob(D.wk[0],k,+id))")
    # 試吃：告訴玩家往哪個方向改
    z("const lbK=()=>{","""const lbTip=r=>{const q=lbTaste(r).q;let b=q+2,m='';if(r.length<7)for(const[k]of LBI)if(lbHas(k)){const v=lbTaste([...r,k]).q;if(v>b)b=v,m=k}if(m)return'下次試試：'+(['lettuce','onion','pickle'].includes(m)?'多一點蔬菜，口感會更好。':m=='cheese'?'加片起司會更香。':SAUCE[m]?'加一種對味的醬。':'肉的份量再多一點。');for(let i=0;i<r.length;i++){const v=lbTaste(r.filter((_,j)=>j!=i)).q;if(v>b)b=v,m=1}return m?'下次試試：料有點多，拿掉一樣看看。':'下次試試：換個主角，或換一種醬。'};
const lbK=()=>{""")
    z("<p class=\"sm\">建議售價 ${$$(lbP(lb.r,t.q))}</p>","${t.q<90?`<p>${lbTip(lb.r)}</p>`:''}<p class=\"sm\">建議售價 ${$$(lbP(lb.r,t.q))}</p>")
    # 結帳評論：最好、最差、最新各一則
    z("const rv=D.rv.slice(-3),row=","const r5=[...D.rv].sort((a,b)=>b.s-a.s),rv=[...new Set([r5[0],r5.at(-1),...D.rv.slice().reverse()].filter(Boolean))].slice(0,3).sort((a,b)=>b.s-a.s),row=")
    z("今天的評論</h3>","今天的評論"+"${D2.rv.length>3?`（共 ${D2.rv.length} 則）`:''}"+"</h3>")
    z(".svw{display:grid;","#cut+p{min-height:3.1em}.m-closing [data-a=bench]{display:none}\n.svw{display:grid;")
    return s
