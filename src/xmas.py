# 聖誕造型：套在 build.py 產生的字串 s 上（z 會檢查每個替換點）
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    # ---- 開關 ----
    z("/* ========= 資料 ========= */","""/* ========= 聖誕造型 ========= */
const XK='corner-burger-skin';let xm=(()=>{try{const v=localStorage.getItem(XK);if(v!=null)return v=='xmas'}catch{}return new Date().getMonth()==11})();
document.documentElement.classList.toggle('xmas',xm);
/* ========= 資料 ========= */""")
    # ---- 餐點資料 ----
    z("bacon:{n:'培根',c:8,sp:.05}};","bacon:{n:'培根',c:8,sp:.05},hash:{n:'聖誕樹薯餅',c:8},cocoa:{n:'熱可可粉',c:6}};")
    z("peanut:'花生醬'};\nconst MENU","peanut:'花生醬',cran:'蔓越莓醬'};\nconst MENU")
    z(" secret:{n:'花生培根堡'"," xburger:{n:'聖誕紅莓雞堡',p:119,lv:1,x:1,k:'b',r:['chicken','cheese','lettuce','cran']},\n xhash:{n:'聖誕樹薯餅',p:55,lv:1,x:1,k:'f',u:'hash'},xcocoa:{n:'棉花糖熱可可',p:59,lv:1,x:1,k:'d',u:'cocoa'},\n secret:{n:'花生培根堡'")
    z("nugget:{at:'fry',t:6,b:9,q:3,u:'nug'}};","nugget:{at:'fry',t:6,b:9,q:3,u:'nug'},xhash:{at:'fry',t:6,b:9,q:2,u:'hash'}};")
    z("const has=k=>k=='secret'?!!S.secret:S.lv>=MENU[k].lv;","const has=k=>k=='secret'?!!S.secret:MENU[k].x&&!xm?false:S.lv>=MENU[k].lv;")
    z(".filter(k=>k!='secret'||S.secret).map(k=>{const m=MENU[k]",".filter(k=>(k!='secret'||S.secret)&&(!MENU[k].x||xm)).map(k=>{const m=MENU[k]")
    z("['fries','chicken','nugget','fishf'].filter(k=>use.has(k))","['fries','chicken','nugget','fishf','xhash'].filter(k=>use.has(k))")
    z("shake:'#fff1cf'};\nfunction getAmmo","shake:'#fff1cf',xhash:'#d99531',xcocoa:'#6b3a20'};\nfunction getAmmo")
    z("S=o;ST.x=875;","S=o;for(const k in ING){S.raw[k]??=0;S.rdy[k]??=0;S.mk??={};S.mk[k]??=1}for(const k of['cash','spent','loan'])if(!Number.isFinite(S[k]))S[k]=k=='cash'?1000:0;for(const k in MENU){S.price[k]??=MENU[k].p;S.act[k]??=1}ST.x=875;")
    z("genOrder(t){const a=active(),","genOrder(t){const a=active();if(xm&&!t.big&&R()<.3&&XSET.every(k=>a.includes(k)))return[...XSET];const ",1)
    z("b=a.filter(k=>MENU[k].k=='b'),f=a.filter","b=a.filter(k=>MENU[k].k=='b'),f=a.filter")
    z("const cn=k=>ING[k]?.n||SAUCE[k]||MENU[k].n;","const cn=k=>ING[k]?.n||SAUCE[k]||MENU[k].n,XSET=['xburger','xhash','xcocoa'],isX=o=>xm&&XSET.every(k=>o.includes(k));")
    z("t0:D.t};D.tk.push(t);","t0:D.t};D.tk.push(t);if(isX(items)){S.xs=(S.xs||0)+1;if(S.xs==10)ach('xmas')}")
    z("king:['街區霸主'","xmas:['聖誕大餐','賣出 10 份聖誕特餐（雞堡、薯餅、熱可可）'],king:['街區霸主'")
    # ---- 2D 圖 ----
    z(" peanut:[4,y=>"," cran:[5,y=>`<path d=\"M14 ${y-4}h72v4H70q-4 8-8 0H34q-4 7-8 0H14z\" fill=\"#a3122a\"/><g fill=\"#d42a4a\"><circle cx=\"30\" cy=\"${y-4}\" r=\"3\"/><circle cx=\"52\" cy=\"${y-4}\" r=\"3\"/><circle cx=\"72\" cy=\"${y-4}\" r=\"3\"/></g>`],\n peanut:[4,y=>")
    z("shake:cup('#fff1cf','#0d7480')};","""shake:cup('#fff1cf','#0d7480'),
 xhash:`<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M26 46h8v10h-8z" fill="#b8721c"/><path d="M30 3l12 15h-6l10 14h-7l11 15H10l11-15h-7l10-14h-6z" fill="#e2a03a" stroke="#9a5f10" stroke-width="2.5" stroke-linejoin="round"/><g fill="#c8281f"><circle cx="30" cy="20" r="2.6"/><circle cx="24" cy="32" r="2.6"/><circle cx="36" cy="40" r="2.6"/></g></svg>`,
 xcocoa:`<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M44 26q13-2 11 10t-14 9" fill="none" stroke="#c8281f" stroke-width="5"/><path d="M8 18h38l-3 34q-1 5-6 5H17q-5 0-6-5z" fill="#c8281f" stroke="#2c1613" stroke-width="2"/><ellipse cx="27" cy="18" rx="19" ry="5" fill="#5a2f18" stroke="#2c1613" stroke-width="2"/><path d="M10 34h34l-.8 7H10.7z" fill="#fff"/><g fill="#fff" stroke="#d8cfc4"><rect x="16" y="9" width="10" height="8" rx="2"/><rect x="28" y="10" width="10" height="8" rx="2"/></g></svg>`};""")
    z("teri:'#4a2208',peanut:'#c78a3c'};\nconst one","teri:'#4a2208',peanut:'#c78a3c',cran:'#a3122a'};\nconst one")
    # 換裝：主角聖誕老公公、店員小精靈、路人有的戴聖誕帽或鹿角
    z("const HAT={","""const XL=p=>{if(!xm||!p||p.xl)return p;if(p.hat=='chef')return{...p,xl:1,hat:'santa',o:'santa',sh:'#c8281f',pt:'#b3221a',ap:''};if(p.hat=='cap'&&p.sh=='#c8281f')return{...p,xl:1,hat:'elf',o:'elf',sh:'#2f7d32',pt:'#c8281f'};if(p.hat||p.o=='tour')return p;const n=(p.hr*3+SK.indexOf(p.sk)*5+SH.indexOf(p.sh)*2+20)%5;return n==0?{...p,xl:1,hat:'xhat'}:n==1?{...p,xl:1,hat:'deer'}:n==2?{...p,xl:1,scf:1}:p};
const XHAT=(a,b)=>`<path d="M-20-82Q-12-108 6-110q16 0 19 16-9-7-14-5 6 8 7 17z" fill="${a}"/><rect x="-23" y="-86" width="46" height="9" rx="4.5" fill="${b}"/><circle cx="25" cy="-93" r="5" fill="${b}"/>`;
const HAT={santa:()=>XHAT('#c8281f','#fff'),xhat:()=>XHAT('#c8281f','#fff'),elf:()=>XHAT('#2f7d32','#ffc42b'),deer:()=>`<path d="M-21-82Q0-92 21-82" fill="none" stroke="#7a4a22" stroke-width="4"/><path d="M-12-88l-6-16M-15-96l-9-4M12-88l6-16M15-96l9-4" stroke="#7a4a22" stroke-width="4" stroke-linecap="round" fill="none"/>`,""")
    z("const person=p=>`<ellipse","const person=p0=>{const p=XL(p0);return `<ellipse")
    z("${face(p)}</g>`;\nconst face=p=>`","${p.hat=='santa'?'<rect x=\"-17\" y=\"-33\" width=\"34\" height=\"6\" fill=\"#1d1d1f\"/><rect x=\"-4\" y=\"-34\" width=\"8\" height=\"8\" fill=\"#ffc42b\"/><path d=\"M-3-55h6v22h-6zM-17-24h34v5h-34z\" fill=\"#fff\"/>':''}${face(p)}</g>`};\nconst face=p0=>{const p=XL(p0);return `")
    z("""<path class="m0" d="M-6-57q6-7 12 0M-13-77l8 3M13-77l-8 3"/></g>`;""","""<path class="m0" d="M-6-57q6-7 12 0M-13-77l8 3M13-77l-8 3"/></g>`+(p.hat=='santa'?'<path d="M-20-66q-3 26 20 28 23-2 20-28-4 11-13 9-7 3-14 0-9 2-13-9z" fill="#fff" stroke="#e4e4e4"/><path d="M-6-57q6 5 12 0" stroke="#8a3a30" stroke-width="2" fill="none"/>':'')};""")
    # ---- 介面 ----
    z("<span class=\"wx\">${WTH[S.wx][0]}</span>","<span class=\"wx\">${xm?{sun:'冬陽',cloud:'微雪',rain:'大雪',hot:'暖冬'}[S.wx]:WTH[S.wx][0]}</span>")
    z("<div id=\"title\"><h1>街角速食店</h1>","<div id=\"title\"><div class=\"tt\"><h1>街角速食店</h1>${btn('skin','',xm?'聖誕造型：開':'聖誕造型：關',xm?'xon':'')}</div>")
    z("${btn('snd','','聲音設定')}","${btn('skin','',xm?'換回平常造型':'換成聖誕造型',xm?'':'xon')}${btn('snd','','聲音設定')}")
    z("snd(){open(`<h2>聲音</h2>","skin(){xm=!xm;try{localStorage.setItem(XK,xm?'xmas':'off')}catch{}document.documentElement.classList.toggle('xmas',xm);W3?.reskin();for(const k in shown)delete shown[k];if(mode=='title'){const v=$('#nm')?.value;title();if(v!=null)$('#nm').value=v}else{close();hub()}toast(xm?'聖誕造型開啟！菜單多了三樣限定餐點。':'換回平常造型了。','good');if(xm)sfx('hoho')},snd(){open(`<h2>聲音</h2>")
    z("em{font-style:normal}","""em{font-style:normal}
#title .tt{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px}#title .tt h1{margin:0;font-size:clamp(32px,8vw,52px)}.tt button{flex:none}
@media (max-width:900px),(max-height:520px){.m-open #pPos .pb{position:sticky;bottom:0;background:var(--pap);z-index:2;display:flex;flex-wrap:nowrap;align-items:center;gap:6px;margin-top:5px;padding-top:5px}.m-open #pPos .pb .ent{flex:1 1 0;min-width:0;display:flex;flex-wrap:nowrap;overflow-x:auto;gap:4px;margin:0;padding:0;border:0;min-height:0}.m-open #pPos .pb .ent>*{flex:none;font-size:13px;padding-inline:7px}.m-open #pPos .pb>.row{flex:none;margin:0;flex-wrap:nowrap}.m-open #pPos .kp:has(>:nth-child(13)){grid-template-columns:repeat(5,minmax(0,1fr))}.m-open #pPos .kp:has(>:nth-child(13)) button{font-size:11.5px;line-height:1.15;padding:1px;min-height:43px}.m-open #pPos:has(.kp>:nth-child(13)) .say{margin-bottom:5px}}
button.xon{background:#1f6b3f;color:#fff}
.xmas{--teal:#1f6b3f}.xmas body{background:#dcebe4}.xmas .m-hub .tabs,.xmas body.m-hub .tabs{background:#dcebe4}
.xmas #hud{position:relative}.xmas #hud::after{content:'';position:absolute;left:0;right:0;bottom:-7px;height:12px;pointer-events:none;z-index:3;background:radial-gradient(circle at 10px 6px,#ffc42b 3.6px,#0000 4.4px) 0 0/80px 12px repeat-x,radial-gradient(circle at 30px 6px,#3fbf6a 3.6px,#0000 4.4px) 0 0/80px 12px repeat-x,radial-gradient(circle at 50px 6px,#fff 3.6px,#0000 4.4px) 0 0/80px 12px repeat-x,radial-gradient(circle at 70px 6px,#5cc8ff 3.6px,#0000 4.4px) 0 0/80px 12px repeat-x,linear-gradient(#12402a,#12402a) 0 5px/100% 2px no-repeat}""")
    # ---- 3D 人物 ----
    z("function person3(p){","function person3(p0){const p=XL(p0);")
    z("if(o=='chef')sh='#fbfaf6';","if(o=='chef')sh='#fbfaf6';const xs=o=='santa',xe=o=='elf',wf='#fdfdfb';")
    z("if(o!='dress'&&o!='chef'&&o!='hoodie')b.a('cyl','#2b1d18'","""if(xs)b.a('sph2',sh,0,.98,.035,.235,.2,.2).a('cyl','#19191b',0,.9,.012,.245,.07,.212).a('box','#ffc42b',0,.9,.226,.1,.095,.02).a('box','#19191b',0,.9,.235,.055,.05,.012).a('ring',wf,0,.77,.01,.235,.205,.32,P/2).a('box',wf,0,1.1,.205,.075,.32,.05,-.1).a('ring',wf,0,1.32,.01,.125,.11,.4,P/2);
  else if(xe){b.a('cyl','#19191b',0,.88,0,.224,.045,.178).a('box','#ffc42b',0,.88,.178,.06,.055,.014);for(let i=0;i<9;i++)b.a('cone',i%2?'#c8281f':'#ffc42b',Math.sin(i*.698)*.13,1.285,Math.cos(i*.698)*.115,.055,.11,.03,P-Math.cos(i*.698)*.7,0,Math.sin(i*.698)*.7);for(let i=0;i<3;i++)b.a('sph','#ffc42b',0,1.16-i*.09,.186,.016)}
  else if(o!='dress'&&o!='chef'&&o!='hoodie')b.a('cyl','#2b1d18'""")
    z("if(p.ap){const ac=","if(p.scf){const c1=['#c8281f','#2f7d32'][p.hr%2];b.a('ring',c1,0,1.345,.01,.12,.11,.55,P/2).a('box',c1,.07,1.2,.19,.07,.26,.025,-.06,0,.08).a('box','#fff',.066,1.13,.196,.072,.03,.027,-.06,0,.08).a('box','#fff',.074,1.22,.192,.072,.03,.027,-.06,0,.08)}\n  if(p.ap){const ac=")
    z("  if(p.hat=='chef'){h.a('cyl','#fff',0,hy+.3","""  if(p.hat=='santa'||p.hat=='elf'||p.hat=='xhat'){const c1=p.hat=='elf'?'#2f7d32':'#c8281f',c2=p.hat=='elf'?'#ffc42b':wf;h.a('dome',c1,0,hy+.17,-.01,.35,.3,.355).a('sph2',c1,.05,hy+.44,-.03,.2,.17,.2).a('sph2',c1,.17,hy+.52,-.04,.13,.12,.13).a('sph2',c1,.28,hy+.49,-.04,.09,.1,.09).a('sph2',c1,.345,hy+.4,-.04,.06,.09,.06).a('sph2',c2,.365,hy+.3,-.03,.075,.075,.075);for(let i=0;i<18;i++)h.a('sph2',c2,Math.cos(i*P/9)*.335,hy+.185,Math.sin(i*P/9)*.34-.01,.072,.066,.072)}
  if(p.hat=='elf')for(const s of[-1,1])h.a('cone',sk,s*.4,hy+.02,-.01,.05,.2,.03,0,0,-s*1.15);
  if(p.hat=='deer'){h.a('ring','#5a3420',0,hy+.1,-.01,.352,.33,.2,P/2-.85);for(const s of[-1,1])h.a('cap','#8a5a2f',s*.17,hy+.45,-.06,.024,.1,.024,0,0,-s*.35).a('cap','#8a5a2f',s*.27,hy+.5,-.06,.018,.05,.018,0,0,-s*1).a('cap','#8a5a2f',s*.2,hy+.6,-.06,.018,.05,.018,0,0,s*.35).a('sph2','#8a5a2f',s*.3,hy+.27,-.04,.09,.045,.03,0,0,s*.4)}
  if(p.hat=='santa'){for(const[x,y,z_,q]of[[0,-.33,.16,.15],[-.12,-.3,.17,.13],[.12,-.3,.17,.13],[-.22,-.2,.14,.105],[.22,-.2,.14,.105],[-.28,-.09,.08,.075],[.28,-.09,.08,.075],[0,-.42,.13,.1],[-.07,-.4,.15,.09],[.07,-.4,.15,.09],[0,-.24,.235,.085],[-.09,-.225,.225,.07],[.09,-.225,.225,.07]])h.a('sph2',wf,x,hy+y,z_,q,q*.95,q*.8);for(const s of[-1,1])h.a('sph2',wf,s*.062,hy-.105,.3,.075,.034,.036,0,s*.25,-s*.28)}
  if(p.hat=='chef'){h.a('cyl','#fff',0,hy+.3""")
    z("else f.a('cyl',o=='suit'?'#fff':dk(sh,.88)","else if(xs)f.a('ring',wf,0,-.185,0,.05,.05,.42,P/2);else f.a('cyl',o=='suit'?'#fff':xe?'#ffc42b':dk(sh,.88)")
    z("f.a('sph2',sk,0,-.26,.008,.048,.062,.04)","f.a('sph2',xs?wf:sk,0,-.26,.008,.048,.062,.04)")
    z("o=='staff'||o=='chef'?'#1d1d1f'","o=='staff'||o=='chef'||xs?'#1d1d1f':xe?'#2f7d32'")
    z("else kn.a('cyl',dk(lc,.85),0,-.3,0,.083,.04,.083);","else if(xs)kn.a('cyl','#1d1d1f',0,-.27,0,.086,.14,.086).a('ring',wf,0,-.195,0,.08,.08,.38,P/2);else kn.a('cyl',dk(lc,.85),0,-.3,0,.083,.04,.083);")
    # 第一人稱與備料時的袖子
    z("const sl=S?.look?'#fbfaf6':'#c8281f'","const sl=S?.look&&!xm?'#fbfaf6':'#c8281f'")
    for a,n in [("'cap','#fbfaf6',.14,.78",1),("'cap','#fbfaf6',-.12,.3,.75",1),("'cap','#fbfaf6',1.05,.82",1),("'cap','#fbfaf6',.1,.42,.62",1)]:z(a,a.replace("'#fbfaf6'","SLV()"),n)
    z(" /* 文字 */"," const SLV=()=>xm?'#c8281f':'#fbfaf6',XC=['#ff4a3d','#ffd34d','#4fd07a','#5cc8ff'],XA=new T.MeshBasicMaterial({vertexColors:true}),XB=new T.MeshBasicMaterial({vertexColors:true});let xa=null,xb=null,snow3=null;\n const bulbs=(x0,x1,y,z_,st=.42,sag=.12,r_=.07)=>{const n=Math.max(2,Math.round((x1-x0)/st));for(let i=0;i<=n;i++)(i%2?xa:xb).a('dot',XC[i%4],x0+(x1-x0)*i/n,y-Math.abs(Math.sin(i*.75))*sag,z_,r_)};\n const pine=(b,x,z_,s,n,lit)=>{b.a('cyl','#6b4425',x,.3*s,z_,.14*s,.6*s,.14*s);for(let i=0;i<4;i++){const y=(.95+i*.58)*s,w=(1.05-i*.24)*s,h=.95*s;b.a('cone',n?['#1f4a34','#235239'][i%2]:['#2c6b45','#337a4f'][i%2],x,y,z_,w,h,w).a('cone',n?'#b9c6e0':'#fff',x,y+h*.3,z_,w*.42,h*.42,w*.42)}if(lit){for(let i=0;i<30;i++){const f=i/30,a=i*2.4,y=(.62+f*2.1)*s,w=(1.02-f*.82)*s*.93;(i%2?xa:xb).a('sphS',XC[i%4],x+Math.cos(a)*w,y,z_+Math.sin(a)*w,.075*s)}xa.a('sphS','#ffe05a',x,3.25*s,z_,.15*s);for(let i=0;i<5;i++)xa.a('cone','#ffe05a',x+Math.sin(i*P*.4)*.17*s,3.25*s+Math.cos(i*P*.4)*.17*s,z_,.07*s,.22*s,.05*s,0,0,-i*P*.4)}return b};\n const wreath=(b,x,y,z_,r_)=>{for(let i=0;i<14;i++)b.a('sphS',i%2?'#2c6b45':'#3b8a58',x+Math.cos(i*P/7)*r_,y+Math.sin(i*P/7)*r_,z_,r_*.27);for(let i=0;i<5;i++)b.a('dot','#e0342a',x+Math.cos(i*1.257+.3)*r_,y+Math.sin(i*1.257+.3)*r_,z_+r_*.24,r_*.12);b.a('sphS','#c8281f',x-r_*.3,y-r_,z_+r_*.25,r_*.28,r_*.2,r_*.12,0,0,.4).a('sphS','#c8281f',x+r_*.3,y-r_,z_+r_*.25,r_*.28,r_*.2,r_*.12,0,0,-.4);return b};\n const gift3=(b,x,y,z_,s,c1,c2)=>b.a('box',c1,x,y+s*.4,z_,s,s*.8,s).a('box',c2,x,y+s*.4,z_,s*.2,s*.82,s*1.02).a('box',c2,x,y+s*.4,z_,s*1.02,s*.82,s*.2).a('sphS',c2,x-s*.16,y+s*.88,z_,s*.17,s*.1,s*.1,0,0,.4).a('sphS',c2,x+s*.16,y+s*.88,z_,s*.17,s*.1,s*.1,0,0,-.4);\n const xLights=()=>{if(xa.p.length)sc.add(xa.m(XA));if(xb.p.length)sc.add(xb.m(XB));xa=xb=null};\n /* 文字 */")
    # ---- 3D 餐點 ----
    z("peanut:['cyl','#c78a3c',.045,.47]};","peanut:['cyl','#c78a3c',.045,.47],cran:['cyl','#a3122a',.05,.47]};")
    z("peanut:'花生',cola:'可樂'","peanut:'花生',cran:'紅莓',hash:'樹薯餅',xcocoa:'熱可可',cola:'可樂'")
    z("SCOL={ketchup:'#c8281f',mayo:'#ffe9a8',teri:'#4a2208',peanut:'#c78a3c'}","SCOL={ketchup:'#c8281f',mayo:'#ffe9a8',teri:'#4a2208',peanut:'#c78a3c',cran:'#a3122a'}")
    z("RK={potato:'fries',nug:'nugget'}","RK={potato:'fries',nug:'nugget',hash:'xhash'}")
    z("raw=['beef','bacon','potato','chicken','nug','fishf']","raw=['beef','bacon','potato','chicken','nug','fishf','hash']")
    z("'mayo','teri','peanut'].filter(k=>U.has(k))","'mayo','teri','peanut','cran'].filter(k=>U.has(k))")
    z("const sp=.8,row=(l,x0,z,type,per=99)=>l.forEach((k,i)=>{const n=l.length,","const sp=.8,row=(l,x0,z,type,per=99,sp=.8)=>l.forEach((k,i)=>{const n=l.length,")
    z("add('p'+k,type,k,x,zz,.8,.6,.95,.08)","add('p'+k,type,k,x,zz,sp,.6,.95,.08)")
    z("if(por){const n=raw.length;row(raw,-(n-1)*sp/2,-1.8,'raw');","if(por){const n=raw.length,s6=Math.min(.8,5/n);row(raw,-(n-1)*s6/2,-1.8,'raw',99,s6);")
    z("row(top,-4.7,1.35,'top')}","row(top,-4.7,1.35,'top',99,Math.min(.8,6.7/top.length))}")
    z("ds=por?.56:.78;","ds=por?(dk.length>3?.47:.56):dk.length>3?.62:.78;")
    z("c={cola:'#5a1f16',tea:'#c46a1c',shake:'#fff1cf'}[k];const hh","c={cola:'#5a1f16',tea:'#c46a1c',shake:'#fff1cf',xcocoa:'#1f6b3f'}[k];const hh")
    z("else if(k=='nugget')for(let i=0;i<4;i++)b.a('sph','#d99531'","else if(k=='xhash'){for(const[X,r_]of[[-.09,-.25],[.1,.2]]){hashB(b,x+X,.36,z,.62,'#dc9a35',1,r_)}b.a('tap','#1f6b3f',x,.14,z,.24,.28,.13,P)}else if(k=='xcocoa'){b.a('cyl','#c8281f',x,.24,z,.19,.44,.19).a('cyl','#fff',x,.24,z,.194,.1,.194).a('cyl','#5a2f18',x,.465,z,.17,.02,.17).a('ring','#c8281f',x+.22,.25,z,.1,.12,.16);for(let i=0;i<5;i++)b.a('box','#fff',x+Math.cos(i*1.3)*.09,.5+(i%2)*.03,z+Math.sin(i*1.3)*.09,.075,.06,.075,.2*i,i)}\n  else if(k=='nugget')for(let i=0;i<4;i++)b.a('sph','#d99531'")
    z("const foodB=(k,x,z,b)=>{","const hashB=(b,x,y,z,s,c,up,rz=0)=>{for(let i=0;i<3;i++){const h=(.0+i*.2-.18)*s,w=(.36-i*.085)*s;up?b.a('cone',c,x-Math.sin(rz)*h,y+Math.cos(rz)*h,z,w,.36*s,.09*s,0,0,rz):b.a('cone',c,x,y,z-h,w,.36*s,.09*s,-P/2)}up?b.a('box',c,x+Math.sin(rz)*.4*s,y-Math.cos(rz)*.4*s,z,.1*s,.14*s,.09*s,0,0,rz):b.a('box',c,x,y,z+.4*s,.1*s,.09*s,.14*s);return b};\n const foodB=(k,x,z,b)=>{")
    z("else if(k=='fishf'){b.a('box','#e8cd97',x,y+.07*s","else if(k=='hash'){hashB(b,x,y+.09*s,z,.92*s,'#ecd9a0');crumb(b,['#f6e8bd','#dcc07a'],x,y+.13*s,z+.05*s,.17*s,.05*s,.22*s,26,.028*s)}else if(k=='fishf'){b.a('box','#e8cd97',x,y+.07*s")
    z("function layB(l,b,y,i=0,x=0,z=0){","function layB(l,b,y,i=0,x=0,z=0){if(l=='cran')for(let k=0;k<11;k++)b.a('sphS',k%3?'#c4203c':'#8c0f24',x+Math.cos(k*2.4)*.3*Math.sqrt((k+.5)/8),y+.045,z+Math.sin(k*2.4)*.3*Math.sqrt((k+.5)/8),.075,.06,.075);")
    # 2D 雪景
    z("fill=\"${n?'#6d6470':'#c9b8a0'}\"/>","fill=\"${xm?n?'#8f9cc4':'#eef4f8':n?'#6d6470':'#c9b8a0'}\"/>")
    z("function streetSVG(){","function streetSVG(){const o=street0();return xm?o+`<g pointer-events=\"none\"><g fill=\"#fff\" opacity=\".9\">${Array.from({length:150},(_,i)=>`<circle cx=\"${(i*397)%ST.W}\" cy=\"${(i*83)%400}\" r=\"${1.6+i%3}\"/>`).join('')}</g>${PLACE().filter(p=>!p.board&&!p.park).map(p=>{const t=350-(p.h||250);return`<path d=\"M${p.x-4} ${t+4}q${p.w/8}-16 ${p.w/4+2} 0t${p.w/4+2} 0 ${p.w/4+2} 0 ${p.w/4+2} 0v-9H${p.x-4}z\" fill=\"#fff\"/>${Array.from({length:Math.floor(p.w/22)},(_,i)=>`<circle cx=\"${p.x+12+i*22}\" cy=\"${t+17+(i%2)*4}\" r=\"4\" fill=\"${['#ff4a3d','#ffd34d','#4fd07a','#5cc8ff'][i%4]}\"/>`).join('')}`}).join('')}</g>`:o}\nfunction street0(){")
    # ---- 街景 ----
    z("const tree=(b,x,z,s,n)=>b.a(","const tree=(b,x,z,s,n)=>xm?pine(b,x,z,s*1.05,n):b.a(")
    z("w=='hot'?['#ffb85c','#ffe6a8']:['#5fbfd0','#d3f0ec'],st=begin('street'","xm?['#86b4d6','#eaf3f8']:w=='hot'?['#ffb85c','#ffe6a8']:['#5fbfd0','#d3f0ec'],st=begin('street'")
    z("W=Rr-L,cx=(L+Rr)/2,b=new B;","W=Rr-L,cx=(L+Rr)/2,b=new B;xa=new B;xb=new B;")
    z("b.a('box',n?'#6d6470':'#cdbda6',cx,-.1,-6,W,.2,11.2)","const gnd=xm?n?'#8f9cc4':'#eef4f8':n?'#6d6470':'#cdbda6';b.a('box',gnd,cx,-.1,-6,W,.2,11.2)")
    z("a('box',n?'#6d6470':'#cdbda6',cx,-.1,7.4,W,.2,3.6);","a('box',gnd,cx,-.1,7.4,W,.2,3.6);if(xm)for(let i=0;i<60;i++)b.a('sphS',n?'#a7b3d6':'#fff',L+i*W/60,-.12,(i%2?-.42:5.62)+Math.sin(i*3)*.1,.9+.4*Math.sin(i*5),.16+.08*Math.sin(i*2),.26);")
    z("for(let x=L;x<Rr;x+=1.6)b.a('box',n?'#5f5764':'#bba98f'","if(!xm)for(let x=L;x<Rr;x+=1.6)b.a('box',n?'#5f5764':'#bba98f'")
    z("b.a('box',n?'#3b5f3a':'#79ad54',px,.02,-5.5","if(xm){pine(b,px-.2,-6.1,1.75,n,1);gift3(b,px-1.4,.05,-4.6,.6,'#c8281f','#ffc42b');gift3(b,px+1,.05,-4.5,.5,'#1f6b3f','#fff');gift3(b,px+.35,.05,-4.2,.38,'#5a6fb5','#ffc42b')}b.a('box',xm?gnd:n?'#3b5f3a':'#79ad54',px,.02,-5.5")
    z("tree(b,px-2.3,-6,1.15,n);tree(b,px+.6,-7,1.3,n);tree(b,px+2.6,-5,.95,n);","if(!xm)tree(b,px+.6,-7,1.3,n);tree(b,px-2.5,-6,1.05,n);tree(b,px+2.7,-5.2,.85,n);")
    z("  sc.add(b.m(),gl.m(BM));\n  for(const p of PLACE())","  if(xm){const sx=SX(640);b.a('sphM','#fff',sx,.42,-3,.5,.46,.5).a('sphM','#fff',sx,1.08,-3,.36,.34,.36).a('sphM','#fff',sx,1.6,-3,.25).a('cone','#e2711d',sx,1.6,-2.68,.05,.3,.05,P/2).a('dot','#19191b',sx-.09,1.68,-2.78,.035).a('dot','#19191b',sx+.09,1.68,-2.78,.035).a('cyl','#19191b',sx,1.8,-3,.3,.04,.3).a('cyl','#19191b',sx,1.96,-3,.19,.3,.19).a('ring','#c8281f',sx,1.36,-3,.24,.24,.6,P/2).a('box','#c8281f',sx+.14,1.18,-2.68,.09,.34,.04,-.1,0,.1).a('dot','#19191b',sx,1.12,-2.65,.035).a('dot','#19191b',sx,.98,-2.64,.035).a('cap','#6b4425',sx-.55,1.2,-3,.022,.16,.022,0,0,.9).a('cap','#6b4425',sx+.55,1.2,-3,.022,.16,.022,0,0,-.9);for(const x of lamps)wreath(b,SX(x),2.9,-.66,.3)}\n  sc.add(b.m(),gl.m(BM));\n  for(const p of PLACE())")
    z("else g=bld(p,n);sc.add(g)}","else g=bld(p,n);sc.add(g)}xLights();")
    z("  if(dark){const e=sign('打烊'","  if(xm){const o=new B,sw=n?'#b4c0e2':'#fff';o.a('box',sw,0,h+.27,-6.5,w+.36,.14,6.36);for(let i=0;i<w*1.6;i++){const X=-w/2+.2+i*.62;if(X<w/2)o.a('sphS',sw,X,h+.24,-3.36,.36,.13+.05*Math.sin(i*3+p.x),.14).a('sphS',sw,X,2.27,-3.25,.34,.08,.22,.38);if(X<w/2-.1&&i%2)o.a('cone',n?'#cfdcff':'#e6f4ff',X,h+.02-.1,-3.3,.045,.28+.1*Math.sin(i*5),.045,P)}if(p.id=='me'){wreath(o,w/2-.95,1.35,-3.36,.3);pine(o,-w/2+.55,-2.75,.62,n);for(let i=0;i<2;i++)gift3(o,-w/2+1.25+i*.42,0,-2.72,.36-.06*i,i?'#1f6b3f':'#c8281f',i?'#fff':'#ffc42b')}g.add(o.m());bulbs(x-w/2+.1,x+w/2-.1,h-.1,-3.32);bulbs(x-w/2+.1,x+w/2-.1,2.24,-2.42,.38,.02,.06);if(p.id=='me'){for(let i=0;i<16;i++)(i%2?xa:xb).a('dot',XC[i%4],x-w/2+.55+Math.cos(i*2.4)*(.6-i*.034),.42+i*.1,-2.75+Math.sin(i*2.4)*(.6-i*.034),.05);xa.a('sphS','#ffe05a',x-w/2+.55,2.02,-2.75,.1)}}\n  if(dark){const e=sign('打烊'")
    z("rain=null;if(R0){","rain=null;snow3=null;if(xm){const N=R0?1100:420,a=new Float32Array(N*3);for(let i=0;i<N;i++)a.set([R()*40-20,R()*13,R()*17-9],i*3);const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(a,3));snow3=new T.Points(g,new T.PointsMaterial({color:'#fff',size:.13,transparent:true,opacity:.92,depthWrite:false}));snow3.frustumCulled=false;sc.add(snow3)}else if(R0){")
    z("if(ufo&&!still){","if(snow3){snow3.position.x=x;if(!still){const a=snow3.geometry.attributes.position;for(let i=0;i<a.count;i++){let y=a.getY(i)-dt*(.9+(i%5)*.22);if(y<0)y+=13;a.setY(i,y);a.setX(i,a.getX(i)+Math.sin(time*1.1+i)*dt*.3)}a.needsUpdate=true}}if(ufo&&!still){")
    # ---- 店內 ----
    z("  // 兩側矮牆，門在左邊","  if(xm){xa=new B;xb=new B;for(let i=0;i<44;i++)b.a('sphS',i%2?'#2c6b45':'#3b8a58',-12.6+i*.586,5.02-Math.abs(Math.sin(i*.449))*.42,-7.4,.36,.15,.15,0,0,Math.cos(i*.449)*.5);bulbs(-12.6,12.6,4.96,-7.22,.45,.36,.09);pine(b,2.55,-6.5,1.02,0,1);gift3(b,1.95,0,-5.35,.55,'#c8281f','#ffc42b');gift3(b,3.1,0,-5.3,.48,'#1f6b3f','#fff');gift3(b,2.6,0,-5.05,.36,'#5a6fb5','#ffc42b');wreath(b,-7.75,3.7,-7.55,.42);for(let i=0;i<9;i++)b.a('sphS',i%2?'#2c6b45':'#3b8a58',-5.9+i*.79,.93-Math.abs(Math.sin(i*.785))*.16,-1.6,.42,.09,.08);bulbs(-5.95,.45,.93,-1.52,.4,.14,.055);for(const X of[-5.78,.28]){for(let i=0;i<7;i++)b.a('cyl',i%2?'#fff':'#c8281f',X,.08+i*.16,-1.5,.06,.16,.06);b.a('arc','#c8281f',X+.13,1.18,-1.5,.13,.13,.36)}for(let i=0;i<3;i++)b.a('box','#fff',4.1+i*3.4,2.19,-7.42,3.05,.1,.4);xLights()}\n  // 兩側矮牆，門在左邊")
    # ---- 料理台 ----
    z("bs.background=new T.Color('#0d7480')","bs.background=new T.Color(xm?'#1b5537':'#0d7480')")
    z("b.a('box','#0d7480',-X0-1.5+i*.5,.05+j*.5","b.a('box',xm?'#b5281f':'#0d7480',-X0-1.5+i*.5,.05+j*.5")
    # 燈光閃爍、換裝重建
    z("const pc=new WeakMap;let ps","let pc=new WeakMap,ps")
    z("function draw(dt,tx,ty,tz){","function draw(dt,tx,ty,tz){if(xm&&!still){const f=Math.sin(time*2.6)*.5+.5;XA.color.setScalar(.55+.45*f);XB.color.setScalar(1-.45*f)}")
    z("  // 煎台\n  const gs=por","  if(xm){for(let i=0;i<Math.ceil(X0*4+6);i++)b.a('sphS',i%2?'#2c6b45':'#4a9a66',-X0-1.5+i*.5,1.34-Math.abs(Math.sin(i*.52))*.16,Z0+.06,.3,.1,.1);for(let i=0;i<Math.ceil(X0*4+6);i++)gl.a('dot',XC[i%4],-X0-1.4+i*.5,1.26-Math.abs(Math.sin(i*.52))*.16,Z0+.17,.07)}\n  // 煎台\n  const gs=por")
    z("pick(TXT[key])","pick(xm&&key=='good'&&R()<.45?XTXT:TXT[key])")
    z("const TXT={","const XTXT=['店員穿成聖誕老公公，小孩開心到不想走！','熱可可上面的棉花糖超大顆，好幸福。','聖誕樹形狀的薯餅太可愛，捨不得吃。','紅莓雞堡酸酸甜甜，今年聖誕就吃這個！','店裡的燈飾好漂亮，拍了好多照片。'];\nconst TXT={")
    z("return{thumb,benchDo,gridTurn,","const reskin=()=>{pc=new WeakMap;mk3='';sz=''};\n return{thumb,benchDo,reskin,gridTurn,")
    z('照左上角的配方一層層放','照上方的配方圖一層層放')
    z("ING[k].c*S.mk[k]*","ING[k].c*(S.mk[k]??1)*")
    z('''f=R0.findIndex(x=>!x[2]);g=`<b>#${t.t.id} ${MENU[t.i.k].n}</b><div>${R0.map(([k,n,d],i)=>`<span class="${d?'d':i==f?'n':''}">${ig3(k)}<i>${n}</i></span>`)''','''xt=l[0];if(xt)R0.splice(-1,0,[xt,'多的✕',false,1]);const f=xt?R0.length-2:R0.findIndex(x=>!x[2]);g=`<b>#${t.t.id} ${MENU[t.i.k].n}</b><div>${R0.map(([k,n,d,z],i)=>z?`<span class="x" role="button" tabindex="0" data-a="rcx" data-v="${k}" aria-label="拿掉多放的${cn(k)}">${ig3(k)}<i>${n}</i></span>`:i==f?`<span class="n" role="button" tabindex="0" data-a="rcn" data-v="${k}" aria-label="放上${n}">${ig3(k)}<i>${n}</i></span>`:`<span class="${d?'d':''}">${ig3(k)}<i>${n}</i></span>`)''')
    z("top','麵包',false]],xt=l[0];","top','麵包',false]];const xt=l[0];")
    z("if(wb3()){const t=target(),L=D.bld.map(b=>b.k);","if(wb3()){const L=D.bld.map(b=>b.k);let t=target();for(const q of D.tk){const i=q.it.find(i=>!i.d&&MENU[i.k].k=='b'&&same(MENU[i.k].r,L));if(i&&!(t&&same(MENU[t.i.k].r,L)))t={t:q,i}}")
    z("const A={","const A={rcn(k){W3.benchDo(k)},rcx(k){const i=D.bld.map(b=>b.k).lastIndexOf(k);if(i<0)return;const[b]=D.bld.splice(i,1);if(COOK[k])D.hold[k].unshift({t:D.t,q:b.q??1});else if(!SAUCE[k])S.rdy[k]++;sfx('pick');render()},")
    z("if(S.rdy.bun<1)return toast('麵包用完了，按「急叫貨」補。','bad');S.rdy.bun--;const q=D.bld","if(S.rdy.bun<1&&!D.bb)return toast('麵包用完了，按「急叫貨」補。','bad');S.rdy.bun=Math.max(0,S.rdy.bun-1);const q=D.bld")
    z("#rcp .n{","#rcp .x{pointer-events:auto;cursor:pointer;background:#ffe1dc;border-color:#d62f22;color:#a01c12;outline:3px solid #d62f22}#rcp .n{pointer-events:auto;cursor:pointer;")
    return s
