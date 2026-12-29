# 廚房設備與餐具，跟食材用同一套烘焙流程
import sys
_s=open('food_build.py').read();_h,_t=_s.split('IT=[(')[0],_s.split('#--TAIL--\n')[1]
exec(_h);PRE='p_';SP=4.;BUMP=.05;CUT=True;NOB={'basket':(lambda p:1 if p[1]<-.66 else 0,[('pan',(0,.078,0)),('disp',(0,1.03,.08))])}
def rr(w,d,r,ins,k,h):   # 圓角矩形的一圈點
    r=min(r,w/2-.001,d/2-.001);w=max(.002,w-2*ins);d=max(.002,d-2*ins);r=max(.0008,min(r-ins,w/2-.0005,d/2-.0005)) if r-ins>0 else .0008;r=min(r,w/2-.0003,d/2-.0003);nc,ns=(14,34)if h else(2,1);P=[]
    for q,(sx,sy)in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        cx,cy=sx*(w/2-r),sy*(d/2-r)
        for i in range(nc+1):a=(q+i/nc)*PI/2;P.append((cx+math.cos(a)*r,cy+math.sin(a)*r))
        nx=((-1,1),(-1,-1),(1,-1),(1,1))[q];e=(nx[0]*(w/2-r),nx[1]*(d/2-r));a=(q+1)*PI/2;A=P[-1];B=(e[0]+math.cos(a)*r,e[1]+math.sin(a)*r)
        for i in range(1,ns):P.append((A[0]+(B[0]-A[0])*i/ns,A[1]+(B[1]-A[1])*i/ns))
    return[(x*k,y*k)for x,y in P]
def solid(w,d,r,prof,h,x0=0,y0=0,g=None):  # prof: (內縮, 高度[, 縮放]) 由上中心到下中心
    if h:
        q=[]
        for a,b in zip(prof,prof[1:]):
            a=(*a,1)[:3];b=(*b,1)[:3];L=max(abs(a[0]-b[0]),abs(a[1]-b[1]),abs(a[2]-b[2])*max(w,d)/2);n=max(1,min(90,int(L/.012)))
            for i in range(n):q.append(tuple(a[j]+(b[j]-a[j])*i/n for j in range(3)))
        prof=q+[(*prof[-1],1)[:3]]
    V=[];F=[]
    for p in prof:
        p=(*p,1)[:3]
        for x,y in rr(w,d,r,p[0],p[2],h):
            v=(x+x0,y+y0,p[1]);V.append(g(v)if g else v)
    s=len(V)//len(prof)
    for i in range(len(prof)-1):
        for j in range(s):F.append((i*s+(j+1)%s,i*s+j,(i+1)*s+j,(i+1)*s+(j+1)%s))
    return V,F
def bev(b,z0,z1,ins=0,n=0): # 上緣倒角
    return[(ins+b,z1),(ins+b*.3,z1-b*.3),(ins,z1-b)] if not n else[(ins+b*(1-math.sin(PI/2*i/n)),z1-b*(1-math.cos(PI/2*i/n)))for i in range(n+1)]
def tube(A,B,r,sg,r2=None):
    A,B=Vector(A),Vector(B);q=(B-A).to_track_quat('Z','Y');V=[];r2=r2 or r
    for P,k in((A,.001),(A,r),(B,r2),(B,.001)):
        for j in range(sg):a=(j+.5)/sg*2*PI;V.append(tuple(P+q@Vector((math.cos(a)*k,math.sin(a)*k,0))))
    return V,[(i*sg+j,i*sg+(j+1)%sg,(i+1)*sg+(j+1)%sg,(i+1)*sg+j)for i in range(3)for j in range(sg)]
