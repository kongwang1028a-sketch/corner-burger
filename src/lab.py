import re
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    import base64,urllib.parse
    b64=base64.b64encode(open('icon-180.png','rb').read()).decode()
    z('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" type="image/svg+xml" href="data:image/svg+xml,'+urllib.parse.quote(open('icon.svg').read().strip())+'"><link rel="apple-touch-icon" href="data:image/png;base64,'+b64+'"><meta name="theme-color" content="#c8281f">')
    M="/* ========= 聯名卡：發卡、抱怨、開包與圖鑑 ========= */"
    z(M,open('lab.js').read()+open('deco.js').read()+M)
    # ---- 3D 店內
    i=s.index(" function shop(){bon=false;");j=s.index(" function act3(",i);p=s[i:j]
    def q(a,k,n=1):
        nonlocal p
        c=p.count(a);assert c==n,('shop',a[:80],c);p=p.replace(a,k)
    q("function shop(){bon=false;","function shop(){const WL=dcA('w'),CT_=dcA('c');bon=false;")
    q("function shell(){","function shell(){const WL=dcA('w');")
    q("for(let i=0;i<26;i++)for(let j=0;j<12;j++)b.a('box',(i+j)%2?'#f6e3bd':'#d0705a',-12.5+i,-.035,-7.2+j,1,.07,1);","floorB(b,gl);wallB(b,gl);")
    p=p.replace("'#f4dfb0'","WL[5]").replace("a('box','#0d7480',-12.75+i*.5","a('box',WL[6],-12.75+i*.5")
    p,n=re.subn(r"'#c8281f',(0,5\.3|12\.88,1\.54|-12\.88,1\.54|0,1\.05)",r"WL[7],\1",p);assert n==5,n
    q("b.a('box','#c8281f',-2.75,.52,-2.1,6.5,1.04,.9).a('box','#ffc42b',-2.75,.5,-1.63,6.5,.16,.03).a('box','#f3f5f5',-2.75","b.a('box',CT_[5],-2.75,.52,-2.1,6.5,1.04,.9).a('box',CT_[6],-2.75,.5,-1.63,6.5,.16,.03).a('box',CT_[7],-2.75")
    q("[['#ffc42b','classic',-10.6],['#0d7480','crispy',-9]]","[['#ffc42b',mySg()[0]||'classic',-10.6],['#0d7480',mySg()[1]||'crispy',-9]]")
    q("  sc.add(b.m(),gl.m(BM));\n","  dcOs().forEach((k,i)=>k&&ornB(k,b,gl,DPS[i][1],DPS[i][2],sc));\n  sc.add(b.m(),gl.m(BM));\n")
    q("(wb3()?btn('bench','','到料理台','pri'):'')+btn('vw','','視角')","(dcP?'':(wb3()?btn('bench','','到料理台','pri'):'')+btn('vw','','視角'))")
    q("auto=mob();","auto=mob()&&!dcP;")
    s=s[:i]+p+s[j:]
    i=s.index("const g=new T.Group,b=new B().a('cyl','#fffdf7',0,.92,0,.82,.09,.82)");j=s.index("if(t.st=='dirty')b.a('box','#b5652e'",i)
    s=s[:i]+"const g=new T.Group,b=tblB();\n    "+s[j:]
    z("act3('t'+t.i,t.st+","act3('t'+t.i,dcA('t')[0]+t.st+")
    z(" function thumb(k){",open('orn.js').read()+" function thumb(k){")
    z("const b=new B;k=='top'?topB(b,0,0,0):","const b=new B;k[0]=='@'?burgB(k.slice(1).split('.').filter(Boolean),1,b):k[0]=='#'?ornB(k.slice(1),b,b,0,0):k=='top'?topB(b,0,0,0):")
    z("mr.setSize(112,112,false);mr.render(sc,tcam)","{const Z=k[0]=='@'?260:k[0]=='#'?150:112;mr.setSize(Z,Z,false)}mr.render(sc,tcam)")
    z("const el=SCOL[k]?.35:.85,","const el=k[0]=='@'?.3:k[0]=='#'?.25:SCOL[k]?.35:.85,")
    z("if(p.id=='me'){const u=burgB(['beef','cheese','lettuce','ketchup']);","if(p.id=='me'){const u=burgB(MENU[S&&mySg()[0]]?.r||['beef','cheese','lettuce','ketchup']);")
    z("const vw=()=>mode=='title'||mode=='closing'?0:view;","const vw=()=>mode=='title'||mode=='closing'||dcP?0:view;")
    z("cast(e);const a=find();if(a){","cast(e);const a=dcP?null:find();if(a){")
    z("else if(mode=='hub'){const p=ray.ray.intersectPlane(fl,","else if(dcP){}else if(mode=='hub'){const p=ray.ray.intersectPlane(fl,")
    # ---- 2D 店內與外觀
    z("{id:'me',n,x:690,w:370,h:230,wall:'#ffc42b',col:'#c8281f',","{id:'me',n,x:690,w:370,h:230,wall:dcA('e')[5],col:dcA('e')[6],")
    z('<rect y="24" x="-800" width="2800" height="10" fill="#c8281f"/><g fill="#0d7480">','<rect x="-800" y="34" width="2800" height="256" fill="${dcA(\'w\')[5]}"/><rect x="-800" y="290" width="2800" height="130" fill="${dcA(\'f\')[5]}"/><rect y="24" x="-800" width="2800" height="10" fill="${dcA(\'w\')[7]}"/><g fill="${dcA(\'w\')[6]}">')
    z('<g fill="#b85f4a">${Array.from({length:105}','<g fill="${dcA(\'f\')[6]}">${Array.from({length:105}')
    z("${post(140,'#ffc42b','classic')}${post(222,'#0d7480','crispy')}","${post(140,'#ffc42b',mySg()[0]||'classic')}${post(222,'#0d7480',mySg()[1]||'crispy')}")
    z('<rect y="6" width="326" height="66" fill="#c8281f"/><rect y="40" width="326" height="10" fill="#ffc42b"/><rect x="-6" width="338" height="12" fill="#f3f5f5"','<rect y="6" width="326" height="66" fill="${dcA(\'c\')[5]}"/><rect y="40" width="326" height="10" fill="${dcA(\'c\')[6]}"/><rect x="-6" width="338" height="12" fill="${dcA(\'c\')[7]}"')
    z('<rect x="-34" y="-50" width="68" height="34" rx="6" fill="#0d7480"','<rect x="-34" y="-50" width="68" height="34" rx="6" fill="${dcA(\'t\')[6]}"')
    z('<ellipse cy="-41" rx="52" ry="13" fill="#fffdf7"','<ellipse cy="-41" rx="52" ry="13" fill="${dcA(\'t\')[5]}"')
    z(" const benchDo=k=>{"," let dcF=null;const dcLook=(c,i)=>{const p=DPS[i],f={t:[5.8,.8,-.4,10,6.4],c:[-2.7,1,-2.2,9.5,5.4],o:[cl(p[1],-9,9),1.1,p[2],9,5.6]}[c]||[0,1.2,-2.6,mob()?21:26,10.5];Object.assign(nav,{az:0,el:c=='t'?.62:.5,z:1,tx:f[0],ty:f[1],tz:f[2],W:f[3],H:f[4],d:0});dcF=['',...f]};\n const benchDo=k=>{")
    z("return{cardArt,","return{dcLook,cardArt,")
    z("f=FO[auto?(oq==","f=dcP&&dcF||FO[auto?(oq==")
    q_="+btn('focus','',auto?'對準：自動':'對準：全店')+foldB());pad(st);if(wb3())";z(q_,"+(dcP?'':btn('focus','',auto?'對準：自動':'對準：全店'))+foldB());pad(st);if(wb3())")
    z("put('#go',am?","put('#go',tab=='deco'||lb?'':am?")
    # ---- 模式切換
    z("if(mode=='title'||mode=='hub'){tickStreet(dt);","if(mode=='title'||mode=='hub'){if(!dcP)tickStreet(dt);")
    z("if(D&&(mode=='open'||mode=='closing'))drawActors(dt);","if(D&&(mode=='open'||mode=='closing'||dcP&&mode=='hub'))drawActors(dt);")
    z("tab='rev';drawStreet();hub2();","tab='rev';dcShow();hub2();")
    z("close();drawStreet();toast(use3?","close();mode=='hub'?dcShow():drawStreet();if(mode=='hub')hub2();toast(use3?")
    z("tab(v){tab=v;pr=null;hub2()}","tab(v){const o=tab;tab=v;pr=null;if(o!=v){dcT=null;lb=null;if(o=='deco'||v=='deco')dcShow()}hub2()}")
    z("function openShop(){save();","function openShop(){document.documentElement.classList.remove('dcx');dcP=false;dcT=null;lb=null;save();")
    z("function title(){mode='title';","function title(){document.documentElement.classList.remove('dcx');dcP=false;D=null;mode='title';")
    # ---- 菜單
    z("const has=k=>k=='secret'?","const has=k=>MENU[k].my?!!S.my?.[k]:k=='secret'?")
    z("throw 0;S=o;","throw 0;S=o;if(!S.my||typeof S.my!='object')S.my={};mySync();")
    z(" S=s;newDay();return s};"," S=s;mySync();newDay();return s};")
    z(",rg:{},rq:[],cp:10",",my:{},dc:{o:[]},dco:{},rg:{},rq:[],cp:10")
    z("q=['b','f','d'].map(g);if(q.every(x=>x.length))","q=['b','f','d'].map(g);q[0]=lbW(q[0]);if(q.every(x=>x.length))")
    z("if(b.length)o.push(pick(b));if(f.length&&R()<.6)o.push(pick(f));if(d.length&&R()<.62)","if(b.length)o.push(pick(lbW(b)));const sw_=.13*dB('sweet');if(f.length&&R()<.6+sw_)o.push(pick(f));if(d.length&&R()<.62+sw_)")
    z("b.forEach(k=>{add('bun',nb/b.length);MENU[k].r.forEach(i=>ING[i]&&add(i,nb/b.length))})","{const w=lbW(b);w.forEach(k=>{add('bun',nb/w.length);MENU[k].r.forEach(i=>ING[i]&&add(i,nb/w.length))})}")
    # ---- 評價與好處
    z("let s=5.35+upg('decor')*.18;","let s=5.35+upg('decor')*.18+dL()*.07;")
    z("f('hit',c.hit?2.2:0);","f('hit',c.hit?2.2:0);{const k=lbK1(c),q=k?myQ(k):70;if(q>=78)s+=q>=90?.6:.3;else if(q<62)f('taste',q<45?2.2:.9)}")
    z("D.serve++;qP('serve');","D.serve++;lbSold(c);qP('serve');")
    z("(c.T.tip?.2:.06));","(c.T.tip?.2:.06)*(1+.4*dB('retro')));")
    z("const v=review(s,pick(","const v=review(s,lbTx(c,key)||pick(")
    z(" sold:['想吃的賣完了，只好換別的。'],"," sold:['想吃的賣完了，只好換別的。'],\n taste:['味道有點奇怪，不確定是不是故意的。'],")
    z("*(rgP('wei')?1.08:1)","*(rgP('wei')?1.08:1)*(1+.03*dL()+.07*dB('nature'))",2)
    z("(S.war?.8:1)*(cOn()?1.12:1))","(S.war?.8:1)*(cOn()?1.12:1)*(1+.06*dB('star')))")
    z("+upg('decor')*2+upg('sign')*4","+upg('decor')*2+dL()*1.5+upg('sign')*4")
    z("if(rgP('mi'))S.buzz+=2.5;","if(rgP('mi'))S.buzz+=2.5;S.buzz+=mySg().length*1.2;")
    z("decor:{n:'店面裝潢',d:'客人心情更好，評價加分'","decor:{n:'燈飾與佈置',d:'客人心情更好，評價加分'")
    # ---- 頁面與操作
    z("menu:'菜單定價',staff:","menu:'菜單定價',lab:'自創漢堡',deco:'裝潢',staff:")
    z("const PG={card:pgCard,","const PG={lab:pgLab,deco:pgDeco,card:pgCard,")
    z("const A={rgp(id)","""const A={lbn(k){lbNew(k);hub2();const m=$('main');m&&(m.scrollTop=0)},lbq(){lb=null;hub2()},lba(k){lbK();if(lb.r.length<7&&lbHas(k)){lb.r.push(k);sfx('pick');lbR()}},lbr(i){lbK();lb.r.splice(+i,1);lbR()},lbu(i){lbK();i=+i;const r=lb.r;[r[i],r[i+1]]=[r[i+1],r[i]];hub2()},lbd(i){lbK();i=+i;const r=lb.r;[r[i],r[i-1]]=[r[i-1],r[i]];hub2()},lbm(){lb.n=lbName();hub2()},lbt(){lbK();if(S.cash<60||!lb.r.length)return;S.cash-=60;if(S.ph=='am')S.spent+=60;const m=RG.filter(g=>rgS(g.k));lb.t={...lbTaste(lb.r),w:m.length?pick(m).n:'路人'};sf.ok();hub2()},lbo(){lbOk()},lbx(k){open(`<h2>把「${MENU[k].n}」下架？</h2><p>配方和銷售紀錄都會刪除，位置會空出來。只想暫時不賣，可以到「菜單定價」停售。</p>${endRow(btn('lby',k,'下架'),btn('x','','留著','pri'))}`)},lby(k){delete S.my[k];mySync();for(const q of S.q||[])if(q.d==k)q.d='classic';close();hub2();save()},
 dcc(k){dcT=null;const o=dcC;dcC=k;if(o=='e'||k=='e')dcShow();else if(dcP)dcShow();hub2()},dcs(i){dcT=null;dcO=+i;dcShow();hub2()},dct(k){const x=dcC=='o'?dO(k):dF(dcC,k),on=dcC=='o'?S.dc?.o?.[dcO]==k:dF(dcC,S.dc?.[dcC])==x;dcT=on?null:{c:dcC,k};if(dcT&&dOwn(dcC,x))return dcBuy();dcShow();hub2()},dcy(){dcBuy()},dcn(){dcT=null;dcShow();hub2()},dcr(){if(S.dc?.o)S.dc.o[dcO]='';dcT=null;dcShow();hub2();save()},rgp(id)""")
    z("reg1:['自己人'","chef1:['研發主廚','推出第一個自創漢堡'],chefs:['天才配方','研發出 S 級的漢堡'],sign:['鎮店之寶','自創漢堡成為招牌'],style:['風格達人','湊齊完整的裝潢風格'],decoM:['整條街最美','氣氛達到最高級'],reg1:['自己人'")
    z(".svw{display:grid;","""dialog .lbp{margin:0 auto}.lbt{display:flex;gap:12px;align-items:center}.lbp{width:104px;flex:none;display:grid;place-items:center}.lbp svg{width:100%}.lbt .lbp.lbp.lbp{width:104px;height:auto}.lbg{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px;font-weight:900;color:#fff;background:#8a7f78;font-size:19px;line-height:1}.lbg.gS{background:#c8281f}.lbg.gA{background:#d98a00}.lbg.gB{background:#2f7d32}.lbg.gD{background:#4a4048}.lbr .lbg{width:48px;height:48px;font-size:30px;flex:none}.lbr{background:#fff;border:2px solid var(--ink);border-radius:10px;padding:10px 12px;margin-top:10px}.lbr ul{margin:4px 0;padding-left:22px}.lbr li::marker{color:var(--ok)}.lbr li.bad::marker{color:var(--red)}p.bad{color:var(--red);font-weight:700}
.lbe{display:grid;grid-template-columns:minmax(120px,1fr) minmax(200px,1.5fr);gap:12px;align-items:center;margin-top:8px}.lbv{text-align:center}.lbv .lbp{width:min(100%,190px);margin:auto}.lbl{display:grid;gap:4px}.lbl>i{font-style:normal;font-size:13px;font-weight:700;text-align:center;background:#eab765;border-radius:14px 14px 4px 4px;padding:2px}.lbl>i:last-child{border-radius:4px 4px 10px 10px}.lbl div{display:flex;align-items:center;gap:4px;border:2px solid #2c161333;border-radius:7px;padding:2px 3px 2px 9px;background:#fff}.lbl div b{flex:1;font-size:15px}.lbl button{min-height:34px;width:34px;padding:0;font-size:13px}.lbk{display:grid;grid-template-columns:repeat(auto-fill,minmax(74px,1fr));gap:7px;margin-top:6px}.lbk button{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:4px 2px;font-size:13px;line-height:1.25;min-height:76px}.lbk img,.lbk svg{width:44px;height:44px;object-fit:contain}
.dci{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}.dci div{border:2px solid var(--ink);border-radius:9px;background:#fff;padding:5px 10px;display:grid}.dci span{font-size:13px}.dci b{font-size:18px;line-height:1.25}.dci small{font-size:13px;line-height:1.35}#pg .dct{position:static;margin:0 0 8px;padding:0;background:none;display:grid;grid-template-columns:repeat(6,1fr);gap:5px}#pg .dct button{padding-inline:2px;min-height:42px}.dcg{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:8px;margin-top:8px}.dcg button{display:grid;justify-items:center;gap:2px;padding:7px 3px;line-height:1.25;background:#fff;color:var(--ink);align-content:start}.dcg button b{font-size:14px}.dcg small,.dcp small{font-size:12px;font-weight:500;display:block}.dcg .on{box-shadow:0 0 0 3px var(--ok)}.dcg .tr{box-shadow:0 0 0 3px var(--mus2)}.dcg img,.sw{width:62px;height:62px;border-radius:9px;object-fit:contain}.sw{display:block;border:2px solid var(--ink)}.dcp button{line-height:1.2;padding:4px 9px;min-height:44px}.dcp .on{background:var(--ink);color:#fff}.dcx #stage{position:sticky;top:0;z-index:6}.dcb{position:sticky;bottom:6px;z-index:3;box-shadow:0 4px 14px #0005;display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--mus);border:2px solid var(--ink);border-radius:10px;padding:7px 10px;margin-top:8px}.dcb span{flex:1 1 90px}.dcb button{padding-inline:10px}
.svw{display:grid;""")
    return s
