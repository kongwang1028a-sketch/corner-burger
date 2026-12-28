# 第四彈卡包《AI 事務所》：50 種原創機器人（圖和卡名都在 ai/ 裡）
import os
H=os.path.dirname(os.path.abspath(__file__))+'/ai/'
F=lambda n:open(H+n).read()
def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,k)
    z("/* ========= 聖誕造型 ========= */","""/* ========= 第四彈：原創《AI 事務所》 ========= */
SER.push({n:'AI 事務所',e:'BUSY CIRCUITS',s:'AI 機器人',k:'cp4'});CSTN.push(['自信','正確','電量']);
FAC.push(['客服部','#6fcab6'],['創作部','#b09af0'],['研究部','#f0b060'],['生活部','#f298b4'],['機房部','#7a9ae8']);
const aiArt=(()=>{const cache={};let FN='sans-serif';
"""+''.join(F(n) for n in('kit.js','ai0.js','ai_kit.js','ai1.js','ai2.js'))+"""
CARDS.push(...ALL.map((c,i)=>[c.n,15+(i/10|0),c.r,'ai','','','','','','','','',c.t]));
return i=>{if(cache[i])return cache[i];FN=getComputedStyle(document.body).fontFamily||FN;const cv=document.createElement('canvas');cv.width=W;cv.height=H;g=cv.getContext('2d');LN='#4a2a20';ALL[i-150].d();return cache[i]=cv.toDataURL('image/webp',.88)}})();
/* ========= 聖誕造型 ========= */""")
    z("function cardArt(i){if(i>99)","function cardArt(i){if(i>149)return aiArt(i);if(i>99)")
    z("m.src=i>99?petArt(i):","m.src=i>149?aiArt(i):i>99?petArt(i):")
    z("['No.','MG.','FD.']","['No.','MG.','FD.','AI.']")
    z("${['',' mg',' pt'][cSer(i)]}","${['',' mg',' pt',' ai'][cSer(i)]}")
    z("[2,'可愛動物']]","[2,'可愛動物'],[3,'AI 機器人']]")
    z("S.cp2??=10;","if(S.cp4==null){S.cp4=10;setTimeout(()=>toast('新卡包《AI 事務所》到貨！先送你 10 包，在「聯名卡」裡。','good'),1500)}S.cp2??=10;")
    z("cp3:10,cser:9,","cp3:10,cp4:10,cser:9,")
    z("第${'一二三'[k]}彈","第${'一二三四'[k]}彈")
    # 店裡與街上的宣傳
    z("S.cser==9?[[1,-4.95],[56,-2.75],[100,-.55]]:","S.cser==9?[[56,-4.95],[100,-2.75],[150,-.55]]:S.cser==3?[[150,-4.95],[170,-2.75],[180,-.55]]:")
    z("[0,50,100][S.cser]??100","[0,50,100,150][S.cser]??150")
    z("'聯名卡 三系列'","'聯名卡 四系列'")
    z("[0,56,106][S.cser]??100","[0,56,106,160][S.cser]??150");z("[7,50,112][S.cser]??50","[7,50,112,173][S.cser]??100")
    # 卡牌店
    z("[10,50,110,150,210,250].map(n=>","[10,50,110,150,210,250,310,350].map(n=>")
    z("'機兵、魔法少女、毛毛球，三組我這裡最齊。',","'機兵、魔法少女、毛毛球、AI 事務所，四組我這裡最齊。','《AI 事務所》我抽到三張「道歉大師」，牠們一直互相道歉。',")
    z("['petall',2]]","['petall',2],['aiall',3]]")
    z("chef1:['研發主廚'","aiall:['事務所所長','《AI 事務所》50 種全部收齊，獎金 $5,000'],chef1:['研發主廚'")
    # 任務、常客、挑戰獎勵
    z("cDraw(2,ri(0,2))","cDraw(2,ri(0,3))")
    z("和 6 包聯名卡。`","和 8 包聯名卡。`");z("拿到 6 包聯名卡！'","拿到 8 包聯名卡！'");z("[[6,'6 包聯名卡']","[[6,'8 包聯名卡']")
    i=s.index("j:'廣告公司上班族'");k=s.index('cs:1',i);assert k-i<40;s=s[:k]+'cs:3'+s[k+4:]
    # 樣式
    z(".svw.svw{grid-template-columns:repeat(3,1fr)}",".svw.svw{grid-template-columns:repeat(4,1fr)}.svw .s3{background:linear-gradient(150deg,#1f7a8a,#5a6ad8)}@media(max-width:640px){.svw.svw{grid-template-columns:1fr 1fr}}.cd.ai .ca{border-radius:4px 14px 4px 14px}.cd.ai.r0{--rc:#5a7f92!important}.pack.p3{background:linear-gradient(160deg,#1f8a94,#7fe0d0 45%,#5a6ad8)}.pack.p3 b{text-shadow:0 2px 0 #174a6a}\n")
    return s