cyl=lambda P,s,g=None:lathe(P,s,lambda r,z,a,t:g(pol(r,z,a))if g else pol(r,z,a))
def curve(P,h,n=8):  # 轉折處加圓
    if not h:return P
    q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        la,lc=math.dist(a,b),math.dist(b,c);e=min(.012,la*.4,lc*.4);u=[b[i]+(a[i]-b[i])*e/max(la,1e-6)for i in(0,1)];v=[b[i]+(c[i]-b[i])*e/max(lc,1e-6)for i in(0,1)]
        for i in range(n+1):t=i/n;q.append(tuple((1-t)**2*u[k]+2*t*(1-t)*b[k]+t*t*v[k]for k in(0,1)))
    q.append(P[-1]);o=[]
    for a,b in zip(q,q[1:]):
        m=max(1,min(60,int(math.dist(a,b)/.012)));o+=[tuple(a[k]+(b[k]-a[k])*i/m for k in(0,1))for i in range(m)]
    return o+[q[-1]]
def steel(p,n,ax=0,lt=0):
    q=(p[0]*.25,p[1]*9,p[2]*9)if ax==0 else(p[0]*9,p[1]*.25,p[2]*9);v=.5+nz(q,5,2)*.35+nz(p,1.3,4)*.3+lt+(.12 if n[2]>.7 else 0);return ramp(v,['#8a9599','#adb7ba','#cdd5d7','#e6ebec']),None,.3+nz(q,7)*.12,1
def wood(p,L,s=1,ax=0,ro=.5):
    x,y=(p[0],p[1])if ax==0 else(p[1],p[0]);g=nz((x*.9*s,y*9*s,p[2]*9),2.2,3);r=math.sin((y*16+nz((x*.7,y*2,0),1.6,8)*7)*s);return ramp(.5+g*.45+r*.14,L),None,ro+g*.1,0
# 煎台 3.0×1.3，鐵板在 .195
def grill(h):
    b=solid(3,1.3,.05,[(.13,.195,.0005),(.13,.195),(.125,.2)if 0 else(.12,.195),(.105,.17),(.085,.17),(.075,.235),(.06,.25),(.012,.25),(0,.238),(0,-.04),(.02,-.04),(.02,-.04,.0005)],h);return b
def cgrill(p,n):
    ins=min(1.5-abs(p[0]),.65-abs(p[1]))
    if ins>.112 and p[2]>.15:
        v=.45+nz(p,2.2,3)*.5+nz((p[0]*5,p[1]*.4,0),4)*.22+nz(p,24)*.15;s=ss(.62,.72,.5+nz((p[0]*7+p[1]*2,p[1]*.5,0),3,9)*.55);return mix(ramp(v,['#17110e','#241c18','#362b25','#4a3c33']),hx('#6d625b'),s*.3),None,.34+nz(p,8)*.25,.75
    if ins>.08 and p[2]<.2:return mix(hx('#3a2a1c'),hx('#6b5030'),.5+nz(p,12)*.5),None,.35,.3
    c,_,r,m=steel(p,n);b=ss(.13,.07,ins)*0+ss(.04,.09,ins)*ss(.2,.5,.5+nz(p,3)*.5)*.35;return mix(c,hx('#9a7a4c'),b),None,r,m
# 炸鍋一格 1.0×1.7
well=lambda h:solid(1,1.7,.07,[(.085,.06,.0005),(.085,.06),(.08,.2),(.07,.235),(.055,.25),(.012,.25),(0,.238),(0,-.04),(.02,-.04),(.02,-.04,.0005)],h)
def cwell(p,n):
    ins=min(.5-abs(p[0]),.85-abs(p[1]))
    if ins>.066:return ramp(.4+p[2]*1.5+nz(p,6)*.3,['#4a3212','#7a5a28','#a08a60']),None,.35,.6
    c,a,r,m=steel(p,n,1);return mix(c,hx('#a8843c'),ss(.035,.066,ins)*.3*(.6+nz(p,9))),a,r,m
