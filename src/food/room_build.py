# 店面：桌椅、櫃台、收銀機、飲料機、冰箱、抽油煙機、吊燈、盆栽、窗框…（沿用 prop_build.py 的工具，輸出 r_*）
# 座標：x 右、y 後（遊戲裡是 -z）、z 上。淺灰白的部位在遊戲裡再乘上裝潢的顏色
import sys
_p=open('prop_build.py').read();exec(_p[:_p.index('# 煎台 3.0')]);PRE='r_';SP=4.;BUMP=.03;CUT=False;NOB={}
G=lambda c,ro=.5,mt=0,a=.06,s=6:(lambda k:(lambda p,n:(mix(k,[1,1,1]if nz(p,s)>0 else[0,0,0],abs(nz(p,s))*a),None,ro,mt)))(hx(c))
def bx(w,d,h,x=0,y=0,z=0,r=.03,b=.015):
    m=min(w,d)/2;r=min(r,m-.001);b=min(b,m*.6,h*.45);return lambda H:solid(w,d,r,[(m*.9,z+h,.0005),(m*.9,z+h)]+bev(b,0,z+h,0,6 if H else 2)+[(0,z+b),(b*.3,z+b*.3),(b,z),(b,z,.0005)],H,x,y)
def turn(f,g):return lambda H:(lambda q:([g(v)for v in q[0]],q[1]))(f(H))
face=lambda w,h,t,x,y,z,r=.02,b=.008:turn(bx(w,h,t,0,0,0,r,b),lambda v:(x+v[0],y-v[2],z+v[1])) # 立著、朝前面的板子
def tb(A,B,r,s=8,S=28,r2=None):return lambda H:tube(A,B,r,S if H else s,r2)
def cy(P,s=20,S=160,x=0,y=0,rx=0):
    def f(H):
        q=cyl(curve(P,H),S if H else s);c,t=math.cos(rx),math.sin(rx);return[(v[0]+x,v[1]*c-v[2]*t+y,v[1]*t+v[2]*c)for v in q[0]],q[1]
    return f
disc=lambda r,z0,z1,b=.01,**k:cy([(.0005,z1),(r-b,z1),(r,z1-b),(r,z0+b),(r-b,z0),(.0005,z0)],**k)
mv=lambda f,x,y,z:turn(f,lambda v:(v[0]+x,v[1]+y,v[2]+z))
stl=lambda ax=0,lt=0:(lambda p,n:steel(p,n,ax,lt))
def chrome(p,n):return ramp(.62+nz(p,4)*.2+n[2]*.18,['#9aa2a6','#d3d9db','#ffffff']),None,.14+abs(nz(p,8))*.05,1
WD=['#4a2614','#7d4826','#a5683a','#c98d57']
def wd(L=WD,ax=0,s=1,ro=.5):return lambda p,n:wood(p,L,s,ax,ro)
# ---- 桌椅 ----
def lam(p,n):# 美耐板：很淡的碎點
    d,e=vor(p,38);v=.9+nz(p,3)*.05;c=[v,v,v*.985];return(mix(c,hx('#b9b2a6'),.45)if d<.16 else c),None,.24,0
topR=[(disc(.8,.9,.972,.018,s=36),lam)]
rim=[(cy([(.79,.95),(.845,.95)]+[(.845+(.012 if i%2 else 0),.945-.013*i)for i in range(8)]+[(.835,.848),(.7,.848),(.7,.9)],s=36,S=220),chrome)]
ped=[(cy([(.0005,.885),(.3,.885),(.3,.862),(.085,.82),(.066,.76),(.066,.2),(.09,.13),(.2,.085),(.4,.055),(.43,.035),(.43,.0),(.0005,0)],s=24),chrome)]
def plankT(p,n):
    i=int((p[1]+2)/.29);q=(p[0]+i*3.3,p[1],p[2]);c,a,r,_=wood(q,['#a8713c','#cf9a60','#e2b67c','#efcb96'],1,0,.42);f=abs((p[1]+2)/.29-round((p[1]+2)/.29))*.29;return mix(mix(c,hx(['#c08a50','#e5bd84','#d3a468'][i%3]),.3),hx('#5a3518'),ss(.006,.001,f)*.8*(n[2]>.5)),a,r,0
