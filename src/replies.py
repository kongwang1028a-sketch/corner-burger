def apply(s):
    def z(a,k,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,k)
    z("/* ========= 評論 ========= */",open('replies.js').read()+"/* ========= 評論 ========= */")
    z("r.rep='謝謝你的支持，歡迎再來！'","r.rep=rPick('thx',r)")
    z("r.rep='很抱歉讓你失望，我們馬上改進。'","r.rep=rPick('sorry',r)")
    z("r.rep='真的很抱歉，送上一張折價券，請再給我們一次機會。'","r.rep=rPick('gift',r)")
    z("r.rep=pick(['你的評論我裱起來掛廁所了，謝謝指教。','我們的薯條也覺得你很難相處。','收到，下次幫你加一份好心情，不收費。'])","r.rep=rPick('roast',r)")
    return s