# 油面 .84×1.5（單面）
oil=lambda h:solid(.85,1.55,.05,[(.06,.012,.0005),(.06,.012),(.02,.012),(0,.008),(0,-.01),(.01,-.01,.0005)],h,g=(lambda v:(v[0],v[1],v[2]+(nz((v[0],v[1],0),6)*.004 if v[2]>.005 else 0)))if h else None)
def coil(p,n):
    ins=min(.425-abs(p[0]),.775-abs(p[1]));d,e=vor((p[0],p[1],0),30);v=.5+nz(p,2.5,2)*.6;c=ramp(v,['#b06a10','#d4901e','#ecb23c']);f=ss(.07,.0,ins+nz(p,9)*.05);return mix(c,ramp(.4+e,['#e8bc62','#fbe3a2']),f*ss(.05,.3,e)*.9),None,.08+.3*f,0
lid=lambda h:join([solid(1,1.7,.07,[(.16,.25,.0005),(.16,.25),(.14,.262),(.07,.262),(.05,.25),(.012,.25),(0,.238),(0,-.04),(.02,-.04),(.02,-.04,.0005)],h),tube((-.17,.0,.33),(.17,.0,.33),.024,24 if h else 6),tube((-.15,0,.24),(-.15,0,.33),.018,16 if h else 5),tube((.15,0,.24),(.15,0,.33),.018,16 if h else 5)])
clid=lambda p,n:(hx('#23282a'),None,.45,0)if p[2]>.295 else steel(p,n,1)
# 油炸籃 .72×1.0×.24，把手朝 -y（畫面前方）
def basket(h):
    s=10 if h else 4;r=.0095;L=[];w,d=.36,.5;H=.24;nx,ny=7,9
    for i in range(nx):x=-w+2*w*i/(nx-1);L+=[tube((x,-d,.012),(x,d,.012),r,s),tube((x,-d,.012),(x,-d,H),r,s),tube((x,d,.012),(x,d,H),r,s)]
    for i in range(ny):y=-d+2*d*i/(ny-1);L+=[tube((-w,y,.012),(w,y,.012),r,s),tube((-w,y,.012),(-w,y,H),r,s),tube((w,y,.012),(w,y,H),r,s)]
    for z,q in((.09,.7),(.165,.7),(H,1.7)):L+=[tube((-w,-d,z),(w,-d,z),r*q,s),tube((-w,d,z),(w,d,z),r*q,s),tube((-w,-d,z),(-w,d,z),r*q,s),tube((w,-d,z),(w,d,z),r*q,s)]
    L+=[tube((-.05,-d,H),(-.03,-d-.2,H+.06),.014,s),tube((.05,-d,H),(.03,-d-.2,H+.06),.014,s),tube((0,-d-.17,H+.05),(0,-d-.52,H+.14),.036,24 if h else 7,.046)];return join(L)
cbask=lambda p,n:(ramp(.5+nz(p,20),['#1d1a1a','#332e2d']),None,.55,0)if p[1]<-.66 else(ramp(.55+nz(p,9)*.5,['#a89a80','#ccd2d3','#f0f3f3']),None,.25,1)
# 食材盤 .76×.8，盤底 .078
pan=lambda h:solid(.77,.82,.09,[(.09,.078,.0005),(.09,.078),(.07,.084),(.05,.12),(.042,.13),(.01,.13),(0,.122),(.004,.11),(.03,.108),(.06,.0),(.08,-.01),(.08,-.01,.0005)],h)
def cpan(p,n):
    c,a,r,m=steel(p,n,0,.1);ins=min(.385-abs(p[0]),.41-abs(p[1]));return(mix(c,hx('#ffffff'),.35)if ins>.06 else c),a,r+.05,m