topS=[(bx(1.47,1.47,.085,0,0,.88,.05,.014),plankT)]+[(bx(1.24,.05,.11,0,s*.58,.77,.01,.006),wd(WD,0))for s in(-1,1)]+[(bx(.05,1.24,.11,s*.58,0,.77,.01,.006),wd(WD,1))for s in(-1,1)]+[((lambda a,b:lambda H:solid(.11,.11,.02,[(.04,.88,.0005),(.04,.88),(0,.87),(.016,.0),(.016,.0,.0005)],H,a,b))(a*.6,b*.6),lambda p,n:wood((p[2],p[0],p[1]),WD,1,0,.5))for a in(-1,1)for b in(-1,1)]
def seatf(H):
    P=curve([(.0005,.575),(.12,.585),(.29,.588),(.345,.57),(.362,.535),(.35,.512),(.37,.5),(.37,.478),(.35,.466),(.352,.445),(.33,.43),(.0005,.43)],H)
    def g(r,z,a,t):
        if z>.55:z-=.03*math.exp(-(r/.05)**2)+(.012*ss(.0,.1,r)*ss(.34,.2,r)*abs(math.cos(a*4))**14 if H else 0)
        return pol(r,z,a)
    return lathe(P,220 if H else 26,g)
def vinyl(p,n):
    r=math.hypot(p[0],p[1]);a=math.atan2(p[1],p[0]);v=.86+nz(p,40)*.05+nz(p,4)*.08;v-=.25*ss(.05,.0,abs(p[2]-.49)*9)*(r>.345)*0;s=abs(math.cos(a*4))**30*(r<.33)*(p[2]>.55);return[v*(1-.35*s)]*3,None,.3+nz(p,30)*.06,0
seat=[(seatf,vinyl),(disc(.022,.552,.572,.008,s=8),lambda p,n:([.75]*3,None,.25,0)),(cy([(.34,.462),(.372,.46),(.376,.45),(.37,.436),(.34,.43)],s=26),chrome)]
post=[(cy([(.0005,.44),(.2,.44),(.2,.425),(.05,.4),(.04,.36),(.04,.1),(.06,.07),(.16,.05),(.285,.035),(.3,.02),(.3,0),(.0005,0)],s=18),chrome),(lambda H:lathe([(.17+math.cos(t/(16 if H else 5)*2*PI)*.014,.2+math.sin(t/(16 if H else 5)*2*PI)*.014)for t in range((16 if H else 5)+1)],120 if H else 16,lambda r,z,a,t:pol(r,z,a)),chrome)]+[(tb((math.cos(a)*.03,math.sin(a)*.03,.2),(math.cos(a)*.165,math.sin(a)*.165,.2),.01,5),chrome)for a in(0,PI*2/3,PI*4/3)]
stoW=[(bx(.66,.66,.06,0,0,.43,.06,.014),wd(['#6a3d20','#94602f','#b98450','#d3a470'],0)),(bx(.58,.58,.075,0,0,.488,.09,.035),lambda p,n:(mix(hx('#6f8f58'),hx('#8cab70'),.5+nz(p,26)*.6+.25*math.sin(p[0]*150)*math.sin(p[1]*150)),None,.9,0))]+[((lambda a,b:tb((a*.25,b*.25,.44),(a*.29,b*.29,0),.036,7,24,.028))(a,b),lambda p,n:wood((p[2],p[0],p[1]),WD,1,0,.5))for a in(-1,1)for b in(-1,1)]+[((lambda s:tb((-.27,s*.27,.18),(.27,s*.27,.18),.02,6))(s),wd())for s in(-1,1)]
def shell_(z0,z1,up):
    def g(r,z,a,t):
        f=1+(.02*math.sin(a*23)+.02*nz((math.cos(a)*9,math.sin(a)*9,z*30),3))*ss(.33,.38,r);return pol(r*f,z,a)
    P=[(.0005,z1),(.2,z1),(.33,z1-.022),(.365,z1-.05),(.37,z0+.03),(.395,z0+.018),(.385,z0),(.0005,z0)]if up else[(.0005,z1),(.385,z1),(.395,z1-.018),(.37,z1-.03),(.365,z0+.04),(.33,z0+.01),(.2,z0),(.0005,z0)]
    return lambda H:lathe(curve(P,H),260 if H else 24,g if H else(lambda r,z,a,t:pol(r,z,a)))
