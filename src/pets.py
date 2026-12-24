# 第三彈卡包《毛毛球日和》：50 種可愛動物
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    z("const cSer=i=>i>49?1:0,cPk=()=>S.cp+S.cp2,","const cSer=i=>i/50|0,cPk=()=>SER.reduce((t,q)=>t+S[q.k],0),")
    z("/* ========= 聖誕造型 ========= */",open('pets_data.js').read()+open('pet_art.js').read()+"\n/* ========= 聖誕造型 ========= */")
    z("function cardArt(i){if(i>49)return mgArt(i);","function cardArt(i){if(i>99)return petArt(i);if(i>49)return mgArt(i);")
    z("m.src=i>49?mgArt(i):","m.src=i>99?petArt(i):i>49?mgArt(i):")
    z("(i>49?'MG.':'No.')","['No.','MG.','FD.'][cSer(i)]")
    z("${i>49?' mg':''}","${['',' mg',' pt'][cSer(i)]}")
    # 套餐要送哪一組：9 是混送（舊存檔的 2 在讀檔時轉換）
    z("[0,1].filter(s=>(S.cser==2||S.cser==s)&&S[SER[s].k]>0)","SER.map((q,s)=>s).filter(s=>(S.cser==9||S.cser==s)&&S[SER[s].k]>0)")
    z("[[2,'混送'],[0,'機兵'],[1,'魔法少女']]","[[9,'混送'],[0,'機兵'],[1,'魔法少女'],[2,'可愛動物']]")
    z("toast(['套餐只送《星燼機兵》。','套餐只送《微光詠唱》。','套餐會隨機送其中一組。'][k]+","toast((SER[k]?'套餐只送《'+SER[k].n+'》。':'套餐會隨機送其中一組。')+")
    z("S.cp2??=10;S.cser??=2;","S.cp2??=10;S.cser??=9;if(S.cp3==null){S.cp3=10;if(S.cser==2)S.cser=9;setTimeout(()=>toast('新卡包《毛毛球日和》到貨！先送你 10 包，在「聯名卡」裡。','good'),900)}")
    z("cp2:10,cser:2,","cp2:10,cp3:10,cser:9,")
    z("第${'一二'[k]}彈・${q.s}　${cOwn(k)}／50","第${'一二三'[k]}彈・${q.s} <i>${cOwn(k)}／50</i>")
    # 店裡與街上的宣傳
    z("S.cser==2?[[1,-4.95],[56,-2.75],[14,-.55]]:S.cser?","S.cser==9?[[1,-4.95],[56,-2.75],[100,-.55]]:S.cser==2?[[103,-4.95],[106,-2.75],[112,-.55]]:S.cser?")
    z("cPic(sc,S.cser==1?50:0,","cPic(sc,[0,50,100][S.cser]??100,")
    z("S.cser==2?'聯名卡 雙系列'","S.cser==9?'聯名卡 三系列'")
    z("cPic(g,S.cser==1?56:0,","cPic(g,[0,56,106][S.cser]??100,");z("cPic(g,S.cser?50:7,","cPic(g,[7,50,112][S.cser]??50,")
    # 卡牌店
    z("[10,50,110,150].map(n=>","[10,50,110,150,210,250].map(n=>")
    z("SER[n>99?1:0]","SER[n/100|0]",3);z("SER[v>99?1:0]","SER[v/100|0]")
    z("'《星燼機兵》和《微光詠唱》，我這裡最齊。'","'機兵、魔法少女、毛毛球，三組我這裡最齊。','《毛毛球日和》最近賣最好，連大叔都來買。'")
    z("['mgall',1]]","['mgall',1],['petall',2]]")
    z("chef1:['研發主廚'","petall:['毛孩後援會','《毛毛球日和》50 種全部收齊，獎金 $5,000'],chef1:['研發主廚'")
    # 任務、常客
    z("cDraw(2,ri(0,1))","cDraw(2,ri(0,2))")
    z("S.cp+=2;S.cp2+=2;r=`${ta(g)}留下謝禮：${$$(m)} 和 4 包聯名卡。`","for(const q of SER)S[q.k]+=2;r=`${ta(g)}留下謝禮：${$$(m)} 和 6 包聯名卡。`")
    z("S.cp+=3;S.cp2+=2;toast('集滿 6 章，拿到 5 包聯名卡！'","for(const q of SER)S[q.k]+=2;toast('集滿 6 章，拿到 6 包聯名卡！'")
    z("[[6,'5 包聯名卡']","[[6,'6 包聯名卡']")
    for j in ('夜班護理師','清潔隊員'):
        i=s.index("j:'"+j+"'");k=s.index('cs:1',i);assert k-i<40;s=s[:k]+'cs:2'+s[k+4:]
    # 樣式
    z(".cd.mg .ca{",".svw.svw{grid-template-columns:repeat(3,1fr)}.svw .s2{background:linear-gradient(150deg,#d9793f,#e8a94e)}.svw button{min-width:0}@media(max-width:480px){.svw.svw{gap:6px}.svw button{padding:7px 2px}.svw b{font-size:15px;white-space:nowrap}.svw span{font-size:11px;text-align:center}}.svw i{font-style:normal;white-space:nowrap}.cd.pt .ca{border-radius:13px}.cd.pt.r0{--rc:#b9713c!important}.pack.p2{background:linear-gradient(160deg,#e07f45,#f7c873 45%,#ee9a6a)}.pack.p2 b{text-shadow:0 2px 0 #8a4420}\n.cd.mg .ca{")
    return s