cstr=lambda h:cyl(curve([(.0005,.056),(.2,.056),(.215,.075),(.255,.08),(.27,.068),(.27,.0),(.0005,0)],h),160 if h else 20)
# 醬料瓶：瓶身可染色，瓶蓋和標籤另外一件
btl=lambda h:cyl(curve([(.0005,.6),(.12,.6),(.165,.56),(.172,.5),(.158,.46),(.158,.2),(.172,.15),(.172,.03),(.15,.0),(.0005,0)],h),200 if h else 18)
def cbtl(p,n):
    v=.82+nz(p,4)*.12-(.12 if p[2]>.53 else 0)+.1*ss(.4,.9,n[1]*-.6-n[0]*.6);return ramp(v,['#9a9a9a','#d6d6d6','#ffffff']),None,.22,0
def btlc(h):
    L=[cyl(curve([(.0005,.96),(.022,.96),(.03,.9),(.058,.72),(.075,.68),(.15,.675),(.166,.655),(.166,.585),(.15,.58),(.0005,.58)],h),200 if h else 16)];n,m=(60,40)if h else(5,1);V=[];F=[]
    for r in(.1625,.155):
        for i in range(n+1):
            for j in range(m+1):a=-PI/2+(i/n-.5)*1.5;V.append((math.cos(a)*r,math.sin(a)*r,.225+.21*j/m))
    q=(n+1)*(m+1)
    for i in range(n):
        for j in range(m):a=i*(m+1)+j;F+=[(a,a+m+1,a+m+2,a+1),(q+a,q+a+1,q+a+m+2,q+a+m+1)]
    B=[i*(m+1)for i in range(n+1)]+[n*(m+1)+j for j in range(1,m+1)]+[i*(m+1)+m for i in range(n-1,-1,-1)]+[j for j in range(m-1,0,-1)]
    for a,b in zip(B,B[1:]+B[:1]):F.append((a,b,q+b,q+a))
    return join(L+[(V,F)])
def cbtlc(p,n):
    if p[2]<.5:
        x=(math.atan2(p[1],p[0])+PI/2)*.1625;y=p[2]-.33;d=math.hypot(x,y);c=hx('#fff8e6')
        if abs(y)>.088:c=hx('#2c1613')
        elif abs(d-.055)<.008:c=hx('#2c1613')
        elif d<.05 and (abs(y)<.008 or abs(y-.022)<.007 or abs(y+.022)<.007) and abs(x)<.032:c=hx('#2c1613')
        return c,None,.5,0
    rib=ss(.3,.8,math.sin(math.atan2(p[1],p[0])*34))if .59<p[2]<.65 and math.hypot(p[0],p[1])>.15 else 0;return mix(hx('#fdfcf8'),hx('#c9c4ba'),rib*.8+ss(.62,.58,p[2])*.3),None,.35,0
# 熟食木盤 2.5×.85、砧板 1.75×1.45
hold=lambda h:solid(2.5,.87,.05,[(.075,.062,.0005),(.075,.062),(.06,.066),(.045,.105),(.03,.112),(.012,.108),(0,.095),(0,.005),(.01,0),(.01,0,.0005)],h)
chold=lambda p,n:(lambda q:(mix(q[0],hx('#2a130a'),ss(.06,.085,min(1.25-abs(p[0]),.435-abs(p[1])))*ss(.12,.06,min(1.25-abs(p[0]),.435-abs(p[1])))*.5),q[1],q[2],0))(wood(p,['#3a1d10','#6a381f','#8f5230','#a86a40'],1,0,.45))
board=lambda h:solid(1.76,1.46,.11,[(.13,.115,.0005),(.13,.115),(.105,.113),(.095,.1),(.08,.1),(.07,.113),(.05,.116),(.02,.114),(0,.095),(0,.02),(.015,0),(.015,0,.0005)],h)
def cboard(p,n):
    y=p[1]+.73;i=int(y/.2086);q=(p[0]*.9+i*3.7,p[1],p[2]);c,a,r,_=wood(q,['#b9793a','#d79a54','#e8b673','#f3cd92'],1,0,.55);c=mix(c,hx(['#c98645','#f0c68a','#d9a05a','#c07c3c','#edbf80','#d49650','#e6b26c'][i%7]),.38);f=abs(y/.2086-round(y/.2086))*.2086;c=mix(c,hx('#6d3f1a'),ss(.0045,.0015,f)*.75);ins=min(.88-abs(p[0]),.73-abs(p[1]))
    if p[2]<.108 and .07<ins<.105:c=mix(c,hx('#8a5426'),.55)
    k=ss(.67,.7,.5+nz((p[0]*9+p[1]*3,p[1]*.6,0),4,5)*.5)*ss(.75,.4,math.hypot(p[0],p[1]))*(n[2]>.9);return mix(c,hx('#a86e34'),k*.5),a,r,0