def macc(p,n):r=math.hypot(p[0],p[1]);v=.9+nz(p,30)*.08-(.12*max(0,nz(p,60))if r>.365 else 0);return[v]*3,None,.55,0
maca=[(shell_(.535,.635,1),macc),(shell_(.37,.47,0),macc)]
macr=[(cy([(.0005,.545),(.34,.545),(.352,.52),(.352,.485),(.34,.46),(.0005,.46)],s=24),lambda p,n:(mix(hx('#fff8f0'),hx('#eadccc'),.5+nz(p,24)*.7),None,.6,0))]
mush=[(lambda H:lathe(curve([(.0005,.685),(.14,.67),(.28,.61),(.385,.5),(.415,.415),(.395,.375),(.33,.385),(.12,.41),(.0005,.41)],H),240 if H else 26,lambda r,z,a,t:pol(r,z,a)),None),(cy([(.0005,.42),(.14,.42),(.125,.3),(.14,.14),(.19,.04),(.18,0),(.0005,0)],s=14),lambda p,n:(ramp(.6+nz((p[0]*9,p[1]*9,p[2]),4)*.5,['#cdb893','#efe2c6','#fff8ea']),None,.8,0))]
DT=[(0,.0,.07)]+[(math.cos(i*1.047)*.235,math.sin(i*1.047)*.235,.048+.016*(i%2))for i in range(6)]+[(math.cos(i*.785+.4)*.36,math.sin(i*.785+.4)*.36,.03)for i in range(8)]
def cmush(p,n):
    r=math.hypot(p[0],p[1])
    if n[2]<-.2:return ramp(.5+.3*math.sin(math.atan2(p[1],p[0])*70)+nz(p,9)*.2,['#c9b48e','#f3e6ca']),None,.85,0
    c=ramp(.5+nz(p,4)*.5,['#b3281c','#d0402c','#de5a40'])
    for x,y,q in DT:
        d=math.hypot(p[0]-x,p[1]-y)+nz(p,18)*.006
        if d<q:c=mix(hx('#fff6e6'),hx('#e8d8c0'),ss(q*.5,q,d));break
    return c,None,.32,0
mush[0]=(mush[0][0],cmush)
def torus(R,r,z,sq,wob=0,cut=None):
    def f(H):
        n,m=(200,44)if H else(26,9);V=[];F=[]
        for i in range(n):
            a=i/n*2*PI
            for j in range(m):
                t=j/m*2*PI;q=r*(1+(wob*nz((math.cos(a)*6,math.sin(a)*6,math.cos(t)*2),2)if H else 0));x=R+math.cos(t)*q;V.append((math.cos(a)*x,math.sin(a)*x,z+math.sin(t)*q*sq))
        for i in range(n):
            for j in range(m):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m))
        return V,F
    return f
donu=[(torus(.225,.155,.5,.78,.04),lambda p,n:(ramp(.5+nz(p,7)*.3-.35*ss(.03,.0,abs(p[2]-.5))*0+(.3 if abs(p[2]-.5)<.022 else 0),['#a8642a','#d0924c','#f0c486']),None,.7,0))]
def icg(H):
    V,F=torus(.225,.163,.515,.8)(H);O=[]
    for v in V:
        a=math.atan2(v[1],v[0]);e=.505+.02*math.sin(a*7)+.018*math.sin(a*11+1);r=math.hypot(v[0],v[1]);O.append(v if v[2]>e else(math.cos(a)*(.225+(r-.225)*.93),math.sin(a)*(.225+(r-.225)*.93),max(v[2],e-.02)))
    return O,F
dicn=[(icg,lambda p,n:([.93+nz(p,9)*.05]*3,None,.16,0))]
def spr(H):
    L=[];random.seed(3)
    for i in range(38):
        a=random.random()*6.28;r=.225+random.uniform(-.1,.1);z=.515+.131*math.sqrt(max(0,1-((r-.225)/.163)**2))+.004;b=random.random()*3.14;dx,dy=math.cos(b)*.024,math.sin(b)*.024;L.append(tube((math.cos(a)*r-dx,math.sin(a)*r-dy,z),(math.cos(a)*r+dx,math.sin(a)*r+dy,z),.0085,10 if H else 4))
    return join(L)
