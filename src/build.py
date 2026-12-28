import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('index2d.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
r("Mustard yellow and ketchup red cartoon look.","Low-poly 3D dollhouse restaurant and 3D street with switchable overview, follow and first-person cameras, plus a flat 2D view, in mustard yellow and ketchup red.")
r("#stage.title{height:clamp(300px,56vh,560px)}","""#stage.title{height:clamp(300px,56vh,560px)}
#stage.v3{height:clamp(300px,42vw,54vh);min-height:300px;overflow:hidden}#stage.v3.in{background:#7fcad4;overflow:hidden}#stage.v3.title{height:clamp(320px,60vh,600px)}
#stage>p{padding:40px 16px;text-align:center;font-weight:900;font-size:20px}
.cam{position:absolute;top:10px;right:12px;display:flex;gap:6px}.cam button{min-width:46px}.arrows{align-items:flex-end}
#mn{height:210px;border-radius:9px;overflow:hidden;position:relative;margin:10px 0}#mn #gx{position:absolute;right:22%;top:8px;font-weight:900;font-size:24px;color:var(--red)}#b3{padding:0;overflow:hidden}""")
r('<div id="stage" class="title"></div>','<div id="stage" class="title"><p>正在布置 3D 街道…</p></div>')
r("\n<script>\n{\n'use strict';","\n<script src=\"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js\"></script>\n<script>\n{\n'use strict';")
r("function drawStreet(){","function drawStreet(){if(use3)return W3.street();$('#stage').style.background='';")
r("function tickStreet(dt){","function tickStreet(dt){if(use3)return W3.tickStreet(dt);")
r("let still=matchMedia('(prefers-reduced-motion:reduce)').matches;","")
r("/* ========= 街景 ========= */","let still=matchMedia('(prefers-reduced-motion:reduce)').matches;\n/* ========= 街景 ========= */")
r("function drawShop(){","function drawShop(){if(use3)return W3.shop();$('#stage').style.background='';")
r("function drawActors(){","function drawActors(dt){if(use3)return W3.actors(dt);")
r("drawActors();\n","drawActors(dt);if(use3){if(mode=='open')W3.brd(D.bld.map(b=>b.k),dt)}if(use3&&stealth)W3.sneak(dt);\n")
r("if(D&&(mode=='open'||mode=='closing'))drawActors(dt);if(use3){","if(D&&(mode=='open'||mode=='closing'))drawActors(dt);if(use3&&D){")
r("$('#dsg').textContent='休息中'","$('#dsg')&&($('#dsg').textContent='休息中')")
r("$('#act').style.pointerEvents='none'","$('#act')?.style.setProperty('pointer-events','none')")
r("$('#dark').setAttribute('opacity','.22')","$('#dark')?.setAttribute('opacity','.22');if(use3)W3.closing()")
r("let mt=0;function mopAt(e){const g","let mt=0;function mopAt(e){if(use3){if(e.target.tagName!='CANVAS')return;const s=W3.mop(e);if(!s||performance.now()-mt<70)return;mt=performance.now();wipe(s);return}const g")
r("if(--s.hp<=0){D.spill=D.spill.filter(x=>x!=s);S.clean=cl(S.clean+3,0,100);sf.tap();closeUI()}}","wipe(s)}\nfunction wipe(s){if(--s.hp<=0){D.spill=D.spill.filter(x=>x!=s);S.clean=cl(S.clean+3,0,100);sf.tap();closeUI()}}")
r('<div class="brd">${stack(L,0)}</div>','''${use3?'<div class="brd" id="b3"></div>':`<div class="brd">${stack(L,0)}</div>`}''')
i=s.index('<svg viewBox="0 0 400 190"');j=s.index('</svg>',s.index('id="gx"',i))+6
s=s[:i]+'${use3?\'<div id="mn"><span id="gx"></span></div>\':`'+s[i:j]+'`}'+s[j:]
r("function guard(){const g=$('#grd'),s=stealth;if(!g)return;","function guard(){const g=$('#grd'),s=stealth;if(use3&&$('#gx'))$('#gx').textContent=s.look==1?'！':s.look==2?'在看你':'';if(!g)return;")
r("const A={\n","const A={\n zin(){W3.zoom(.82)},zout(){W3.zoom(1.22)},focus(){W3.focus()},visit(v){visit(v)},view(){use3=!use3;try{localStorage.setItem(VK,use3?'3d':'2d')}catch{}close();drawStreet();toast(use3?'已切換成 3D 畫面。':'已切換成 2D 畫面。')},\n")
r("${btn('home','','回標題畫面')}","${W3?btn('view','',use3?'切換成 2D 畫面':'切換成 3D 畫面'):''}${btn('home','','回標題畫面')}")
r("上方的街景可以走動，方向鍵或點建築物都行。","${use3?'上方的街道可以走動：點建築物或地面，或用 WASD 和方向鍵。拖曳畫面能轉鏡頭。':'上方的街景可以走動，方向鍵或點建築物都行。'}")
r("也可以直接點店裡的桌子。</p>","也可以直接點店裡的桌子${use3?'和爐台。拖曳畫面轉鏡頭，右上角可以切換視角':''}。</p>")
r("if(mode=='hub'&&!dlg.open){if(e.key=='ArrowLeft')ST.held=-1,e.preventDefault();if(e.key=='ArrowRight')ST.held=1,e.preventDefault()}","if(mode=='hub'&&!dlg.open&&!e.ctrlKey&&!e.metaKey){const k=e.key.toLowerCase();if(k=='arrowleft'||use3&&k=='a')ST.held=-1,e.preventDefault();if(k=='arrowright'||use3&&k=='d')ST.held=1,e.preventDefault();if(use3){if(k=='w')ST.hz=-1;if(k=='s')ST.hz=1;if(k=='e'&&W3.near()&&!e.repeat)visit(W3.near());ST.run=e.shiftKey}}")
r("if(/Arrow/.test(e.key))ST.held=0});","if(/^(Arrow.*|[ad])$/i.test(e.key))ST.held=0;if(/^[ws]$/i.test(e.key))ST.hz=0;if(e.key=='Shift')ST.run=0});")
r("addEventListener(e,()=>ST.held=0);","addEventListener(e,()=>{ST.held=ST.hz=0});")
r("window.__game={","window.__game={W3,get v3(){return use3},")
r("/* ========= 準備 / 夜晚 ========= */",open('w3.js').read()+"\n/* ========= 準備 / 夜晚 ========= */")
r("hot?.ready?hot.ready(boot)","document.fonts?.load?.('900 40px \"Chiron GoRound TC\"','街角速食店咕咕霸炸雞巨人漢堡飛碟披薩').then(f=>f.length&&use3&&W3.refont(),()=>{});\nhot?.ready?hot.ready(boot)")
r("return D.trash>=1&&[690,304]","return D.trash>=1&&(use3?[212,318]:[690,304])")
r("const head=(p,m=2)=>","const head=(p,m=2)=>use3?`<img alt=\"\" src=\"${W3.portrait(p,m)}\">`:")
r("HAIR=[","HAIR=[")
r("const HAT={","HAIR[5]=HAIR[2];HAIR[6]=HAIR[1];const HAT={")
r("hr:ri(0,4),...o","hr:ri(0,6),...o")
r("if(T.k=='karen')look=mk({hr:2,sh:'#c2557a',gl:1});","if(T.k=='karen')look=mk({hr:6,sh:'#c2557a',gl:1});look.o={office:'suit',stu:'uniform',old:'vest',tour:'tour',karen:'dress',inf:'dress'}[T.k];")
r('''<svg viewBox="-30 -112 60 66" data-m="${r.host>40?0:r.host>15?1:2}">${face({sk:SK[i],hc:HC[i+1],hr:[4,2,3][i],hat:i==2?'tall':'',htc:'#2f7d5b',gl:i==1})}</svg>''',"${head(BOSS[i],r.host>40?0:r.host>15?1:2)}")
r("function rivalDlg(i){","const BOSS=[0,1,2].map(i=>({sk:SK[i],hc:HC[i+1],hr:[4,2,3][i],hat:i==2?'tall':'',htc:'#2f7d5b',gl:i==1,sh:['#e2711d','#274690','#2f7d5b'][i],pt:'#333',o:['tee','suit','vest'][i]}));\nfunction rivalDlg(i){")
r(".say>svg{",".say>svg,.say>img{")
r("#b3{padding:0;overflow:hidden}","#b3{padding:0;overflow:hidden}.it img{width:100%;display:block}\n.cam{flex-wrap:wrap;justify-content:flex-end;left:12px;pointer-events:none}.cam button{pointer-events:auto}#stage.v3.fp{height:clamp(340px,50vw,64vh)}.fp [data-a=focus],.fp [data-a=zin],.fp [data-a=zout],.fp [data-hold]{display:none}.arrows.shop,.fp .arrows{justify-content:center}\n.joy,.xh{display:none}@media(hover:none){.fp .joy{display:block}}.joy{position:absolute;left:14px;bottom:14px;width:112px;height:112px;border-radius:50%;background:#2c161366;border:3px solid #fff;touch-action:none}.joy i{position:absolute;inset:32px;border-radius:50%;background:#fff;pointer-events:none}.eye .xh{display:block;position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#fff;border:2px solid var(--ink);pointer-events:none}")
r("const A={\n","const A={\n vw(){W3.setView((W3.view+1)%3);if(W3.view&&!S.vt){S.vt=1;toast(matchMedia('(hover:none)').matches?'左下搖桿走路，拖曳畫面轉頭，也可以點地板走過去。':'WASD 走路，拖曳畫面或左右鍵轉頭，E 互動，V 換視角。')}},aim(){const[k,v]=W3.aim().split('|');if(k)A[k]?.(v)},auto(at){const n=need(),L=at=='drink'?active().filter(k=>MENU[k].k=='d'):Object.keys(COOK).filter(k=>COOK[k].at==at&&active().some(m=>m==k||MENU[m].r?.includes(k)));const g=[...D.grill,...D.fry],k=L.find(k=>(n[k]||0)>D.hold[k].length+g.filter(s=>s?.k==k).reduce((a,s)=>a+s.n,0))||L[0];if(!k)return;at=='drink'?drink(k):cook(k);render()},\n")
r("topos(){D.tab='pos';render()}","topos(){D.tab='pos';render();if(use3&&W3.view)$('#pPos').scrollIntoView({block:'nearest',behavior:'smooth'})}")
r("用 WASD 和方向鍵。拖曳畫面能轉鏡頭。","用 WASD 和方向鍵。拖曳畫面能轉鏡頭，右上角「視角」可以換成跟隨或第一人稱。")
r("右上角可以切換視角","右上角「視角」可以換成第一人稱走進店裡")
r("if(k=='arrowleft'||use3&&k=='a')","if(use3&&W3.view){if(k=='e'&&W3.near()&&!e.repeat)visit(W3.near());return}if(k=='arrowleft'||use3&&k=='a')")
r("hc:pick(HC)","hc:pick(HC.slice(0,4))")

r("/* 主迴圈 */","""/* 丟餐點 */
const SPL={burger:'#f0922b',fries:'#ffc42b',nugget:'#d99531',cola:'#5a1f16',tea:'#c46a1c',shake:'#fff1cf'};
function getAmmo(){if(D.pause||D.cdn>D.t)return;let a;if(D.bld.length){a={k:'burger',n:'漢堡',L:D.bld.map(b=>b.k)};D.bld=[]}else{const k=Object.keys(D.hold).filter(k=>D.hold[k].length).sort((x,y)=>D.hold[y].length-D.hold[x].length)[0];if(k){D.hold[k].pop();a=MENU[k]?{k,n:MENU[k].n}:{k:'burger',n:cn(k),L:[k]}}else if(S.rdy.bun>0){S.rdy.bun--;a={k:'bun',n:'麵包'}}}if(!a){toast('手邊沒有東西可以丟，連麵包都沒了。','bad');return}a.c=SPL[a.k]||'#e39a3f';D.cdn=D.t+.4;D.waste++;snd([300,620],.06,'sine',.06);return a}
function landed(key,a,p){const sp=()=>D.spill.length<9&&D.spill.push({id:D.id++,x:cl(p[0]+ri(-25,25),130,1150),y:cl(p[1]+ri(4,18),335,404),c:a.c=='#fff1cf'?'#f3dfae':a.c});snd([180,90],.07,'sawtooth',.05);
 if(!key){sp();toast(a.n+'掉在地上，等一下要拖。');return}const id=+key.slice(1);
 if(key[0]=='r'){D.roach=D.roach.filter(r=>r.id!=id);sp();toast('用'+a.n+'砸中蟑螂，漂亮！','good');sf.ok();return}
 if(key[0]=='w'){const w=D.wk[id];if(!w?.e)return;w.splat=a.c;w.hurt=1.8;w.ouch='老闆！';w.e.mo=cl(w.e.mo-8,0,100);if(R()<.5)sp();toast(w.e.n+'：「老闆，你幹嘛啦！」心情變差了。','bad');return}
 const c=D.cust.find(c=>c.id==id);if(!c)return;c.hurt=1.8;c.yum=0;if(c.st!='out'&&c.T.k!='karen'&&!c.hit&&R()<.18){c.yum=1;c.ouch='好吃';c.pt=Math.min(c.mx,c.pt+c.mx*.25);toast(c.T.n+'用嘴接住了'+a.n+'，還說好吃！','good');sf.ok();return}
 c.splat=a.c;c.ouch=pick(['哇！','喂！','搞什麼','我的臉']);if(R()<.7)sp();if(c.st=='out'){toast('對離開的客人補了一發'+a.n+'。');return}
 c.hit=(c.hit||0)+1;D.hits=(D.hits||0)+1;if(D.hits>=5)ach('food');
 if(c.T.k=='karen'){S.buzz+=3;for(const o of D.cust)if(o!=c&&o.st!='out')o.pt=Math.min(o.mx,o.pt+o.mx*.12);storm(c);toast('奧客被'+a.n+'砸走了，全店鼓掌！人氣上升。','good');return}
 c.pt-=c.mx*.3;if(c.hit>=2||c.pt<=0)storm(c);else toast(a.n+'正中'+c.T.n+'的臉，他很不爽。','bad')}
/* 主迴圈 */""")
r(" fake:['超難吃！"," hit:['店員拿食物丟我，認真的嗎？','我是來吃飯的，不是來當靶子的。','臉上到現在還有醬。','餐點直接送到臉上，速度倒是很快。'],\n fake:['超難吃！")
r("king:['街區霸主'","food:['食物大戰','一天內砸中客人 5 次'],king:['街區霸主'")
r("busy:{},ins:","busy:{},fly:[],cdn:0,ins:")
r("f('sold',c.sold?.6:0);","f('sold',c.sold?.6:0);f('hit',c.hit?2.2:0);")
r("pick(TXT.left)","pick(c.hit?TXT.hit:TXT.left)")
r("toast('有客人等不下去，走了。','bad')","toast(c.hit?'客人被砸到生氣走了，還留了一星。':'有客人等不下去，走了。','bad')")
r("let qi=0,wi=0;for(const c of D.cust){","let qi=0,wi=0;for(const w of D.wk)if(w.hurt>0)w.hurt-=dt;for(const c of D.cust){if(c.hurt>0)c.hurt-=dt;")
r("if(fr)b=bub(bt('點餐'),'#ffc42b');","if(c.hurt>0)b=bub(bt(c.ouch,'#c8281f',c.ouch.length>2?15:20));else if(fr)b=bub(bt('點餐'),'#ffc42b');")
r("+btn('speed','',D.spd+' 倍速'):''","+btn('speed','',D.spd+' 倍速')+btn('toss','',D.thr?'停止丟':'丟餐點',D.thr?'on':''):''")
r(" vw(){W3.setView("," toss(){if(mode!='open'||dlg.open)return;if(use3&&W3.view){D.thr=0;W3.toss();render();return}D.thr=D.thr?0:1;if(D.thr)toast('點一下客人就丟。會先丟組裝台上的漢堡，再丟保溫中的餐點。');render()},\n vw(){D&&(D.thr=0);W3.setView(")
r("document.addEventListener('click',e=>{","document.addEventListener('click',e=>{if(!use3&&mode=='open'&&D.thr){const h=[...SCN.els].find(([k,x])=>/^(c|r|w[1-9])\\d*$/.test(k)&&x.g.contains(e.target));if(h){const a=getAmmo();if(a)landed(h[0],a,[h[1].g.transform.baseVal[0].matrix.e,h[1].y]);render();return}}")
r("E 互動，V 換視角。","E 互動，F 丟餐點，V 換視角。")
r('<b id="hc">${o?hm(D.clk):','<b id="hc">${mode=="open"?"":o?hm(D.clk):')

r("function hud(){","const MQ=matchMedia('(max-width:900px),(max-height:520px)'),mob=()=>MQ.matches;let fold=false;const foldB=()=>mob()?btn('fold','',fold?'顯示選項':'放大場景'):'';\nfunction hud(){document.body.className='m-'+mode+(fold?' fold':'');")
r('<div class="st"><b>${esc(S.name)}</b><span>第 ${S.day} 天</span></div>','<div class="st nm"><b>${esc(S.name)}</b><span>第 ${S.day} 天</span></div>')
r('<span>${WTH[S.wx][0]}</span></div>','<span class="wx">${WTH[S.wx][0]}</span></div>')
r('<div class="st num"><span>現金</span>','<div class="st num"><span class="lb">現金</span>')
r('<div class="st num"><span>評價</span>','<div class="st num"><span class="lb">評價</span>')
r('<div class="st num"><span>等級</span>','<div class="st num lv"><span>等級</span>')
r("btn('speed','',D.spd+' 倍速')","btn('speed','',mob()?'×'+D.spd:D.spd+' 倍速')")
r("D.thr?'停止丟':'丟餐點'","mob()?(D.thr?'停':'丟'):D.thr?'停止丟':'丟餐點'")
r("${btn('mute','',S.mute?'開聲音':'靜音')}${o?'':btn('sys','','選單')}","${mob()?'':btn('mute','',S.mute?'開聲音':'靜音')}${o?'':btn('sys','','選單')}")
r("${btn('home','','回標題畫面')}","${mob()?btn('mute','',S.mute?'開聲音':'靜音'):''}${document.fullscreenEnabled?btn('full','','全螢幕'):''}${btn('home','','回標題畫面')}")
r("const A={\n","const A={\n fold(){fold=!fold;hud();const b=$('[data-a=fold]');if(b)b.textContent=fold?'顯示選項':'放大場景';if(use3&&mode=='open')W3.fit()},full(){close();(document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()).catch(()=>toast('這個瀏覽器不支援全螢幕。'))},hint(v){fold=false;D.tab=v;render()},\n")
r("wtab(v){D.tab=v;render()}","wtab(v){if(mob()&&fold)A.fold();D.tab=v;render()}")
r("topos(){D.tab='pos';render();if(use3&&W3.view)","topos(){if(fold)A.fold();D.tab='pos';render();if(use3&&W3.view&&!mob())")
r("if(!a.length)a.push(`<p>${hint()}</p>`);","{const h=hint(),t=/櫃台/.test(h)?'pos':/組裝/.test(h)?'bld':/廚房/.test(h)?'kit':'';if(mob()&&t&&(t!=D.tab||fold))a.push(btn('hint',t,h.replace('。',''),'glow'));else if(!a.length&&!(mob()&&later.length))a.push(`<p>${h}</p>`)}")
r("put('#rail',D.tk.length?","put('#rail',mob()?(D.tk.length?D.tk.map(t=>`<button class=\"mt ${t.id==D.sel?'sel':''} ${ready(t)?'rdy':''}\" data-a=\"sel\" data-v=\"${t.id}\" aria-label=\"訂單 ${t.id}，${t.it.map(i=>MENU[i.k].n+(i.d?'完成':'')).join('、')}\"><b>${tn(t).replace(' 號桌','桌')}</b><span>${t.it.map(i=>`<i class=\"${i.d?'d':''}\">${ICO[i.k]}</i>`).join('')}</span><span class=\"bar\"><i id=\"tb${t.id}\"></i></span></button>`).join(''):'<p class=\"em\">還沒有訂單</p>'):D.tk.length?")
r("`<h2>廚房</h2><h3>煎台</h3>","`<h2>廚房</h2><div class=\"kgs\"><div class=\"kg\"><h3>煎台</h3>")
r("map(cb).join('')}</div><h3 style=\"margin-top:10px\">炸鍋","map(cb).join('')}</div></div><div class=\"kg\"><h3>炸鍋")
r("map(cb).join('')}</div><h3 style=\"margin-top:10px\">飲料機","map(cb).join('')}</div></div><div class=\"kg dk\"><h3>飲料機")
r("!!D.drk)).join('')}</div>`);","!!D.drk)).join('')}</div></div></div>`);")
r("<style>\nmain{max-width","""<style>
.kg+.kg{margin-top:10px}
/* 手機與窄視窗：整個遊戲固定在一個畫面裡，場景在上、選項在下 */
@media (max-width:900px),(max-height:520px){
body.m-open,body.m-hub,body.m-closing{height:100vh;height:100dvh;overflow:hidden;display:flex;flex-direction:column;overscroll-behavior:none}
body:not(.m-title) button{-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}
.m-open #hud,.m-hub #hud,.m-closing #hud{flex:none;gap:2px 10px;padding:5px 8px}#hud b{font-size:16px!important}#hud .st{gap:4px}#hud .st span{font-size:13px}#hud .lb,.m-open #hud .nm,.m-open #hud .wx,.m-open #hud .lv,.m-closing #hud .nm b,.m-hub #hud .nm b{display:none}#hud .bar{min-width:34px;width:34px}#hud button{min-height:38px;padding:2px 9px;min-width:42px}#hud .sp{gap:5px}
.m-open #stage#stage,.m-hub #stage#stage,.m-closing #stage#stage{flex:0 0 37%;height:auto;min-height:0}.m-closing #stage#stage{flex-basis:48%}.m-hub #stage#stage{flex-basis:36%}
.fold #stage#stage{flex:1 1 0}.m-hub.fold main,.m-closing.fold main,.m-open.fold #wk{display:none}.m-open.fold main{flex:none}
.cam{top:6px;right:6px;left:6px;gap:5px}.cam button{min-height:36px;font-size:14px;padding:2px 9px;min-width:38px}.cam [data-a=zin],.cam [data-a=zout]{display:none}
.arrows{inset:auto 6px 6px}.arrows button{min-height:44px;min-width:48px}.joy{width:96px;height:96px;left:8px;bottom:8px}.joy i{inset:28px}
.m-open #tasks,.m-closing #tasks{flex:none;min-height:0;padding:5px 8px;gap:6px}#tasks button{min-height:40px;padding:2px 11px}#tasks p{font-size:15px;line-height:40px;white-space:nowrap}
.m-open main{flex:1 1 0;min-height:0;display:flex;flex-direction:column;padding:0;width:100%}.m-hub main,.m-closing main{flex:1 1 0;min-height:0;overflow-y:auto;padding:8px 8px 16px;width:100%;overscroll-behavior:contain}
.m-open #rail{flex:none;min-height:0;margin:0;border-width:0 0 2px;border-radius:0;padding:4px 8px;gap:6px}.m-open #rail .em{padding:0;line-height:50px;font-size:14px}
.mt{flex:none;min-height:50px;padding:2px 7px;display:grid;grid-template-columns:auto auto;gap:0 6px;align-items:center;font-size:14px;border-bottom-width:2px}.mt.sel{background:#ffe08a;border-color:var(--red)}.mt.rdy{background:#cfe8c4;border-color:var(--ok)}.mt span{display:flex;gap:2px}.mt span>i{display:block}.mt svg{width:26px;height:24px}.mt .d{opacity:.25}.mt .bar{grid-column:1/-1;height:6px;width:100%}.mt .bar i{background:var(--ok)}
.m-open #wk{flex:1 1 0;min-height:0;overflow-y:auto;overscroll-behavior:contain;background:var(--pap)}.m-open #wk .pn{border:0;border-radius:0;padding:7px 8px}.m-open #wk .pn>h2{display:none}
.m-open #wt{order:9;flex:none;display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:0;padding:0;border-top:2px solid var(--ink)}.m-open #wt button{border:0;border-radius:0;min-height:50px;font-size:17px;border-right:1px solid #2c161333}
.m-open .kp{gap:5px;grid-template-columns:repeat(auto-fill,minmax(78px,1fr))}.m-open .kp button{min-height:50px;padding:2px;font-size:13px;gap:0;border-bottom-width:3px}.m-open .kp svg{height:21px;width:36px}.m-open .kp svg.ly{width:52px;height:13px}
.m-open .say{margin-bottom:6px;gap:7px}.m-open .say>svg,.m-open .say>img{width:46px;height:46px;border-radius:7px;background:var(--mus)}.m-open .say>p{padding:3px 9px;font-size:15px;line-height:1.35}
.m-open .ent{margin:6px 0;min-height:44px;padding-bottom:5px;flex-wrap:nowrap;overflow-x:auto;font-size:14px}.m-open .ent button{flex:none;min-height:38px;padding:2px 8px;font-size:14px}
.kgs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.kg+.kg{margin:0}.kg.dk{grid-column:1/-1}.kg h3{font-size:14px;margin-bottom:2px}.m-open .sls{grid-template-columns:repeat(auto-fit,minmax(50px,1fr));gap:4px;padding:4px;margin-bottom:5px}.m-open .sl{min-height:54px;padding:1px;font-size:13px}.m-open .sl svg{height:17px;width:34px}.m-open .kg .kp{grid-template-columns:repeat(auto-fill,minmax(74px,1fr))}
.m-open #pBld.show{display:grid!important;grid-template-columns:112px 1fr;gap:5px 8px;align-content:start}#pBld>*{grid-column:1/-1}.m-open #pBld>.brd{grid-column:1;grid-row:1/3;height:92px;margin:0}.m-open #pBld>.brd svg{height:84px}.m-open #pBld>h3:first-of-type,.m-open #pBld>p{grid-column:2;grid-row:1}.m-open #pBld>.rc{grid-column:2;grid-row:2;margin:0;gap:3px}.m-open .rc span{padding:0 6px;font-size:13px}.m-open #pBld>.row{margin:0!important}
#toast#toast{top:52px;bottom:auto;width:min(420px,calc(100vw - 20px))}#toast div{padding:6px 12px;font-size:14px;opacity:.95}#toast div:not(:last-child){display:none}
.go{gap:6px 10px;margin-bottom:8px}.go .big{min-height:48px;font-size:18px;padding:4px 16px}.go p{font-size:14px;line-height:1.4;flex-basis:200px}.m-hub .tabs{position:sticky;top:-8px;z-index:2;background:var(--mus);margin:0 -8px 8px;padding:6px 8px}.pn{padding:10px}
}
@media (max-height:520px) and (orientation:landscape){
body.m-open,body.m-hub,body.m-closing{display:grid;grid-template-columns:1.1fr 1fr;grid-template-rows:auto 1fr auto}#hud{grid-column:1/-1}.m-open #stage#stage,.m-hub #stage#stage,.m-closing #stage#stage{grid-column:1;grid-row:2;height:100%}.m-hub #stage#stage{grid-row:2/4}#tasks{grid-column:1;grid-row:3}.m-open main,.m-hub main,.m-closing main{grid-column:2;grid-row:2/4;height:100%}
body.fold{grid-template-columns:1fr auto}.m-open.fold main{height:auto;align-self:end}.m-open.fold #rail{display:none}.m-open.fold #wt{grid-template-columns:1fr}.m-hub.fold #stage#stage{grid-column:1/-1}
}
main{max-width""")
r("function hub(){mode='hub';","function hub(){mode='hub';fold=false;scrollTo(0,0);")
r("function openShop(){save();","function openShop(){save();fold=false;scrollTo(0,0);")
r("mode='closing';$('#act')","mode='closing';fold=false;$('#act')")
r('<span>整潔</span>','<span class="cln">整潔</span>')
r("${cn(s.k)}${s.n>1?' ×'+s.n:''}<br>${{cook:'',done:'起鍋！',burn:'焦了，丟掉'}[st]}","<em>${cn(s.k)}</em>${s.n>1?' ×'+s.n:''}<br>${{cook:'',done:'起鍋！',burn:mob()?'焦了':'焦了，丟掉'}[st]}")
r("""${active().map(k=>btn('key',k,ICO[k]+MENU[k].n)).join('')}</div><div class="ent">""","""${active().map(k=>btn('key',k,ICO[k]+MENU[k].n)).join('')}</div><div class="pb"><div class="ent">""")
r("""${btn('ups','','推薦加點','',P.up)}</div>`}""","""${btn('ups','',mob()?'加點':'推薦加點','',P.up)}</div></div>`}""")
r("""'<span class="dim">按上面的餐點輸入訂單</span>'""","""`<span class="dim">${mob()?'照客人說的按':'按上面的餐點輸入訂單'}</span>`""")
r("""<div class="row" style="margin-top:10px">${btn('wrap'""","""<div class="row wb" style="margin-top:10px">${btn('wrap'""")
r("$(s).classList.toggle('show',D.tab==k);","$(s).classList.toggle('show',D.tab==k);$('#main').dataset.t=D.tab;")
r("/* 手機與窄視窗","""em{font-style:normal}
/* 手機與窄視窗""")
r("@media (max-height:520px) and (orientation:landscape){","""@media (max-width:900px),(max-height:520px){
.m-open #hud{flex-wrap:nowrap;gap:0 8px}.m-open #hud .cln{font-size:0!important}.m-open #hud .cln::before{content:'淨';font-size:13px}.m-open #hud button{padding:2px 6px;min-width:38px}.m-closing #hud .lv,.m-closing #hud .wx{display:none}
.m-open #stage#stage{flex-basis:34%}.fold #stage#stage{flex:1 1 0}.m-open main[data-t=pos] #rail{display:none}
.m-open .kp{grid-template-columns:repeat(auto-fill,minmax(69px,1fr))}.m-open .kp button{min-height:47px}
.m-open #pPos,.m-open #pBld{padding-bottom:0!important}
.pb,.wb{position:sticky;bottom:0;background:var(--pap);z-index:1;border-top:2px solid #2c161322;margin:6px -8px 0!important;padding:5px 8px}.pb{display:flex;gap:6px;align-items:center}.m-open .pb .ent{flex:1;margin:0;border:0;padding:0}.pb .row{flex:none;flex-wrap:nowrap;gap:5px}.pb button,.wb button{padding:2px 9px}
.m-open .sls{grid-template-columns:repeat(auto-fit,minmax(38px,1fr))}.m-open .sl{min-height:46px;line-height:1.1;font-size:13px}.sl em{display:none}.m-open #tasks p{flex:none}
.m-open .kg .kp{grid-template-columns:repeat(auto-fill,minmax(70px,1fr))}.m-open #pKit .kg.dk .kp{grid-template-columns:repeat(4,1fr)}
.m-open #pBld>.brd{height:78px}.m-open #pBld>.brd svg{height:72px}#pBld>.rc{align-content:flex-start;align-items:flex-start}.m-open #pBld>h3:first-of-type{font-size:15px}
}
@media (max-height:520px) and (orientation:landscape){""")
r("${o?'':btn('sys','','選單')}</div>`)}","${o?'':btn('sys','','選單')}</div>`,mode!='open')}")
r(".m-closing #hud .lv,.m-closing #hud .wx{display:none}",".m-closing #hud .lv,.m-closing #hud .wx{display:none}#hud button{white-space:nowrap}.m-open .sl .bar{min-width:0;width:100%}.m-hub #hud .wx{display:none}@media(max-width:380px){.m-open #hud{gap:0 6px;padding-inline:6px}.m-open #hud b{font-size:14px!important}.m-open #hud button{padding:2px 4px;font-size:14px}}")

r("c.x,fr?'topos|1':tk&&ready(tk)?'job|deliver:'+tk.id:'');e.g.querySelector","c.x,fr?'topos|1':tk&&ready(tk)?'job|deliver:'+tk.id:canAsk(c)&&!w?'ask|'+c.id:'');e.g.querySelector")
r("/* 丟餐點 */\nconst SPL","""/* 送餐點換五星 */
const canAsk=c=>mode=='open'&&['eat','seat','wait'].includes(c.st)&&!c.asked&&c.T.k!='app';
const gifts=()=>active().filter(k=>MENU[k].u&&(D.hold[k].length||S.rdy[MENU[k].u]>0));
function askOdds(c,k){const p=c.pt/c.mx;let o=.13+(k?.18+S.price[k]/260:0)+({stu:.16,fam:.1,tour:.12,office:-.04,old:.02,karen:-.35,inf:-.4}[c.T.k]||0)+(c.st=='eat'?.12:p>.6?0:p>.3?-.15:-.35);if(c.bad)o-=.25;if(c.hit)o-=.45;if(S.clean<50)o-=.12;return cl(o,.03,.92)}
const oddT=o=>o>.62?'很有機會':o>.38?'看運氣':'機會不大';
function askDlg(id){const c=D.cust.find(c=>c.id==id);if(!c||!canAsk(c))return;if(D.ban)return toast('評論平台正在盯著你，今天先別再送了。','bad');const g=gifts();
 open(`<div class="say">${head(c.look,c.pt/c.mx>.6?2:c.pt/c.mx>.3?1:0)}<div style="flex:1"><h2 style="margin:0">請客人給五星</h2><p class="sm">${c.T.n}${c.tb?'，'+c.tb.no+' 號桌':'，等外帶'}。送點東西，他比較可能答應。</p></div></div><div class="hg" style="grid-template-columns:repeat(auto-fill,minmax(150px,1fr))">${g.map(k=>`<button data-a="gift" data-v="${c.id}:${k}" style="display:flex;align-items:center;gap:8px;text-align:start"><span style="width:38px;flex:none">${ICO[k]}</span><span>送${MENU[k].n}<br><span class="sm">${oddT(askOdds(c,k))}</span></span></button>`).join('')}<button data-a="gift" data-v="${c.id}:" style="text-align:start">什麼都不送，直接拜託<br><span class="sm">${oddT(askOdds(c))}</span></button></div>${D.gf>=3?'<p class="sm" style="margin-top:10px">今天已經換了 '+D.gf+' 則五星，再多可能會被平台發現。</p>':''}${endRow(btn('x','','算了'))}`)}
function gift(c,k){const o=askOdds(c,k);c.asked=1;c.hurt=2.2;if(R()<o){if(k){const u=MENU[k].u;D.hold[k].length?D.hold[k].shift():S.rdy[u]--}c.gf=1;c.yum=1;c.ouch=pick(['好啊！','沒問題','五星！']);c.pt=Math.min(c.mx,c.pt+c.mx*.2);sf.ok();toast(c.T.n+(k?'收下'+MENU[k].n+'，':'')+'答應給五星。','good');return}
 const mad=c.T.k=='karen'||c.T.k=='inf'||c.hit||c.bad;if(mad&&R()<.6){c.yum=0;c.ouch='什麼意思';c.pt-=c.mx*.1;c.tell=1;sf.bad();toast(c.T.n+'覺得被收買，很不高興，可能會寫進評論。','bad')}else{c.yum=2;c.ouch=pick(['不用了','我自己寫','再看看','不方便']);toast(c.T.n+pick(['婉拒了：「評論我想照實寫。」','搖搖頭：「我吃完再決定。」','笑笑說不用，餐點你留著。']))}}
function giftDone(c){D.gf=(D.gf||0)+1;S.gf=(S.gf||0)+1;if(S.gf>=10)ach('sales');if(D.gf>3&&R()<.3){D.ban=1;const n=S.rvw.filter(r=>r.gf&&r.d==S.day).length;S.rvw=S.rvw.filter(r=>!(r.gf&&r.d==S.day));D.rv=D.rv.filter(r=>!r.gf);for(let i=0;i<n;i++){const j=S.rate.map(a=>a[0]).lastIndexOf(5);if(j>=0)S.rate.splice(j,1)}S.buzz-=6;sf.bad();toast('評論平台發現你送餐換五星，刪掉今天 '+n+' 則評論，人氣下降。','bad')}}
/* 丟餐點 */
const SPL""")
r("s-=R()*.35;s=cl(Math.round(s),1,5);","s-=R()*.35;f('tell',c.tell?1.6:0);s=cl(Math.round(s),1,5);if(c.gf){if(R()<.14){c.gf=0;toast(c.T.n+'東西吃了，評論還是照實寫。','bad')}else s=5}")
r("key=s>=5?'good'","key=c.gf?'gift':s>=5?'good'")
r("if(R()<.6||s<3||c.w>1)D.rv.push(review(s,pick(TXT[key]),c.w,0,c.w>1?'美食網紅小霓':''));","if(R()<.6||s<3||c.w>1||c.gf||c.tell){const v=review(s,pick(TXT[key]),c.w,0,c.w>1?'美食網紅小霓':'');if(c.gf)v.gf=1;D.rv.push(v);if(c.gf)giftDone(c)}")
r(" fake:['超難吃！"," gift:['老闆請我吃點心，人超好，五星！','送了我一份小東西，沒有不給五星的道理。','服務熱情，還有招待，推推。','老闆好客氣，五星奉上。'],\n tell:['老闆拿點心跟我換五星，這樣對嗎？','餐點還行，但一直拜託我給五星，很尬。','評論不是用薯條買的，扣分。'],\n fake:['超難吃！")
r("food:['食物大戰'","sales:['五星推銷員','用招待換到 10 則五星'],food:['食物大戰'")
r("for(const r of D.roach)j('roach'","{const e=D.cust.filter(c=>c.st=='eat'&&canAsk(c));if(!D.ban)for(const c of e.slice(0,2))later.push(btn('ask',c.id,'請 '+c.tb.no+' 號桌給五星'))}for(const r of D.roach)j('roach'")
r("return a.join('')}\nfunction hint","return a.concat(later).join('')}\nfunction hint")
r("const A={\n","const A={\n ask(id){askDlg(+id)},gift(v){const[i,k]=v.split(':'),c=D.cust.find(c=>c.id==i);close();if(c&&canAsk(c)&&(!k||gifts().includes(k)))gift(c,k);render()},\n")
r("bt(c.ouch,'#c8281f',c.ouch.length>2?15:20)","bt(c.ouch,c.yum?'#1d5e22':'#c8281f',c.ouch.length>3?13:c.ouch.length>2?15:20)")
r("function tasks(){const a=[];","function tasks(){const a=[],later=[];")

r("const slSt=s=>!s?'':","const slotHeat=i=>[.88,1.15,.96][i%3]*(i>2?.93:1),SIDE={beef:3.4,bacon:2.2};\nconst slSt=s=>!s?'':s.d?(Math.max(...s.d)>=3.2?'burn':Math.min(...s.d)>=.9?'done':s.d[s.f]>=1?'flip':'cook'):")
r("function takeSlot(at,i,quiet){","""function heat(s,i,dt){if(s.fa>0){s.fa-=dt;return}const v=dt*slotHeat(i)/(SIDE[s.k]*s.th)*(s.pr?1.9:1);s.d[s.f]+=v;s.d[1-s.f]+=v*.07;if(s.pr)s.j=Math.min(.45,(s.j||0)+dt*.12)}
function flipSlot(i,quiet){const s=D.grill[i];if(!s||s.fa>0)return;if(s.d[s.f]<.55){if(!quiet)toast('還黏在煎台上，再煎一下才翻得起來。');return}s.f=1-s.f;s.fp++;s.fa=.42;if(!quiet)snd([260,420],.06,'sine',.05)}
const sideQ=d=>d<1.55?1:Math.max(.35,1-(d-1.55)*.55);
function takeSlot(at,i,quiet){if(at=='grill'&&slSt(D.grill[i])=='flip')return flipSlot(i,quiet);""")
r("const q=at=='fry'?cl(.45+S.oil/110,.4,1):1;","let q=at=='fry'?cl(.45+S.oil/110,.4,1)*(s.k=='fries'?.35+.65*cq('potato'):s.k=='chicken'?Math.min(1,.42+.68*cq('chicken')):1):1;if(s.d){q=(sideQ(s.d[0])+sideQ(s.d[1]))/2*(1-(s.j||0));if(!quiet)toast(q>.93?cn(s.k)+'兩面剛好，汁都還在！':s.j>.15?'壓太久，肉汁都流掉了。':q>.7?cn(s.k)+'有一面稍微老了。':cn(s.k)+'煎太老了。',q>.93?'good':q>.7?'':'bad')}else if(!quiet&&s.k=='fries'&&cq('potato')<.6)toast('薯條切得粗細不一，有的焦、有的還生。','bad');")
r("a[i]={k,n,t:0};","a[i]={k,n,t:0};if(c.at=='grill')Object.assign(a[i],{d:[0,0],f:0,fp:0,th:k=='beef'?cl(1+(R()*2-1)*(1-cq('beef'))*1.1,.6,1.55):1});")
r("for(const a of[D.grill,D.fry])for(const s of a)if(s){const b=slSt(s);s.t+=dt;if(b=='cook'&&slSt(s)=='done')snd(990,.08,'sine',.05)}","for(const a of[D.grill,D.fry])a.forEach((s,i)=>{if(!s)return;const b=slSt(s);s.t+=dt;if(s.d)heat(s,i,dt);const n=slSt(s);if(b=='cook'&&(n=='done'||n=='flip'))snd(n=='flip'?760:990,.08,'sine',.05)})")
r("['done','burn'].includes(slSt(D[at][i]))","['done','burn','flip'].includes(slSt(D[at][i]))")
r("{cook:'',done:'起鍋！',","{cook:s.fp?'第二面':'',flip:'翻面！',done:'起鍋！',")
r("b.style.width=(s.t<c.t?s.t/c.t:1-(s.t-c.t)/c.b)*100+'%'","const d=s.d&&s.d[s.f];b.style.width=cl(s.d?(d<1?d:1-(d-1)/2.2):s.t<c.t?s.t/c.t:1-(s.t-c.t)/c.b,0,1)*100+'%'")
r("nd=[...D.grill,...D.fry].filter(s=>slSt(s)=='done').length","nd=[...D.grill,...D.fry].filter(s=>/done|flip/.test(slSt(s))).length")
r("return'廚房有東西熟了，快起鍋。';","return'廚房有東西熟了，快起鍋。';if(D.grill.some(s=>slSt(s)=='flip'))return'廚房煎台的肉該翻面了。';")
r("S.rdy[k]--;D.bld.push({k})}","S.rdy[k]--;D.bld.push({k,q:CUTK[k]?cq(k):undefined})}")
r("else if(!SAUCE[k])S.rdy[k]--});","else if(!SAUCE[k]){S.rdy[k]--;if(CUTK[k])q.push(cq(k))}});")
r("S.rdy[d.k]+=d.n;toast(","addQ(d.k,d.n,.85);toast(")
r("function doPrep(k,g){","""const CUTK={beef:1,lettuce:1,potato:1,onion:1,chicken:1,leaf:1},cq=k=>S.cq?.[k]??.85;
function addQ(k,n,q){S.cq??={};const r=S.rdy[k];S.cq[k]=r>0?(cq(k)*r+q*n)/(r+n):q;S.rdy[k]+=n}
/* 切菜介面 */
const PT_={beef:['分肉、壓肉餅','秤成一樣重、壓成一樣厚，煎的時候才會一起熟。'],lettuce:['剝生菜、洗生菜','一片片完整剝下來，丟掉爛葉，再用冷水把泥沙洗掉。漢堡裡會夾一整片。'],potato:['削皮、切薯條','削皮後直放，先切厚片，再疊起來轉方向切成條。粗細一樣才會炸得均勻。'],onion:['剝皮、切洋蔥圈','先剝掉乾外皮，再橫著切成圈。砧板前緣一格就是理想厚度，頭尾會丟掉。'],chicken:['雞腿排裹粉','先沾麵粉，再沾蛋液，最後裹麵包粉。每一層都要沾勻，炸起來才酥。'],leaf:['泡紅茶','用滾水泡，時間不夠會太淡，泡太久會苦澀。']};
function cutDlg(k){pr=null;W3.cutOpen(k,(t,c,n)=>{const e=$('#cutm');if(e){e.textContent=(n?n+' 刀　':'')+t;e.style.color=c==null?'':['#8a5b00','#1d5e22','#a01a12'][c]}});open(`<h2>${PT_[k][0]}</h2><p class="sm">${PT_[k][1]}</p><div id="cut" tabindex="0" role="application" aria-label="備料檯，用滑鼠或手指操作"></div><p id="cutm" aria-live="polite">${k=='potato'?'先削皮：按住削皮刀，沿著馬鈴薯左右削。':k=='onion'?'先剝皮：按住洋蔥左右搓，把乾外皮剝掉。':''}</p>${endRow(btn('cutquit','','先不做'),k=='potato'||k=='onion'?btn('peeldone','',k=='onion'?'剝好了，拿刀切':'削好了，換刀子切','',1):btn('cutdone','','做好了','pri',1))}`)}
function prepResult(k,r,sec){const n=Math.min(12,S.raw[k]),y=Math.max(1,Math.round(n*r.yf)),mi=Math.round(cl(6+sec*.45,8,30));S.raw[k]-=n;addQ(k,y,r.q);S.clk+=mi;r.q>.8?sf.ok():sf.bad();resultUI(k,`<h3>${r.h}　品質 ${Math.round(r.q*100)}</h3>${r.bars?`<div class="cb" aria-hidden="true">${r.bars.map(b=>`<i style="flex:1;height:${Math.round(12+b.v*38)}px;background:${b.c}"></i>`).join('')}</div>`:''}<p>${r.l}</p><p class="sm">${ING[k].n}得到 <b>${y}</b> 份（用掉 ${n} 份材料），花了 ${mi} 分鐘。</p>`)}
function resultUI(k,h){dlgLock=false;$('#dlg').querySelectorAll('p,.end').forEach(e=>e.remove());$('#cut').insertAdjacentHTML('afterend',h+endRow(S.raw[k]?btn('prep',k,'再做一批'):'',btn('x','','完成','pri')));hub2();save()}
function cutResult(k,w,sec,t,ct){const n=Math.min(12,S.raw[k]);let e=0,W=0;if(k=='onion'&&w.length>4)w=w.slice(1,-1);const c=[0,0,0];for(const x of w){const r=x/t,g=cl(1.16-Math.abs(Math.log2(r))*1.1,0,1);e+=g*x;W+=x;c[r<.7?0:r>1.42?2:1]++}e/=W;const pv=W3.cg?.cov,wa=W3.cg?.waste||0,y=Math.max(1,Math.round(n*(.6+.57*e)*(1-wa*.25))),q=cl((.35+.68*e)*(pv==null?1:cl(.55+.48*pv,.5,1)),.3,1),mi=Math.round(cl(6+sec*.55,8,30)),mx=Math.max(...w);S.raw[k]-=n;addQ(k,y,q);S.clk+=mi;q>.8?sf.ok():sf.bad();
 resultUI(k,`<h3>${q>.93?'刀工一流':q>.78?'切得不錯':q>.6?'大小有點不一':'大小差很多'}　切工 ${Math.round(q*100)}</h3><div class="cb" aria-hidden="true">${w.map(x=>`<i style="flex:${x};height:${Math.round(18+x/mx*30)}px;background:${x/t<.7?'#e0a800':x/t>1.42?'#c8281f':'#2f7d32'}"></i>`).join('')}</div><p>${ct?`切出 ${ct} 根薯條。`:`切出 ${w.length} 圈（頭尾丟掉）。`}寬度剛好 ${c[1]}、太細 ${c[0]}、太粗 ${c[2]}。${pv==null?'':`${k=='onion'?'外皮剝掉':'皮削掉'} ${Math.round(pv*100)}%${pv<.85?'，還看得到皮':''}${wa>.15?'，不過重複削太多次，肉也削掉了一些':''}。`}</p><p class="sm">${ING[k].n}得到 <b>${y}</b> 份（用掉 ${n} 份材料），花了 ${mi} 分鐘。${q<.7?(k=='potato'?'粗細不一，炸出來品質會打折。':'大小不一，漢堡分數會低一點。'):''}</p>`)}
function doPrep(k,g){""")
r("S.rdy[k]+=Math.max(1,Math.round(n*(g==2?1.17:g==1?1:.75)));return n}","addQ(k,Math.max(1,Math.round(n*(g==2?1.17:g==1?1:.75))),[.6,.85,1][g]);return n}")
r(" prep(k){pr="," cutdone(){const c=W3.cg;if(c.g){if(c.fin)return;c.fin=1;return prepResult(c.k,W3.done,c.sec)}if(c.grid&&W3.gridTurn())return;W3.cutFinish((w,s,t,n)=>cutResult(c.k,w,s,t,n));const b=$('[data-a=cutdone]');if(b)b.disabled=true},peeldone(){W3.peelDone();const b=$('[data-a=peeldone]');if(b)b.outerHTML=btn('cutdone','','切好了','pri',1)},cutquit(){close()},gzoom(){const on=!W3.gz();if(on&&W3.view)W3.setView(0);W3.zoomGrill(on);D.thr=0;if(on&&!S.gt){S.gt=1;toast('點肉翻面、熟了再點就起鍋。按住是壓肉，拖曳可以換位置，中間火最大。')}delete shown['#pKit'];render()},\n prep(k){if(use3&&CUTK[k])return cutDlg(k);pr=")
r("stealth=null;nextQ()","stealth=null;W3?.cutEnd();nextQ()")
r("if(use3&&stealth)W3.sneak(dt);","if(use3&&stealth)W3.sneak(dt);if(use3)W3.cutTick(dt);")
r("<h3>煎台</h3>","<h3 class=\"gh\">煎台${use3?btn('gzoom','',W3.gz()?'回店內':'特寫',W3.gz()?'on':''):''}</h3>")
r("beef:{n:'牛肉餅',c:13,prep:'解凍'}","beef:{n:'牛肉餅',c:13,prep:'分壓'}");r("prep:'洗切'","prep:'剝洗'");r("prep:'切條'","prep:'削切'");r("prep:'切絲'","prep:'切'")
r("<td><b>${i.n}</b></td>","<td><b>${i.n}</b>${CUTK[k]&&S.rdy[k]?`<br><span class=\"sm dim\">品質 ${Math.round(cq(k)*100)}</span>`:''}</td>")
r("親手備一批要 15 分鐘，手氣好還會多出幾份。","${use3?'每樣食材都要親手處理：分肉壓餅、剝洗生菜、削切薯條、裹粉、泡茶。做得好會多出幾份，餐點也更好吃。':'親手備一批要 15 分鐘，手氣好還會多出幾份。'}")
r("把標綠的食材處理好，指針停在綠區再按。","把需要處理的食材備好：${use3?'照畫面上的提示動手做':'指針停在綠區再按'}。")
r("肉排上煎台、薯條下鍋，變綠色就起鍋，太久會焦。","肉上煎台，一面熟了要翻面，兩面都好再起鍋。薯條變綠色就起鍋，太久會焦。")
r("em{font-style:normal}","""em{font-style:normal}
#cut{height:min(46vh,360px);border-radius:9px;overflow:hidden;margin:8px 0;border:2px solid var(--ink);touch-action:none;cursor:grab}#cutm{min-height:26px;font-weight:900}.cb{display:flex;gap:3px;align-items:flex-end;height:50px;margin:8px 0}.cb i{border-radius:3px;min-width:3px}.gh{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-bottom:4px}.gh button{min-height:36px;padding:0 10px;font-size:14px}.sl.flip{background:var(--mus)!important;color:var(--ink)}""")

r("MQ.matches;let fold=false;","MQ.matches,wb3=()=>use3&&!S?.classic;let fold=false;")
r("document.body.className='m-'+mode+(fold?' fold':'');","document.body.className='m-'+mode+(fold?' fold':'')+(mode=='open'&&wb3()?' wb3'+(W3.bon?' bon':''):'');")
r("function cook(k,quiet){const c=COOK[k],a=c.at=='grill'?D.grill:D.fry,i=a.indexOf(null)","function cook(k,quiet,slot){const c=COOK[k],a=c.at=='grill'?D.grill:D.fry,i=slot!=null&&!a[slot]?slot:a.indexOf(null)")
r("f.q=q.length?q.reduce((t,b)=>t+b.q,0)/q.length:1;","f.q=(q.length?q.reduce((t,b)=>t+b.q,0)/q.length:1)*(1-Math.min(.3,D.slop||0));")
r("L:D.bld.map(b=>b.k)};D.bld=[]}","L:D.bld.map(b=>b.k)};D.bld=[];D.bb=null}")
r("!(D.bld.length&&target()?.i==i)","!((D.bld.length||D.bb)&&target()?.i==i)")
r("D.bld=[];render()},rst","D.bld=[];D.bb=null;render()},rst")
r("{const h=hint(),t=","{let h=hint();const t=")
r("if(mob()&&t&&(t!=D.tab||fold))a.push(btn('hint',t,h.replace('。',''),'glow'))","if(wb3())h=h.replace(/到廚房|到組裝台/,W3.bon?'':'到料理台').replace('廚房有','料理台有').replace('廚房煎台','煎台');if(wb3()?t&&(t=='pos')==W3.bon:mob()&&t&&(t!=D.tab||fold))a.push(btn('hint',t,h.replace('。',''),'glow'))")
r("put('#wt',[['pos','櫃台',nq],","put('#wt',(wb3()?[['pos','店內櫃台',nq],['bench','料理台',nd]]:[['pos','櫃台',nq],")
r("&&MENU[i.k].k=='b').length]].map(","&&MENU[i.k].k=='b').length]]).map(")
r("hint(v){fold=false;D.tab=v;render()}","hint(v){fold=false;if(wb3())return A.bench(v!='pos');D.tab=v;render()},bench(v){const on=typeof v=='boolean'?v:!W3.bon;if(on&&W3.view)W3.setView(0);fold=false;D.thr=0;D.tab=on?'bench':'pos';W3.setBench(on);hud();render();if(on&&!S.bt){S.bt=1;toast('把食材拖到煎台、炸籃或砧板，點一下也行。')}},classic(){S.classic=S.classic?0:1;close();toast(S.classic?'改用按鈕做餐，明天開店生效。':'改用料理台做餐，開店時生效。');save()}")
r("wtab(v){if(mob()&&fold)A.fold();","wtab(v){if(wb3())return A.bench(v=='bench');if(mob()&&fold)A.fold();")
r("topos(){if(fold)A.fold();D.tab='pos';","topos(){if(fold)A.fold();if(use3&&W3.bon)return A.bench(false);D.tab='pos';")
r("${W3?btn('view'","${use3?btn('classic','',S.classic?'用料理台做餐':'用按鈕做餐'):''}${W3?btn('view'")
r("put('#pPos',h);","put('#pPos',h);if(wb3()){const t=target(),L=D.bld.map(b=>b.k);let g='';if(W3.bon){if(t){const l=[...L];g=`<b>#${t.t.id} ${MENU[t.i.k].n}</b><span class=\"${D.bb?'d':''}\">麵包</span>`+MENU[t.i.k].r.map(k=>{const i=l.indexOf(k);if(i>=0)l.splice(i,1);return`<span class=\"${i>=0?'d':''}\">${cn(k)}</span>`}).join('')+'<span>麵包</span>'}else g='<b>目前沒有漢堡要做</b>'}put('#rcp',g)}")
r("low=inUse().filter(k=>S.rdy[k]<4&&(k=='bun'||use.has(k)||active().some(m=>MENU[m].u==k)));","low=inUse().filter(k=>S.rdy[k]<4&&(k=='bun'||use.has(k)||active().some(m=>MENU[m].u==k)));if(wb3()){put('#pLow',low.length?`<h3>快用完的食材</h3><div class=\"row\" style=\"margin-top:6px\">${low.map(k=>{const d=D.dlv.some(d=>d.k==k);return btn('rst',k,d?ING[k].n+'準備中':S.raw[k]?`${ING[k].prep||'補'}${ING[k].n}`:`急叫${ING[k].n} ${$$(Math.ceil(cost(k)*12.8))}`,'',d)}).join('')}</div>`:'');return}")
r("<section class=\"pn\" id=\"pBld\"></section>","<section class=\"pn\" id=\"pBld\"></section><section class=\"pn\" id=\"pLow\"></section>")
r("function startClose(){mode='closing';","function startClose(){if(use3&&W3.bon)W3.setBench(false);mode='closing';")
r("<li><b>廚房：</b>肉上煎台，一面熟了要翻面，兩面都好再起鍋。薯條變綠色就起鍋，太久會焦。炸好的薯條和飲料會自動放進訂單。</li><li><b>組裝：</b>照配方疊漢堡，亮起來的就是下一層。</li>","${wb3()?'<li><b>料理台煎炸：</b>生肉拖到煎台，一面熟了點一下翻面，兩面都好再拿走。薯條拖到炸籃，熟了撈起來，會自動放進出餐盤。</li><li><b>料理台組裝：</b>麵包拖到砧板當底，照左上角的配方一層層放，最後再放一次麵包蓋起來。發亮的盤子就是下一個要拿的。</li>':'<li><b>廚房：</b>肉上煎台，一面熟了要翻面，兩面都好再起鍋。薯條變綠色就起鍋，太久會焦。炸好的薯條和飲料會自動放進訂單。</li><li><b>組裝：</b>照配方疊漢堡，亮起來的就是下一層。</li>'}")
r("if(mode=='open'&&!dlg.open&&e.key.toLowerCase()=='p')A.pause()","if(mode=='open'&&!dlg.open&&e.key.toLowerCase()=='p')A.pause();if(mode=='open'&&!dlg.open&&wb3()&&e.key.toLowerCase()=='c'&&!e.repeat&&!e.ctrlKey&&!e.metaKey)A.bench()")
r("em{font-style:normal}","""em{font-style:normal}
#rcp{position:absolute;left:8px;top:8px;display:flex;flex-wrap:wrap;gap:4px;max-width:min(70%,560px);font-size:15px;pointer-events:none}#rcp:empty,#stage:not(.bench) #rcp{display:none}#rcp b,#rcp span{background:var(--pap);border:2px solid var(--ink);border-radius:7px;padding:1px 8px}#rcp b{background:var(--mus)}#rcp .d{background:var(--ink);color:#fff}
.wb3 #pKit,.wb3 #pBld,#pLow:empty,body:not(.wb3) #pLow{display:none!important}.wb3 #pPos{display:block!important}.bench .cam button:not([data-a=bench]),.bench .joy,.bench .xh,.bench .arrows{display:none!important}#stage.bench{cursor:default}body.bon{background:var(--ink)}
@media (min-width:901px) and (min-height:521px){
body.wb3{height:100vh;height:100dvh;overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr) 350px;grid-template-rows:auto minmax(0,1fr) auto auto}.wb3 #hud{grid-column:1/-1}.wb3 #stage#stage{grid-column:1;grid-row:2;height:100%;min-height:0}.wb3 #tasks{grid-column:1;grid-row:3}.wb3 main{display:contents}.wb3 #rail{grid-column:1;grid-row:4;margin:0;border-radius:0;border-width:2px 0 0}.wb3 #wt{display:none}.wb3 #wk{grid-column:2;grid-row:2/5;display:block;overflow-y:auto;background:var(--pap);border-left:2px solid var(--ink)}.wb3 #wk .pn{border:0;border-radius:0}
}""")
r("body.fold{grid-template-columns:1fr auto}","body.fold,body.bon{grid-template-columns:1fr auto}.bon main{height:auto!important;align-self:stretch;background:var(--pap)}.bon #rail{display:none!important}.m-open.bon #wt{grid-template-columns:1fr}")
r(".m-open main[data-t=pos] #rail{display:none}",".m-open main[data-t=pos] #rail{display:none}.bon #stage#stage{flex:1 1 0}.bon #wk{display:none}.m-open.bon main{flex:none}.m-open.wb3 #wt{grid-template-columns:1fr 1fr}.bon .cam{display:none}#rcp{font-size:13px;left:6px;top:6px;gap:3px;max-width:96%}#rcp b,#rcp span{padding:0 6px}")
r("D.hold[D.drk.k].push({t:D.t,q:1})","D.hold[D.drk.k].push({t:D.t,q:D.drk.k=='tea'?Math.min(1,.3+.8*cq('leaf')):1})")
r("milk:{n:'鮮奶'","milk:{n:'冰淇淋奶'")

i=s.index("/* 音效 */");j=s.index("const toast=(t,c='')",i);s=s[:i]+open('sound.js').read()+s[j:]
import re
def z(a,k,n=1):
    global s
    c=s.count(a);assert c==n,(a,c);s=s.replace(a,k)
z("snd([170,95],.035,'square',.05)","sfx('chop')",2)
z("snd(n=='flip'?760:990,.08,'sine',.05)","sfx(n=='flip'?'turn':'ready')")
z("snd(i==1?[260,200]:[900+R()*300,700],.03,i==1?'sine':'sawtooth',.012)","sfx(i==1?'egg':'rub')")
z("snd(d<=8?[520,780]:300,.06,'sine',.05)","sfx(d<=8?'ok':'put')")
z("snd([900+R()*300,500],.03,'sawtooth',.012)","sfx('peel')")
z("snd([700,300],.06,'sawtooth',.03)","sfx('tear')")
z("snd([500+R()*300,260],.05,'sine',.02)","sfx('slosh')")
z("snd([320,180],.08,'sine',.05)","sfx('splash')")
z("snd([300,620],.06,'sine',.06)","sfx('throw')")
z("snd([300,200],.08,'sine',.05)","sfx('put')")
z("snd([300,160],.1,'sine',.05)","sfx('splash')")
z("snd([260,420],.06,'sine',.05)","sfx('flip')")
z("snd([180,90],.07,'sawtooth',.05)","sfx('splat')")
z("snd(380,.04)","sfx('pick')");z("snd(360,.04)","sfx('pick')");z("snd(300,.05)","sfx('put')",2);z("snd(200,.06)","sfx('put')");z("snd(140,.12,'sawtooth',.03)","sfx('press')",2)
# 食材下鍋、起鍋、醬料、說話
z("if(c.at=='fry')S.oil=Math.max(0,S.oil-2.2);if(!quiet)sf.tap();","if(c.at=='fry')S.oil=Math.max(0,S.oil-2.2);if(!quiet)sfx(c.at=='fry'?'dunk':'drop');")
z("if(SAUCE[k])return D.bld.push({k}),sf.tap();","if(SAUCE[k])return D.bld.push({k}),sfx('squirt');")
z("D.bld=[];sf.ok()}","D.bld=[];sfx('wrap')}")
z("assign();if(!quiet)sf.ok()}","assign();if(!quiet)sfx(at=='fry'?'lift':'put')}")
z("c.rung=1;sf.bell()}","c.rung=1;sf.bell();setTimeout(()=>sfx('talk',c.look),420)}")
z("toast(c.hit?'客人被砸到","sfx('talk',c.look,1);toast(c.hit?'客人被砸到")
z("全店鼓掌！人氣上升。','good')","全店鼓掌！人氣上升。','good');sfx('clap')")
z("function gift(c,k){","function gift(c,k){setTimeout(()=>sfx('talk',c.look),150);")
z("S.clean=cl(S.clean+3,0,100);sf.tap();closeUI()","S.clean=cl(S.clean+3,0,100);sfx('mop');closeUI()")
z("A[b.dataset.a]?.(b.dataset.v,b)});","if(b.tagName=='BUTTON'&&mode!='open')sfx('ui');A[b.dataset.a]?.(b.dataset.v,b)});")
z("${mob()?'':btn('mute','',S.mute?'開聲音':'靜音')}","${mob()?'':btn('snd','','聲音')}")
z("${mob()?btn('mute','',S.mute?'開聲音':'靜音'):''}","${btn('snd','','聲音設定')}")
z("mute(){S.mute=!S.mute;render2()}","mute(){AU.wake();AU.set('mute',AU.V.mute?0:1);const m=$('#dlg [data-a=mute]');if(m){m.textContent=AU.V.mute?'開聲音':'全部靜音';m.className=AU.V.mute?'on':''}},snd(){open(`<h2>聲音</h2>${AU.ui()}${endRow(btn('x','','好','pri'))}`)},resume(){D.pause=false;close();render()}")
z("pause(){D.pause=!D.pause;render()}","pause(){D.pause=!D.pause;render();if(D.pause&&mob())open(`<h2>暫停中</h2>${AU.ui()}${endRow(btn('resume','','繼續營業','pri'))}`,true)}")
z("em{font-style:normal}","""em{font-style:normal}
.snd{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px 14px;align-items:center;margin:8px 0 14px;font-weight:700}.snd input{padding:0;border:0;background:none;accent-color:var(--red);height:44px}""")
z("window.__game={","window.__game={AU,")

# 配方改用小圖
i=s.index("if(t){const l=[...L];g=`<b>#${t.t.id}");j=s.index("put('#rcp',g)}",i)
s=s[:i]+"""if(t){const l=[...L];let nx=!D.bb;const tl=(k,n,d)=>{const h=`<span class="${d?'d':nx||nx==null?'n':''}">${ig3(k)}<i>${n}</i></span>`;return h};const R0=[['bun','麵包',!!D.bb],...MENU[t.i.k].r.map(k=>{const i=l.indexOf(k);if(i>=0)l.splice(i,1);return[k,cn(k).replace(/醬$|片$/,''),i>=0]}),['top','麵包',false]],f=R0.findIndex(x=>!x[2]);g=`<b>#${t.t.id} ${MENU[t.i.k].n}</b><div>${R0.map(([k,n,d],i)=>`<span class="${d?'d':i==f?'n':''}">${ig3(k)}<i>${n}</i></span>`).join('')}</div>`}else g='<b>目前沒有漢堡要做</b>'}"""+s[j:]
s=s.replace("""let nx=!D.bb;const tl=(k,n,d)=>{const h=`<span class="${d?'d':nx||nx==null?'n':''}">${ig3(k)}<i>${n}</i></span>`;return h};""","")
z("const toast=(t,c='')=>{","const ig3=k=>{const u=use3&&W3.thumb?.(k);return u?`<img src=\"${u}\" alt=\"\">`:k=='top'||k=='bun'?'':one(k)};\nconst toast=(t,c='')=>{")
z("return`<span class=\"${i>=0?'d':''}\">${cn(k)}</span>`}).join('')}</div>`:'<p class=\"sm\">目前沒有漢堡要做。</p>'}","return`<span class=\"${i>=0?'d':''}\">${ig3(k)}${cn(k)}</span>`}).join('')}</div>`:'<p class=\"sm\">目前沒有漢堡要做。</p>'}")
i=s.index("#rcp{position:absolute");j=s.index("\n",i)
s=s[:i]+"""#rcp{position:absolute;left:8px;top:8px;max-width:calc(100% - 150px);font-size:15px;pointer-events:none}#rcp:empty,#stage:not(.bench) #rcp{display:none}#rcp b{display:inline-block;background:var(--mus);border:2px solid var(--ink);border-radius:7px;padding:1px 8px;margin-bottom:4px}#rcp div{display:flex;gap:4px}#rcp span{position:relative;flex:0 1 66px;min-width:0;display:flex;flex-direction:column;align-items:center;background:var(--pap);border:2px solid var(--ink);border-radius:8px;padding:2px 1px 1px}#rcp img,#rcp svg{width:46px;height:46px;max-width:100%;object-fit:contain}#rcp i{font-style:normal;font-weight:700;font-size:12px;line-height:1.25;white-space:nowrap}#rcp .n{background:var(--mus);border-color:var(--red);box-shadow:0 0 0 2px var(--red)}#rcp .d{background:#cfe8c4}#rcp .d img,#rcp .d svg{opacity:.4}#rcp .d::after{content:'✓';position:absolute;inset:0 0 14px;display:grid;place-items:center;color:var(--ok);font-size:28px;font-weight:900}.rc span{display:inline-flex;align-items:center;gap:4px}.rc img,.rc svg{width:26px;height:26px}"""+s[j:]
z("#rcp{font-size:13px;left:6px;top:6px;gap:3px;max-width:96%}#rcp b,#rcp span{padding:0 6px}","#rcp{font-size:13px;left:6px;right:6px;top:5px;max-width:none}#rcp b{padding:0 7px;margin-bottom:3px}#rcp div{gap:3px}#rcp span{flex:0 1 50px;border-radius:7px;padding:0}#rcp img,#rcp svg{width:32px;height:32px}#rcp i{font-size:11px;line-height:1.2}#rcp .d::after{font-size:22px;inset:0 0 12px}}\n@media (max-height:520px) and (orientation:landscape){.bench #rcp{display:flex;gap:4px;align-items:center}#rcp b{margin:0;flex:none}#rcp div{flex:1;min-width:0}#rcp img,#rcp svg{width:24px;height:24px}#rcp i{font-size:10px}")
# 通知移到場景下緣，縮小、縮短，不重複
z("#toast#toast{top:52px;bottom:auto;width:min(420px,calc(100vw - 20px))}#toast div{padding:6px 12px;font-size:14px;opacity:.95}","#toast div{padding:2px 12px;font-size:14px;line-height:1.35}")
z("width:min(460px,calc(100vw - 28px));pointer-events:none;z-index:9}","align-items:center;width:min(460px,calc(100vw - 16px));pointer-events:none;z-index:9}")
z("d.textContent=t;$('#toast').append(d);","d.textContent=t;const Q=$('#toast');for(const e of[...Q.children])if(e.textContent==t)e.remove();const st=$('#stage'),r=st&&!st.hidden&&mode!='title'?st.getBoundingClientRect():null;if(r&&r.height&&r.bottom>80&&r.bottom<=innerHeight+2){Q.style.left=r.left+r.width/2+'px';Q.style.maxWidth=r.width-12+'px';Q.style.bottom=innerHeight-r.bottom+(mode=='hub'?64:3)+'px'}else Q.style.left=Q.style.bottom=Q.style.maxWidth='';Q.append(d);")
z("setTimeout(()=>d.remove(),3200)","setTimeout(()=>d.remove(),1500+t.length*60)")
assert "snd([" not in s and "S.mute" not in s, [m.group(0) for m in re.finditer(r".{30}(snd\(\[|S\.mute).{30}",s)]
from xmas import apply
s=apply(s)
import cards
s=cards.apply(s)
import cshop
s=cshop.apply(s)
import replies
s=replies.apply(s)
import regs
s=regs.apply(s)
import lab
s=lab.apply(s)
import fixes
s=fixes.apply(s)
import pets
s=pets.apply(s)
import ai
s=ai.apply(s)
import crew
s=crew.apply(s)
import goal
s=goal.apply(s)
t='https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js'
assert s.count(t)==1
open('../index.html','w').write(s.replace(t,'lib/three.min.js'))