# 餐盤 1.06×.74 附墊紙
def tray(h):
    a=solid(1.06,.74,.09,[(.07,.022,.0005),(.07,.022),(.055,.026),(.035,.058),(.022,.064),(.006,.06),(0,.052),(.004,.044),(.04,.006),(.055,0),(.055,0,.0005)],h);b=solid(.8,.52,.012,[(.004,.0285,.0005),(.004,.0285),(0,.0275),(0,.022),(.004,.02,.0005)],h,.01,.0);return join([a,b])
def ctray(p,n):
    if abs(p[0]-.01)<.401 and abs(p[1])<.261 and .0225<p[2]<.04:
        x,y=p[0]+.39,p[1]+.26;e=min(.4-abs(p[0]-.01),.26-abs(p[1]));c=mix(hx('#fffaf0'),hx('#efe4cf'),.5+nz(p,7)*.5)
        if e<.05:c=hx('#d8352a')if(int(x/.025)+int(y/.025))%2 else hx('#fffaf0')
        return c,None,.8,0
    v=.5+nz(p,40)*.35;return ramp(v,['#5c3220','#74422b','#8a5538']),None,.4,0
# 飲料機 .62 寬
def disp(h):
    a=solid(.6,.34,.04,[(.02,1.12,.0005),(.02,1.12),(.005,1.115),(0,1.1),(0,.02),(.01,0),(.01,0,.0005)],h,0,.16);b=solid(.6,.52,.03,[(.05,.05,.0005),(.05,.05),(.04,.05),(.035,.07),(.01,.075),(0,.066),(0,.0),(.01,0,.0005)],h,0,-.18);c=solid(.34,.2,.03,[(.02,1.03,.0005),(.02,1.03),(0,1.01),(0,.82),(.02,.8),(.02,.8,.0005)],h,0,-.08);n=cyl(curve([(.0005,.82),(.05,.82),(.05,.76),(.032,.73),(.032,.68),(.0005,.68)],h),120 if h else 10,lambda p:(p[0],p[1]-.08,p[2]));return join([a,b,c,n])
def cdisp(p,n):
    if p[1]<-.08 and p[2]<.062 and n[2]>.5 and min(.3-abs(p[0]),.26-abs(p[1]+.18))>.038:
        g=ss(.0,.35,abs(math.sin(p[0]*62)))*ss(-.2,.3,1);return mix(hx('#15181a'),hx('#a9b3b6'),g*(ss(.1,.3,abs(math.sin(p[1]*30))))),None,.35,.8
    if p[2]>.66 and p[1]<-.0:
        return ramp(.5+nz(p,9)*.4,['#22282b','#39434a']),None,.35,.2
    return steel(p,n,1)
dface=lambda h:solid(.52,.05,.02,[(.008,1.08,.0005),(.008,1.08),(0,1.07),(0,.14),(.008,.13),(.008,.13,.0005)],h,0,-.02)
def cdface(p,n):
    c=ramp(.9+nz(p,3)*.1,['#d0d0d0','#ffffff']);
    if n[1]<-.5:
        x,y=p[0],p[2]-.45;d=math.hypot(x,y)
        if d<.17:c=mix(c,hx('#ffffff'),.0);c=[v*(.72 if abs(d-.155)<.012 else 1)for v in c]
        dr=math.hypot(x,(y+.03)*1.0)
        if dr<.075 or(y>-.03 and abs(x)<.075*(1-(y+.03)/.15)and y<.12):c=[v*.62 for v in c]
    return c,None,.18,0