import random
dspr=[(spr,lambda p,n:(hx(['#fff6e0','#ffd040','#5ab8e8','#7ad08a','#ff6a6a'][int(abs(math.sin(round(p[0]*16)*12.9+round(p[1]*16)*78.2)*437.5))%5]),None,.35,0))]
# ---- 櫃台 6.5 × .9 × 1.04 ----
def ctp(p,n):
    v=.9+nz(p,2.5)*.06+nz((p[0]*1,p[1],p[2]*1),16)*.025;v*=1-.3*ss(.16,.1,p[2]);return[v]*3,None,.34,0
def mould(x,z,w,h):# 凹版線板：外框與內框
    return[(face(w,h,.022,x,-.45,z,.03,.01),ctp),(face(w-.16,h-.16,.014,x,-.47,z,.02,.007),ctp)]
ctb=[(bx(6.5,.9,.94,0,0,.1,.03,.01),ctp),(bx(6.36,.76,.12,0,.02,0,.02,.005),lambda p,n:([.16+nz(p,8)*.03]*3,None,.6,0))]+[q for x in(-2.2,0,2.2)for q in mould(x,.53,1.98,.7)]
cts=[(face(6.52,.06,.03,0,-.45,.965,.01,.01),lambda p,n:([.95]*3,None,.25,.4)),(face(6.5,.035,.02,0,-.45,.135,.008,.006),lambda p,n:([.9]*3,None,.25,.4))]
def terr(p,n):
    d,e=vor(p,15);d2,_=vor(p,34,4);c=[.93+nz(p,3)*.03]*3;k=math.sin(round(p[0]*9)*3.1+round(p[1]*9)*5.7)
    if d<.27:c=hx(['#c9c0b2','#a89f94','#dccdb4'][int(abs(k)*2.99)])
    elif d2<.2:c=hx('#b9b0a4')
    return c,None,.16+.06*(d<.27),0
ctt=[(bx(6.78,1.12,.13,0,0,1.035,.05,.03),terr)]
# ---- 收銀機（原點在櫃台面） ----
def scr(p,n):
    x=(p[0]+.3)/.6;y=p[2]
    if n[1]>-.4:return hx('#20262a'),None,.4,0
    u,v=(p[0]+.27)/.54,(p[2]-.33)/.36
    if not(0<u<1 and 0<v<1):return hx('#1c2226'),None,.3,0
    c=hx('#eaf6f3')
    if v>.84:c=hx('#c8281f')
    elif u>.66:
        c=hx('#ffffff')
        if v<.18:c=hx('#2f9a4a')
        elif abs((v*9)%1-.5)<.16 and .7<u<.95:c=hx('#8a9a98')
    else:
        a,b=(u/.66*3)%1,(v/.84*3)%1
        if .1<a<.9 and .12<b<.88:c=hx(['#ffc42b','#ff8a5a','#6fc8b8','#f7a8bd','#8ab8e8','#ffdf8a','#b8d878','#e0a0d8','#f0b070'][int(u/.66*3)+3*int(v/.84*3)])
    return c,None,.12,0