dip=lambda h:join([solid(.5,.62,.03,[(.05,.045,.0005),(.05,.045),(.04,.045),(.035,.062),(.01,.066),(0,.058),(0,0),(.01,0,.0005)],h)])
def cdip(p,n):
    if n[2]>.5 and min(.25-abs(p[0]),.31-abs(p[1]))>.038:return mix(hx('#15181a'),hx('#a9b3b6'),ss(0,.35,abs(math.sin(p[0]*62)))*ss(.1,.3,abs(math.sin(p[1]*30)))),None,.35,.8
    return steel(p,n,1)
# 透明杯：杯身可染色（含冰塊），杯蓋吸管另一件；杯底 .01
cup=lambda h:cyl(curve([(.0005,.53),(.165,.53),(.168,.5),(.135,.03),(.125,.01),(.0005,.01)],h),220 if h else 16)
def ccup(p,n):
    a=math.atan2(p[1],p[0]);q=(a*.15*6,p[2]*6.4,0);d,e=vor(q,1,3);ice=ss(.12,.02,e)*.5+ss(.45,.1,d)*.25;up=ss(.2,.42,p[2]);v=.62+ice*up*.7+nz(p,7)*.08+.16*ss(.75,.98,math.cos(a+2.2))+.1*ss(.85,.99,math.cos(a+.9));v-=.12*ss(.1,.02,p[2]);return ramp(v,['#5a5a5a','#c2c2c2','#ffffff']),None,.12,0
def cupl(h):
    return join([cyl(curve([(.0005,.6),(.1,.6),(.15,.575),(.162,.555),(.182,.55),(.184,.525),(.17,.515),(.0005,.515)],h),220 if h else 16),tube((.03,0,.58),(.075,0,.9),.02,20 if h else 7)])
def ccupl(p,n):
    if p[2]>.606:
        return(hx('#d42a20')if math.sin((p[2]*2+math.atan2(p[1],p[0]-.05)*.06)*48)>0 else hx('#fffaf2')),None,.4,0
    r=math.hypot(p[0],p[1]);return mix(hx('#f4f6f6'),hx('#c3cdd0'),ss(.02,.0,abs(r-.12))*.5+ss(.03,.02,math.hypot(p[0]-.03,p[1]))*.8),None,.2,0
def mug(h):
    L=[cyl(curve([(.0005,.45),(.165,.45),(.168,.47),(.185,.475),(.195,.46),(.19,.06),(.17,.02),(.0005,.02)],h),220 if h else 20)];n=40 if h else 8;s=20 if h else 6;P=[(.185+math.sin(PI*i/n)*.13,0,.38-.26*i/n)for i in range(n+1)]
    V=[];F=[]
    for i,p in enumerate(P):
        t=PI*i/n;T=Vector((math.cos(t)*.13*PI,0,-.26)).normalized();u=Vector((0,1,0));w=T.cross(u)
        for j in range(s):a=j/s*2*PI;V.append(tuple(Vector(p)+u*math.cos(a)*.03+w*math.sin(a)*.022))
    F=[(i*s+j,i*s+(j+1)%s,(i+1)*s+(j+1)%s,(i+1)*s+j)for i in range(n)for j in range(s)];L.append((V,F))
    for i in range(5):a=i*1.3;L.append(solid(.085,.085,.022,[(.022,.525,.0005),(.022,.525),(.008,.519),(0,.503),(0,.46),(.02,.445),(.02,.445,.0005)],h,math.cos(a)*(.085 if i else 0),math.sin(a)*(.085 if i else 0)))
    return join(L)
def cmug(p,n):
    r=math.hypot(p[0],p[1]);a=math.atan2(p[1],p[0])
    if r<.17 and p[2]>.44:return(mix(hx('#fff6ee'),hx('#f3d9cc'),.5+nz(p,20)*.6)if p[2]>.462 else ramp(.5+nz(p,14)*.7,['#3a1c0e','#6a3a20','#a06a42'])),None,.5 if p[2]>.462 else .2,0
    c=ramp(.6+nz(p,5)*.3,['#a3180f','#c8281f','#dc3b2c'])
    if r<.205:
        z=p[2];w=.255+.012*math.sin(a*12)
        if abs(z-w)<.045:c=hx('#fff8ee')
        if abs(z-w)<.03 and math.cos(a*12)>.55:c=hx('#2f7d4a')
        if z>.445:c=hx('#fff8ee')
    return c,None,.22,0
bin_=lambda h:cyl(curve([(.0005,.1),(.27,.1),(.33,.44),(.355,.52),(.4,.525),(.415,.5),(.41,.45),(.385,.43),(.31,-.02),(.0005,-.02)],h),240 if h else 24,(lambda p:(p[0]*(1+nz((p[0],p[1],p[2]*.3),9)*.03*(p[2]>.43)),p[1]*(1+nz((p[0],p[1],p[2]*.3),9)*.03*(p[2]>.43)),p[2]+(nz(p,8)*.02 if p[2]>.43 or math.hypot(p[0],p[1])<.33 else 0)))if h else None)
cbin=lambda p,n:(ramp(.45+nz(p,12)*.8,['#0c0f11','#1c2225','#3a4448']),None,.25,0)if p[2]>.43 or(math.hypot(p[0],p[1])<.27+max(0,p[2]-.1)*.18-.004)else(ramp(.5+nz(p,3)*.4+.15*(math.sin(math.atan2(p[1],p[0])*20)>.3),['#38464d','#4d5e66','#66787f']),None,.45,0)
def fbox(h):
    def g(v):
        k=.8+.55*max(0,v[2]);z=v[2];z+=(.09*(4*v[0]*v[0]/.115-.0)*0+(.05 if v[1]>0 else -.04)*ss(.2,.36,z));return(v[0]*k,v[1]*k,z)
    return solid(.34,.2,.02,[(.012,.1,.0005),(.012,.1),(.012,.375),(0,.38),(0,.02),(.004,0),(.004,0,.0005)],h,g=g)
def cfbox(p,n):
    ins=min(.17*(.8+.55*p[2])-abs(p[0]),.1*(.8+.55*p[2])-abs(p[1]))
    if ins>.008:return mix(hx('#f3e2c4'),hx('#c9a878'),.5+nz(p,9)*.5),None,.8,0
    c=hx('#cf2a1f');d=math.hypot(p[0],p[2]-.17)
    if p[1]<0 and d<.075:c=hx('#ffc42b')
    if p[1]<0 and d<.05 and abs(p[2]-.17)<.02 and abs(p[0])<.036:c=hx('#cf2a1f')
    if abs(p[0])>.115:c=hx('#fff4e0')if int(p[2]/.045)%2 else c
    return c,None,.55,0
IT=[('grill',grill,cgrill),('well',well,cwell),('oil',oil,coil),('lid',lid,clid),('basket',basket,cbask),('pan',pan,cpan),('cstr',cstr,lambda p,n:steel(p,n,0,.05)),('btl',btl,cbtl),('btlc',btlc,cbtlc),('hold',hold,chold),('board',board,cboard),('tray',tray,ctray),('disp',disp,cdisp),('dface',dface,cdface),('dip',dip,cdip),('cup',cup,ccup),('cupl',cupl,ccupl),('mug',mug,cmug),('bin',bin_,cbin),('fbox',fbox,cfbox)]
exec(_t)