tilt=lambda v:(v[0],v[1]*math.cos(.28)+ (v[2]-.3)*math.sin(.28)*1.0,.3+(v[2]-.3)*math.cos(.28)-v[1]*math.sin(.28)*.2)
pos=[(bx(.86,.6,.15,0,.02,0,.03,.012),G('#2b3236',.5)),(face(.78,.1,.012,0,-.28,.075,.01,.004),G('#3a4348',.4)),(tb((-.06,-.295,.075),(.06,-.295,.075),.012,6),chrome),(bx(.2,.16,.2,0,.14,.14,.04,.01),G('#2b3236',.45)),(turn(face(.66,.46,.05,0,-.0,.5,.035,.012),tilt),scr),
 (bx(.3,.26,.16,.6,.08,0,.03,.012),G('#3a4348',.45)),(bx(.17,.012,.17,.6,.02,.14,.004,.003),lambda p,n:(hx('#9a9a94')if abs((p[2]*46)%1-.5)<.2 and abs(p[0]-.6)<.06 else hx('#fffdf6'),None,.8,0)),
 (bx(.17,.27,.05,-.62,-.1,0,.025,.012),G('#20262a',.4)),(bx(.13,.08,.012,-.62,-.03,.045,.008,.003),lambda p,n:(hx('#9ff0c8'),None,.2,0))]+[(bx(.032,.03,.012,-.62+(i%3-1)*.042,-.1-(i//3)*.04,.046,.006,.003),G(['#d8dcdc','#d8dcdc','#d8dcdc','#d8dcdc','#d8dcdc','#d8dcdc','#d8403a','#ffc42b','#3aa85a'][i],.5))for i in range(9)]
# ---- 飲料機 1.15 × 1 × 2.7 ----
def sgn(p,n):
    x,z=p[0],p[2]-2.28;c=ramp(.5+z*1.2+nz(p,2)*.2,['#ff9a4a','#ffd070','#fff0b8']);d=math.hypot(x+.28,z+.02)
    for a,b,r in((-.28,-.03,.15),(-.02,.1,.07),(.12,-.12,.05),(.36,.14,.06),(.3,-.08,.1)):
        e=math.hypot(x-a,z-b)
        if e<r:c=mix(hx('#fffdf4'),c,.25 if e<r*.82 else 0)
    w=z+.12-.05*math.sin(x*9);c=mix(c,hx('#d8402c'),ss(.01,-.01,w)*.9);return c,None,.15,0
def dno(x,c):return[(bx(.17,.2,.17,x,-.24,1.33,.03,.012),G('#f4f6f6',.3)),(face(.13,.11,.01,x,-.34,1.415,.015,.004),G(c,.2)),(cy([(.0005,1.33),(.042,1.33),(.04,1.25),(.026,1.23),(.0005,1.23)],s=10,x=x,y=-.24),chrome),(bx(.06,.02,.12,x,-.3,1.2,.008,.004),G('#22282b',.4))]
soda=[(bx(1.15,.86,.62,0,.06,0,.03,.012),G('#14808a',.3)),(bx(1.15,.5,2.05,0,.24,.6,.03,.012),G('#14808a',.3)),(bx(1.15,.74,1.2,0,.12,1.5,.05,.02),G('#14808a',.28)),(face(1.01,.66,.02,0,-.25,2.28,.03,.008),sgn),(face(1.0,.9,.014,0,.0,1.04,.02,.005),stl(1,.05)),(bx(1.02,.46,.08,0,-.14,.6,.02,.01),lambda p,n:steel(p,n,0)),(bx(.94,.36,.012,0,-.15,.678,.01,.003),lambda p,n:(mix(hx('#15191b'),hx('#aab3b6'),ss(.25,.5,abs(math.sin(p[0]*75)))),None,.35,.8)),(face(.98,.44,.014,0,-.37,.33,.02,.006),G('#0f6a74',.35)),(tb((.38,-.4,.2),(.38,-.4,.46),.014,6),chrome)]+[q for i,c in enumerate(('#5a1f16','#d8761c','#fff1cf'))for q in dno(-.33+i*.33,c)]
# ---- 冰箱 1.5 × 1.4 × 2.6 ----
fridge=[(bx(1.5,1.3,2.5,0,.05,.1,.04,.02),stl(1)),(bx(1.36,1.1,.12,0,.06,0,.02,.01),G('#22282b',.6)),(face(1.46,.2,.02,0,-.6,2.46,.02,.006),G('#2b3236',.35)),(face(.3,.1,.008,-.5,-.62,2.46,.01,.003),lambda p,n:(hx('#7af0d0')if abs(p[2]-2.46)<.03 and abs(math.sin(p[0]*70))>.35 else hx('#0f2a28'),None,.2,0))]+[q for s in(-1,1)for q in((face(.725,2.2,.05,s*.371,-.6,1.24,.03,.014),stl(1,.1)),(tb((s*.06,-.72,.95),(s*.06,-.72,1.75),.022,8),chrome),(tb((s*.06,-.64,1.0),(s*.06,-.72,1.0),.014,6),chrome),(tb((s*.06,-.64,1.7),(s*.06,-.72,1.7),.014,6),chrome))]
# ---- 廚房櫃體 2.9 × 1.6 × 1.04 ----
def knob(x,z):return[(turn(cy([(.0005,.1),(.055,.1),(.062,.085),(.066,.02),(.078,.012),(.078,0),(.0005,0)],s=14),lambda v:(x+v[0],-.8-v[2],z+v[1])),lambda p,n:(hx('#fff6ea')if abs(p[0]-x)<.011 and p[2]>z else hx('#c8281f'),None,.3,0))]
cab=[(bx(2.9,1.56,.94,0,.02,.1,.02,.01),stl(0)),(bx(2.8,1.4,.12,0,.05,0,.01,.005),G('#1e2427',.6)),(face(2.84,.24,.025,0,-.76,.9,.015,.006),stl(0,.15))]+[q for s in(-1,1)for q in((face(1.38,.58,.03,s*.71,-.76,.45,.025,.01),stl(0,.08)),(tb((s*.71-.3,-.835,.67),(s*.71+.3,-.835,.67),.018,7),chrome))]+[q for i in range(4)for q in knob(-1.05+i*.7,.9)]
def paddle(x,c,k):# 掛在牆上的鍋鏟、湯杓、夾子
    L=[(tb((x,-.09,.98),(x,-.09,.56),.014,5),G(c,.5)),(tb((x,-.09,.58),(x,-.09,.44),.01,5),chrome)]
    L+=[(face(.16,.17,.01,x,-.085,.36,.02,.003),stl(1,.2))]if k==0 else[(mv(cy([(.0005,.0),(.06,.02),(.085,.06),(.092,.07),(.085,.072),(.055,.035),(.0005,.02)],s=12),x,-.13,.34),chrome)]if k==1 else[(tb((x-.035,-.09,.44),(x-.05,-.09,.26),.011,5),chrome),(tb((x+.035,-.09,.44),(x+.05,-.09,.26),.011,5),chrome)]
    return L
bspl=[(bx(3.,.07,1.1,0,.04,0,.01,.006),stl(0,.12)),(tb((-1.4,-.07,1.0),(1.4,-.07,1.0),.016,6),chrome)]+[(tb((s*1.38,-.07,1.0),(s*1.38,.02,1.0),.013,5),chrome)for s in(-1,1)]+[q for i in range(6)for q in paddle(-1.1+i*.44,['#22282b','#c8281f','#8a5a32'][i%3],i%3)]
# ---- 抽油煙機 6.7 × 1.9 ----
def hoodG(H):
    def g(v):
        k=max(0,v[2]-.3)/.62;return(v[0]*(1-.05*k),(v[1]-.95)*(1-.42*k)+.95,v[2])
    return solid(6.7,1.9,.03,[(.8,.92,.0005),(.8,.92)]+bev(.02,0,.92,0,5 if H else 1)+[(0,.3),(0,.24),(0,0),(.04,0),(.04,.05),(.1,.16),(.1,.16,.0005)],H,0,.95)if 0 else(lambda q:([g(v)for v in q[0]],q[1]))(solid(6.7,1.9,.03,[(.8,.92,.0005),(.8,.92)]+bev(.02,0,.92,0,5 if H else 1)+[(0,.3),(0,.24),(0,0),(.04,0),(.04,.05),(.1,.16),(.1,.16,.0005)],H,0,.95))
hood=[(hoodG,stl(0,.1)),(face(6.72,.07,.02,0,.0,.2,.01,.008),G('#c8281f',.3)),(face(6.72,.03,.018,0,.0,.03,.01,.006),chrome)]
# ---- 吊燈（原點在燈罩下緣中心） ----
pend=[(cy([(.0005,.46),(.03,.46),(.045,.42),(.09,.4),(.11,.34),(.2,.28),(.34,.16),(.41,.03),(.425,.0),(.415,-.005),(.4,.02),(.33,.145),(.19,.26),(.0005,.3)],s=24),lambda p,n:(([.95,.93,.88],None,.5,0)if(n[0]*p[0]+n[1]*p[1]<0 and p[2]<.3)or p[2]<.004 else([.93+nz(p,5)*.05]*3,None,.14,0)))]
penc=[(tb((0,0,.44),(0,0,1.0),.009,4),G('#22201f',.6)),(disc(.05,.43,.5,.01,s=10),chrome)]
# ---- 盆栽 ----
def ptc(p,n):
    r=math.hypot(p[0],p[1]);
    if p[2]>.56 and r<.335:return ramp(.5+nz(p,26)*.8,['#1c120c','#3a271a','#5a4230']),None,.95,0
    v=.5+nz(p,7)*.35+nz((p[0],p[1],p[2]*9),5)*.2;c=ramp(v,['#a34f2c','#c9683c','#dc8556']);return mix(c,hx('#ead0b8'),ss(.15,.7,nz(p,3.5,8))*.45*ss(.35,.0,p[2])),None,.8,0
pot=[(cy([(.0005,.585),(.33,.58),(.36,.62),(.41,.635),(.425,.61),(.415,.5),(.385,.485),(.3,.02),(.28,0),(.0005,0)],s=22),ptc)]
def leafG(H):# 龜背芋：心形、有裂口；長度沿 +x
    n,m=(150,60)if H else(18,4);V=[];F=[]
    for i in range(n+1):
        u=i/n
        for j in range(-m,m+1):
            w=j/m;s=abs(w);W=.34*math.sin(PI*min(1,u*.86+.14))**.75*(1-.25*u);cu=1-.42*(abs(math.cos(u*PI*4.2))**10)*ss(.35,1,s)*(.12<u<.9)if H else 1;y=w*W*cu;x=u*.86-(.12*s*s*(1-u));z=.05*s-.16*u*u*1.1+.09*s*s*.3+(.006*abs(math.sin((u*8-s*1.6)*PI))if H else 0);V.append((x,y,z))
    k=2*m+1
    for i in range(n):
        for j in range(2*m):F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    return V,F
def cleaf(p,n):
    y=abs(p[1]);v=.5+nz(p,5)*.3-.3*ss(.0,.3,y)*.5;c=ramp(v,['#1f5a24','#357a34','#56994a','#7cb860']);q=abs(((p[0]+y*.55)*10)%1-.5);c=mix(c,hx('#a8d088'),max(ss(.014,.004,y),ss(.08,.02,q)*ss(.3,.05,y)*.6)*.75);return c,None,.3,0
leaf=[(leafG,cleaf)];stem=[(tb((0,0,0),(0,0,1),.018,5,16,.013),lambda p,n:(ramp(.5+nz(p,9)*.5,['#3f7030','#6a9a4c']),None,.5,0))]
# ---- 店內垃圾桶、桌上調味組、窗框、畫框 ----
def tbl_(p,n):
    c=hx('#3c4a50')
    if n[1]<-.6 and abs(p[0])<.24 and .28<p[2]<.5:
        c=hx('#ffc42b');x,z=abs(p[0]),p[2]-.39
        if abs(z)<.05 and x<.17 and abs(math.sin(p[0]*38))>.3:c=hx('#2c1613')
    return c,None,.42,0
tbin=[(bx(.8,.7,.86,0,0,.02,.06,.02),tbl_),(bx(.84,.74,.2,0,0,.86,.07,.05),G('#26313a',.35)),(face(.56,.2,.03,0,-.345,.95,.03,.012),G('#c8281f',.3)),(tb((-.12,-.385,.95),(.12,-.385,.95),.012,5),chrome),(bx(.7,.6,.03,0,0,0,.05,.01),G('#1a2023',.6))]
def nap(p,n):return steel(p,n,1,.2)
def mbt(x,c):return[(mv(cy([(.0005,.2),(.03,.2),(.046,.17),(.046,.012),(.036,0),(.0005,0)],s=10),x,.05,.02),G(c,.25)),(mv(cy([(.0005,.28),(.007,.28),(.014,.23),(.034,.22),(.034,.195),(.0005,.195)],s=8),x,.05,.02),G('#fff6e6',.35))]
cond=[(bx(.36,.24,.022,0,0,0,.03,.008),chrome),(bx(.18,.11,.15,-.07,-.045,.02,.015,.01),nap),(bx(.12,.05,.05,-.07,-.05,.15,.006,.004),lambda p,n:(ramp(.6+.4*math.sin(p[1]*400),['#d8d2c8','#ffffff']),None,.9,0))]+mbt(.08,'#d3261a')+mbt(-.02,'#f0b020')+[(mv(cy([(.0005,.13),(.02,.13),(.027,.1),(.027,0),(.0005,0)],s=8),.13,-.06,.02),lambda p,n:(chrome(p,n)if p[2]>.11 else([.94]*3,None,.2,0)))]
def pnt(p,n):v=.86+nz((p[0]*3,p[1]*3,p[2]*.5),6)*.05+nz((p[0]*.6,p[1]*9,p[2]*9),5)*.03;return[v]*3,None,.4,0
W2,H2=1.48,1.18
wfrm=[(face(2.96,.15,.14,0,0,s*(H2-.06),.012,.02),pnt)for s in(-1,1)]+[(face(.15,2.36,.14,s*(W2-.07),0,0,.012,.02),pnt)for s in(-1,1)]+[(face(.07,2.1,.09,0,0,0,.01,.014),pnt),(face(2.7,.05,.085,0,0,.34,.01,.012),pnt)]
sill=[(bx(3.16,.4,.09,0,-.1,-.045,.03,.025),lambda p,n:([.95+nz(p,4)*.04]*3,None,.35,0)),(bx(2.9,.12,.1,0,.0,-.14,.01,.03),lambda p,n:([.9]*3,None,.4,0))]
pfrm=[(face(1.4,.11,.09,0,0,s*.87,.01,.025),None)for s in(-1,1)]+[(face(.11,1.84,.09,s*.645,0,0,.01,.025),None)for s in(-1,1)];pfrm=[(f,pnt)for f,_ in pfrm]
# 名稱：(零件, 縮放)
RAW=dict(topR=(topR,.9),rim=(rim,.9),ped=(ped,.95),topS=(topS,.95),seat=(seat,1.5),post=(post,1.35),stoW=(stoW,1.3),maca=(maca,1.35),macr=(macr,1.),mush=(mush,1.4),donu=(donu,1.4),dicn=(dicn,1.4),dspr=(dspr,1.2),ctb=(ctb,.45),cts=(cts,.3),ctt=(ctt,.42),pos=(pos,1.5),soda=(soda,.85),fridge=(fridge,.68),cab=(cab,.72),bspl=(bspl,.62),hood=(hood,.32),pend=(pend,1.4),penc=(penc,.5),pot=(pot,1.2),leaf=(leaf,1.3),stem=(stem,.5),tbin=(tbin,.95),cond=(cond,2.4),wfrm=(wfrm,.5),sill=(sill,.4),pfrm=(pfrm,.5))
if len(sys.argv)>2:RAW={k:v for k,v in RAW.items()if k in sys.argv[2].split(',')}
def sc_(f,s):return lambda H:(lambda q:([(v[0]*s,v[1]*s,v[2]*s)for v in q[0]],q[1]))(f(H))
def cc(f,s):return lambda p,n:f((p[0]/s,p[1]/s,p[2]/s),n)
IT=[(n,[(sc_(g,s),cc(c,s))for g,c in L],None)for n,(L,s)in RAW.items()]
a="    x0=((i%4)*SP,(i//4)*SP);o=mk('H_'+n,*fn(1),x0)";i=_t.index(a);j=_t.index("    if n=='bunT':");k=_t.index("    o=mk('L_'+n,*fn(0),x0);fixn(o)")
body=_t[i:j].replace("x0=((i%4)*SP,(i//4)*SP);","").replace("*fn(1)","*g1(1)").replace("cf(","c1(")
T=_t[:i]+"    x0=((i%4)*SP,(i//4)*SP)\n    for g1,c1 in fn:\n"+'\n'.join('    '+l for l in body.split('\n')if l.strip())+"\n    fn0=fn;fn=lambda h:join([g(0)for g,_ in fn0])\n"+_t[k:]
T=T.replace("me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=","me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=")
# 低模的硬邊要分開算法線
T=T.replace("me.attributes.new('it','INT','FACE')","\n    bpy.ops.object.shade_smooth_by_angle(angle=.7)if hasattr(bpy.ops.object,'shade_smooth_by_angle')else None\n    me=o.data;me.attributes.new('it','INT','FACE')",1)
T=T.replace("json.dump(O,open(PRE+'mesh.json','w'))","json.dump(dict(m=O,s={n:RAW[n][1]for n in O}),open(PRE+'mesh.json','w'))")
exec(T)
