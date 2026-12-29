# 用 Blender 做精細食材，再把細節烘焙到輕量模型。輸出 mesh.json 與貼圖 PNG。
import bpy,math,random,time,sys,json
from mathutils import Vector,Quaternion,noise
T0=time.time();PRE='';NOB={};CUT=False;SP=2.;BUMP=.18;R_=int(sys.argv[1]) if len(sys.argv)>1 else 2048;PI=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.preferences.addon_enable(module='cycles');C=bpy.context;sc=C.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU'
_c={}
def hx(h):
    if h not in _c:_c[h]=[(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4)for x in(int(h[i:i+2],16)/255 for i in(1,3,5))]
    return _c[h]
cl=lambda x,a=0,b=1:a if x<a else b if x>b else x
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(cl((x-a)/(b-a)))
mix=lambda a,b,t:[p+(q-p)*t for p,q in zip(a,b)]
def ramp(t,L):
    t=cl(t)*(len(L)-1);i=min(int(t),len(L)-2);return mix(hx(L[i]),hx(L[i+1]),t-i)
nz=lambda p,s,o=0,k=3:noise.fractal(Vector((p[0]*s+o,p[1]*s+o,p[2]*s-o)),1,2,k)
def vor(p,s,o=0):
    d,_=noise.voronoi(Vector((p[0]*s+o,p[1]*s-o,p[2]*s+o)));return d[0],d[1]-d[0]
def lathe(prof,seg,f):   # f(r,z,a,t)->(x,y,z)
    V=[];F=[];n=len(prof)
    for i,(r,z) in enumerate(prof):
        for j in range(seg):V.append(f(r,z,j/seg*2*PI,i/(n-1)))
    for i in range(n-1):
        for j in range(seg):F.append((i*seg+(j+1)%seg,i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg))
    return V,F
def rnd(r,h,e,nf,ns,top=1): # 圓角圓盤的剖面，由上中心到下中心
    P=[(max(.0005,(r-e)*i/nf),h)for i in range(nf)]+[(r-e+math.sin(PI*i/ns)*e,h/2+math.copysign(abs(math.cos(PI*i/ns))**.8,math.cos(PI*i/ns))*h/2)for i in range(ns+1)]+[(max(.0005,(r-e)*(1-i/nf)),0)for i in range(1,nf+1)];return P
pol=lambda r,z,a:(math.cos(a)*r,math.sin(a)*r,z)
def grid(nx,ny,f): # 雙面薄片 f(u,v,side)
    V=[f(i/nx,j/ny,s)for s in(1,-1)for i in range(nx+1)for j in range(ny+1)];q=(nx+1)*(ny+1);F=[];w=ny+1
    for i in range(nx):
        for j in range(ny):a=i*w+j;F+=[(a,a+w,a+w+1,a+1),(q+a,q+a+1,q+a+w+1,q+a+w)]
    B=[j for j in range(w)]+[i*w+ny for i in range(1,nx+1)]+[nx*w+j for j in range(ny-1,-1,-1)]+[i*w for i in range(nx-1,0,-1)]
    for a,b in zip(B,B[1:]+B[:1]):F.append((a,b,q+b,q+a))
    return V,F
def join(L):
    V=[];F=[]
    for v,f in L:n=len(V);V+=v;F+=[tuple(i+n for i in q)for q in f]
    return V,F
CR=['#7f420f','#b56a1b','#dc9a3f','#efc070'];CRr=['#d7b078','#e8cb98','#f3e0b8','#fbf0d6']
def crumbs(p,s,h,amp):
    d,e=vor(p,s);return (ss(.0,.55,e)*.7+nz(p,s*1.6)*.35)*amp if h else 0
# 每種食材：回傳 (V,F) 與上色函式 c(p,n)->(熟,生或None,粗糙度)
def bunT(h):
    m,s=(150,280)if h else(11,30);P=[]
    for i in range(m+1):
        t=PI*i/m;P.append((max(.0005,.54*math.sin(t)**.82),.1+.27*math.cos(t))if t<PI/2 else(max(.0005,.54*math.sin(t)**.42),.1+.1*math.cos(t)))
    return lathe(P,s,lambda r,z,a,t:(lambda p:(p[0]*(1+nz(p,3,7)*.03),p[1]*(1+nz(p,3,7)*.03),z*(1+nz(p,2.6,2)*.05)+(nz(p,30,1)*.0022+(nz(p,60)*.004 if z<.012 else 0) if h else 0)))(pol(r,z,a)))
def cunT(p,n):
    r=math.hypot(p[0],p[1])
    if n[2]<-.6 and p[2]<.02:
        return mix(ramp(.5+nz(p,40)*.7,['#d9a45c','#f1d5a0','#fbeccb']),hx('#b9732c'),ss(.36,.5,r)*.75),None,.8
    t=ss(.05,.34,p[2])*.78+nz(p,4,3)*.16+nz(p,22)*.05;return ramp(t,['#efcf98','#e0a553','#c57a2a','#9d5217']),None,.42
def bunB(h):
    return lathe(rnd(.505,.235,.085,*( (60,60)if h else(3,6))),280 if h else 30,lambda r,z,a,t:(lambda p:(p[0]*(1+nz(p,3,4)*.03),p[1]*(1+nz(p,3,4)*.03),z+((nz(p,55)*.006+nz(p,18)*.004)if h and z>.22 else 0)))(pol(r,z,a)))
def cunB(p,n):
    r=math.hypot(p[0],p[1])
    if n[2]>.55 and p[2]>.2:
        d,e=vor(p,34);return mix(ramp(.55+nz(p,40)*.6-ss(.25,.0,d)*.4,['#d49c52','#f1d5a0','#fcefd0']),hx('#b06a26'),ss(.37,.5,r)*.8),None,.8
    return ramp(.35+ss(.2,.02,p[2])*.35+nz(p,5)*.2,['#ecc88c','#dca254','#c07a2e','#a2601f']),None,.55
def beef(h):
    return lathe(rnd(.515,.155,.075,*((90,60)if h else(4,6))),300 if h else 28,lambda r,z,a,t:(lambda p:(lambda k,d:(p[0]*(1+k),p[1]*(1+k),z+d))(nz(p,5,3)*.06+((nz(p,15,1)*.05+vor(p,19)[1]*.035)if h else 0),(nz(p,12,5)*.016+vor(p,17)[1]*.022*(1 if z>.08 else -1))if h else 0))(pol(r,z,a)))
def ceef(p,n):
    d,e=vor(p,17);v=ss(0,.4,e)*.55+nz(p,24)*.3+.2;f=ss(.52,.62,.5+nz(p,21,9)*.6)
    return ramp(v,['#1d0b06','#43200f','#6e3a20','#8a5230']),mix(ramp(v,['#8f2b26','#bd4a40','#d56a5c','#e2897a']),hx('#f6ddd2'),f*.85),.5-.12*f
def boar(h):
    return lathe(rnd(.5,.165,.08,*((90,60)if h else(4,6))),300 if h else 28,lambda r,z,a,t:(lambda p:(lambda k,d:(p[0]*(1.03+k),p[1]*(.93+k),z+d))(nz(p,3.4,8)*.1+((nz(p,13,1)*.03)if h else 0),((nz(p,10,5)*.014+nz((p[0]*.35,p[1],p[2]),26)*.012-.016*ss(.55,.9,math.sin((p[0]*.94+p[1]*.34)*31))*(1 if z>.08 else 0)))if h else 0))(pol(r,z,a)))
def coar(p,n):
    r=math.hypot(p[0]/1.03,p[1]/.93);g=ss(.45,.9,math.sin((p[0]*.94+p[1]*.34)*31))*ss(.3,.8,abs(n[2]));v=.5+nz((p[0]*.35,p[1],p[2]),20)*.6;f=ss(.43,.49,r+nz(p,6)*.03)
    c=mix(ramp(v,['#5a2a16','#8a4a28','#b06c3e']),hx('#c98d50'),f*.7);return mix(c,hx('#1f0d07'),g*.85),mix(ramp(v,['#7d1f22','#a93a36','#c4564c']),hx('#f4d9cc'),max(f,ss(.6,.75,.5+nz((p[0]*.4,p[1],p[2]),13,4)*.7))),.42
def chicken(h):
    return lathe(rnd(.5,.165,.085,*((100,60)if h else(4,6))),320 if h else 28,lambda r,z,a,t:(lambda p:(lambda k,d:(p[0]*(1.02+k),p[1]*(1.02+k),z+d))(nz(p,3.6,12)*.13+(crumbs(p,13,h,.075)),(nz(p,5,5)*.02+(crumbs(p,13,h,.04)if h else 0))*(1 if z>.08 else -.6)))(pol(r,z,a)))
def crumbC(s,sh=0):
    def c(p,n):
        d,e=vor(p,s);v=ss(0,.5,e)*.6+nz(p,s*1.7)*.35+.22+sh;return ramp(v,CR),ramp(v,CRr),.62
    return c
def fish(h):
    def f(r,z,a,t):
        c,s=abs(math.cos(a)),abs(math.sin(a));n=5.5;k=((c/.86)**n+(s/.66)**n)**(-1/n);p=(math.cos(a)*r*k,math.sin(a)*r*k,z);q=1+nz(p,5,2)*.025+crumbs(p,30,h,.02);return(p[0]*q,p[1]*q,z+crumbs(p,30,h,.014)*(1 if z>.07 else -1))
    return lathe(rnd(.5,.14,.055,*((90,50)if h else(3,5))),320 if h else 36,f)
def bacon(h):
    L=[]
    for q,(x0,ro,sd)in enumerate(((-.165,.05,1),(.17,-.07,5))):
        def f(u,v,s,x0=x0,ro=ro,sd=sd):
            y=(v-.5)*1.05;w=.27*(1+nz((0,y,sd),5)*.12);x=(u-.5)*w+nz((u*.4,y,sd),6)*.025;z=.038+.026*math.sin(y*13+sd+u*1.3)+.012*math.sin(y*29+sd*2)*(u-.5)*2+s*.011+(nz((x,y,sd),30)*.004 if h else 0);return(x0+x*math.cos(ro)-y*math.sin(ro),x*math.sin(ro)+y*math.cos(ro),max(z,.002))
        L.append(grid(*((60,240)if h else(3,20)),f))
    return join(L)
def cacon(p,n):
    x=(p[0]+.165+p[1]*.05)if p[0]<0 else(p[0]-.17-p[1]*.07);k=x/.135+nz((x*2,p[1],0),3.2,1)*.5;b=ss(.1,.5,math.sin(k*4.6+(.5 if p[0]<0 else 2.2)));v=.5+nz((p[0]*2.4,p[1],0),12)*.6
    return mix(ramp(v,['#5c170e','#8f2f1b','#b14c2a']),ramp(v,['#c98247','#e6b377','#f2cf9a']),b),mix(ramp(v,['#b3403f','#cf5f5a','#dd807a']),ramp(v,['#f0cfc2','#f8e2d8','#fff3ec']),b),.33
def cheese(h):
    def f(u,v,s):
        x,y=(u-.5)*.9,(v-.5)*.9;r=math.hypot(x,y);d=max(0,r-.46);return(x*(1-d*.5),y*(1-d*.5),.03+s*.014-d*.42-d*d*1.4+(nz((x,y,0),4)*.004 if h else 0))
    return grid(*((110,110)if h else(9,9)),f)
def leafV(x,y): # 離葉脈多遠（0 在脈上）：主脈由下往上變細，側脈往斜上方長
    w=.05*cl((.62-y)/1.2)+.007;d=max(0,abs(x+.02*math.sin(y*5))-w)/.05;q=(y-abs(x)*.8+(.045 if x>0 else 0))/.19+.18*math.sin(x*9)+.3*noise.noise(Vector((x*5,y*5,3)));e=abs(q%1-.5);k=(.5-e)*.19;return d,max(0,k-.011*cl(1.25-abs(x)*1.9))/.035
def lettuce(h):
    def f(r,z,a,t):
        e=ss(.3,.6,r);w=math.sin(a*8)*.6+math.sin(a*13+2)*.6+(math.sin(a*29+1)*.2+math.sin(a*47)*.1 if h else 0);k=1+math.sin(a*8+1.2)*.05*e+math.sin(a*13+3.1)*.05*e+(math.sin(a*31)*.018*e if h else 0)+math.sin(a*3+1)*.025*e-.1*e*max(0,math.cos((a+PI/2)))**24;x,y=math.cos(a)*r*k,math.sin(a)*r*k*1.02
        b=0
        if h:d,q=leafV(x,y);b=.016*min(ss(0,1,d),ss(0,1,q))+.006*nz((x,y,0),14)-.004
        return(x,y,.036+z+e*w*.088-e*.012+b+(.03*(nz((x,y,0),4,2))*ss(.1,.35,r)))
    n=100 if h else 7;P=[(max(.0005,.6*i/n),.004)for i in range(n+1)]+([(max(.0005,.6*(1-i/n)),-.004)for i in range(n+1)]if h else[]);return lathe(P,480 if h else 78,f) # 輕量版只留一層，兩層太薄會互相戳出來
def cettuce(p,n):
    x,y=p[0],p[1];r=math.hypot(x,y);d,q=leafV(x,y);_,v2=vor((x,y,0),11,5);t=.2+ss(.05,.6,r)*.6+nz(p,8)*.22+ss(.0,.08,p[2]-.03)*.15;c=ramp(t,['#a6d05a','#74b834','#4d9a22','#2f7a17']);c=mix(c,hx('#a9d468'),ss(.1,.02,v2)*.35);c=mix(c,hx('#2c7414'),ss(-.0,-.07,p[2]-.03)*.55);c=mix(c,hx('#b9e070'),ss(.05,.12,p[2]-.03)*.5);c=mix(hx('#b4d86c'),c,ss(.0,.5,q)*.6+.4);return mix(hx('#eef5cf'),c,ss(.0,.5,d)),None,.34
def tomato(h):
    def f(r,z,a,t):
        g=0
        if h and z>.02:
            s=abs((a*5/(2*PI))%1-.5)*2;g=-.007*ss(.075,.1,r)*ss(.2,.18,r)*ss(.95,.7,s)
        return(math.cos(a)*r*(1+.015*math.sin(a*5)),math.sin(a)*r*(1+.015*math.sin(a*5)),z+g)
    return lathe(rnd(.255,.05,.014,*((90,20)if h else(3,3))),260 if h else 26,f)
def comato(p,n):
    r=math.hypot(p[0],p[1]);a=math.atan2(p[1],p[0])%(2*PI);s=abs((a*5/(2*PI))%1-.5)*2;c=ramp(.5+nz(p,22)*.5,['#d8402a','#ea5f42','#f28a68']);g=ss(.07,.09,r)*ss(.205,.185,r)*ss(.93,.72,s);c=mix(c,ramp(.5+nz(p,30)*.5,['#b82a14','#d9581c','#ea8a2a']),g*.9)
    if g>.5:
        d,_=vor((p[0],p[1],0),26,3);c=mix(c,hx('#f7dd9a'),ss(.3,.2,d))
    c=mix(c,hx('#f6b79a'),ss(.05,.02,r)*.8);return mix(c,hx('#b3140d'),ss(.225,.24,r)),None,.2+.1*(1-g)
def pickle(h):return lathe(rnd(.21,.045,.012,*((70,20)if h else(3,3))),260 if h else 26,lambda r,z,a,t:(math.cos(a)*r*(1+.022*math.sin(a*16)*ss(.1,.2,r)),math.sin(a)*r*(1+.022*math.sin(a*16)*ss(.1,.2,r)),z+(nz(pol(r,z,a),30)*.003 if h else 0)))
def cickle(p,n):
    r=math.hypot(p[0],p[1]);a=math.atan2(p[1],p[0]);c=ramp(.5+nz(p,16)*.6,['#a4cc5a','#bfdd7c','#d2e99a']);b=abs(math.sin(a*1.5+.4));c=mix(c,hx('#86b440'),ss(.03,.05,r)*ss(.15,.12,r)*.4*ss(.1,.3,b));k=ss(.55,.9,math.cos(a*15))*ss(.07,.085,r)*ss(.135,.115,r)*ss(.15,.35,b);c=mix(c,hx('#fbf8d6'),k);c=mix(c,hx('#79b03a'),ss(.15,.172,r));return mix(c,hx('#1f5a14'),ss(.172,.186,r)),None,.22
def onion(h):
    L=[]
    for q,(R,w,e)in enumerate(((.3,.034,.02),(.205,.03,-.015),(.118,.027,.01))):
        m,s=(26,220)if h else(6,30-q*6);P=[(R+math.cos(2*PI*i/m)*w,.03+math.sin(2*PI*i/m)*.028)for i in range(m+1)][::-1];L.append(lathe(P,s,lambda r,z,a,t,q=q,e=e:(math.cos(a)*r*(1+.05*math.sin(a*2+q))+e,math.sin(a)*r*(1+.04*math.sin(a*3+q)),z+.006*math.sin(a*3+q*2)+(nz(pol(r,z,a),24)*.002 if h else 0))))
    return join(L)
def cnion(p,n):
    r=math.hypot(p[0],p[1]);o=max(ss(.31,.335,r),ss(.222,.237,r)*ss(.262,.25,r),ss(.133,.146,r)*ss(.17,.16,r));return mix(ramp(.5+nz(p,18)*.5,['#ece0ea','#faf4f8','#ffffff']),hx('#a8548e'),o*.8),None,.22
def egg(h):
    def f(r,z,a,t):
        k=1+.1*math.sin(a*3+.6)+.06*math.sin(a*5+2)+(.02*math.sin(a*17)+.012*math.sin(a*31)if h else .02*math.sin(a*17));x,y=math.cos(a)*r*k,math.sin(a)*r*k
        if z<.012:return(x,y,z)
        d=math.hypot(x-.03,y+.01)/.155;y0=.1*math.sqrt(max(0,1-d*d))if d<1 else 0;return(x,y,z*(.6+.4*ss(1,.6,r/.44))+y0+(.018*ss(1.7,1,d))+((nz((x,y,0),9)*.008+.012*ss(.36,.43,r)*nz((x,y,0),26))if h else 0))
    return lathe(rnd(.44,.045,.022,*((120,20)if h else(9,4))),300 if h else 34,f)
def cgg(p,n):
    d=math.hypot(p[0]-.03,p[1]+.01)/.155;r=math.hypot(p[0],p[1]);c=ramp(.6+nz(p,7)*.4,['#f3ead6','#fffaf0','#ffffff']);c=mix(c,ramp(.5+nz(p,20)*.8,['#8a4a16','#d08c3a','#f0c98a']),ss(.4,.47,r+nz(p,11)*.05)*.85)
    if p[2]>.02:c=mix(ramp(.5+nz(p,5)*.4,['#f08a10','#ffab1e','#ffc23a']),c,ss(.93,1.06,d))
    return c,None,.16 if d<1 else .4
def sauce(h):
    def f(r,z,a,t):
        k=1+.09*math.sin(a*3+1)+.08*math.sin(a*5+4)+.05*math.sin(a*8+2);return(math.cos(a)*r*k,math.sin(a)*r*k,z*(1+(nz(pol(r,0,a),4)*.35 if z>.02 else 0))+(.006*math.sin(r*46+a*2)if h and z>.03 else 0))
    return lathe(rnd(.43,.045,.03,*((80,24)if h else(4,4))),280 if h else 34,f)
def fry(h):
    def f(r,z,a,t):
        c,s=math.cos(a),math.sin(a);n=7;k=(abs(c)**n+abs(s)**n)**(-1/n);p=(c*r*k,(t-.5)*.52,s*r*k);q=nz(p,16)*.006+(nz(p,60)*.003 if h else 0);return(p[0]+c*q,p[1],p[2]+s*q+.042)
    m,s=(160,72)if h else(4,8);P=[(.0005,0)]+[(.04 if .02<i/m<.98 else .034,0)for i in range(m+1)]+[(.0005,0)];n=len(P)
    return lathe(P,s,lambda r,z,a,t:f(r,z,a,cl((t*(n-1)-1)/m)))
def cry(p,n):
    e=ss(.17,.26,abs(p[1]));v=.55+nz(p,20)*.45;return mix(ramp(v,['#e3a038','#f3c55c','#ffdf8c']),hx('#b9701f'),e*.6),ramp(v,['#ead79a','#f5e8b8','#fdf5d6']),.5
def nug(h):
    return lathe([(max(.0005,math.sin(PI*i/(70 if h else 8))),math.cos(PI*i/(70 if h else 8)))for i in range((70 if h else 8)+1)],200 if h else 16,lambda r,z,a,t:(lambda p:(lambda k:(p[0]*k*.155,p[1]*k*.125,.075+p[2]*k*.075))(1+nz(p,1.3,6)*.16+(crumbs(p,4.5,h,.13))))(pol(r,z,a)))
def treeR(a):
    x,y=math.cos(a),math.sin(a);P=[(0,.44),(.17,.2),(.1,.2),(.27,-.03),(.17,-.03),(.36,-.28),(.075,-.28),(.075,-.44),(0,-.44)];P=P+[(-p,q)for p,q in P[-2:0:-1]];b=.05
    for(ax,ay),(bx,by)in zip(P,P[1:]+P[:1]):
        ex,ey=bx-ax,by-ay;d=x*ey-y*ex
        if abs(d)<1e-9:continue
        t=(ax*ey-ay*ex)/d;u=(ax*y-ay*x)/d
        if t>0 and -1e-6<=u<=1+1e-6:b=max(b,t)
    return b
def hashT(h):
    R=[treeR(j/(360 if h else 44)*2*PI)for j in range(360 if h else 44)];n=len(R)
    if h:R=[(R[j-3]+R[j-2]+R[j-1]+R[j]+R[(j+1)%n]+R[(j+2)%n]+R[(j+3)%n])/7 for j in range(n)]
    def f(r,z,a,t):
        p=pol(r*R[int(round(a/(2*PI)*n))%n],z,a);k=1+nz(p,9,3)*.05;c=crumbs(p,26,h,.02);return(p[0]*k*(1+c),p[1]*k*(1+c),z+c*(1 if z>.05 else -1)*.8)
    return lathe(rnd(1,.1,.1,*((80,40)if h else(3,4))),n,f)
IT=[('hash',hashT,crumbC(26,.05)),('bunT',bunT,cunT),('bunB',bunB,cunB),('beef',beef,ceef),('boar',boar,coar),('chicken',chicken,crumbC(13)),('fishf',fish,crumbC(30,.08)),('bacon',bacon,cacon),('cheese',cheese,lambda p,n:(ramp(.55+nz(p,3)*.3-ss(.0,-.09,p[2])*.2,['#ee9c12','#ffb728','#ffc848']),None,.3)),('lettuce',lettuce,cettuce),('tomato',tomato,comato),('pickle',pickle,cickle),('onion',onion,cnion),('egg',egg,cgg),('sauce',sauce,lambda p,n:(ramp(.8+nz(p,6)*.4,['#d8d8d8','#ffffff','#ffffff']),None,.14)),('fry',fry,cry),('nug',nug,lambda p,n:crumbC(28,.06)(p,n))]
def sesame():
    g=PI*(3-5**.5);sr=random.Random(9);V,F=[],[]
    for i in range(78):
        t=.1+i/78*1.12;a=i*g+sr.uniform(-.2,.2);r=.54*math.sin(t)**.82;p=Vector((math.cos(a)*r,math.sin(a)*r,.1+.27*math.cos(t)));k=1+nz((p.x,p.y,p.z),3,7)*.03;p=Vector((p.x*k,p.y*k,p.z*(1+nz((p.x,p.y,p.z),2.6,2)*.05)));n=Vector((p.x/.292,p.y/.292,(p.z-.1)/.073)).normalized();q=n.to_track_quat('Z','Y')@Quaternion((0,0,1),sr.uniform(0,6))
        v,f=lathe([(max(.0005,math.sin(PI*j/10)),math.cos(PI*j/10))for j in range(11)],16,lambda r,z,a,t:pol(r,z,a));o=len(V)
        for x,y,z in v:w=1-.35*(y*.5+.5);u=p+n*.003+q@Vector((x*.0135*w,y*.022,z*.0085));V.append(tuple(u))
        F+=[tuple(j+o for j in q_)for q_ in f]
    return V,F
#--TAIL--
def mk(name,V,F,x0):
    me=bpy.data.meshes.new(name);me.from_pydata([(v[0]+x0[0],v[1]+x0[1],v[2])for v in V],[],F);me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(name,me);C.collection.objects.link(o);return o
def fixn(o):
    bpy.ops.object.select_all(action='DESELECT');C.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00012);bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
HI=[];LO=[];NB=[];tris={}
for i,(n,fn,cf)in enumerate(IT):
    x0=((i%4)*SP,(i//4)*SP);o=mk('H_'+n,*fn(1),x0);fixn(o);me=o.data;N=len(me.vertices);c,r,ro,mt=[],[],[],[]
    for v in me.vertices:
        a,b,k,*g=cf((v.co.x-x0[0],v.co.y-x0[1],v.co.z),v.normal);c+=[*a,1];r+=[*(b or a),1];ro.append(k);mt.append(g[0] if g else 0)
    for nm,d in(('c',c),('cr',r)):me.color_attributes.new(nm,'FLOAT_COLOR','POINT').data.foreach_set('color',d)
    me.attributes.new('ro','FLOAT','POINT').data.foreach_set('value',ro);me.attributes.new('mt','FLOAT','POINT').data.foreach_set('value',mt);HI.append(o)
    if n=='bunT':
        o=mk('H_s',*sesame(),x0);fixn(o);me=o.data;N=len(me.vertices)
        for nm in('c','cr'):me.color_attributes.new(nm,'FLOAT_COLOR','POINT').data.foreach_set('color',[*hx('#f7e6c0'),1]*N)
        me.attributes.new('ro','FLOAT','POINT').data.foreach_set('value',[.45]*N);me.attributes.new('mt','FLOAT','POINT').data.foreach_set('value',[0]*N);HI.append(o)
    o=mk('L_'+n,*fn(0),x0);fixn(o);me=o.data;
    if n=='lettuce'and sum(p.normal.z for p in me.polygons)<0:me.flip_normals()
    me.attributes.new('it','INT','FACE').data.foreach_set('value',[i]*len(me.polygons));
    if CUT and n not in NOB:
        import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<-.6 and f.calc_center_median().z<.02],context='FACES');bm.to_mesh(me);bm.free()
    (NB if n in NOB else LO).append((i,o)if n in NOB else o);tris[n]=sum(len(p.vertices)-2 for p in me.polygons)
def joinO(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    C.view_layer.objects.active=L[0];bpy.ops.object.join();return C.object
hi=joinO(HI);lo=joinO(LO);print('面數',tris,'精細',sum(len(p.vertices)-2 for p in hi.data.polygons),round(time.time()-T0,1),'s',flush=True)
m=bpy.data.materials.new('h');N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];ac=N.new('ShaderNodeAttribute');ac.attribute_name='c';L.new(ac.outputs['Color'],b.inputs['Base Color']);ar=N.new('ShaderNodeAttribute');ar.attribute_name='ro';L.new(ar.outputs['Fac'],b.inputs['Roughness']);hi.data.materials.clear();hi.data.materials.append(m)
tc=N.new('ShaderNodeTexCoord');n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=90;n2.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n2.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=BUMP;bp.inputs['Distance'].default_value=.006;L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
bpy.ops.object.select_all(action='DESELECT');C.view_layer.objects.active=lo;lo.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.2,island_margin=.003);bpy.ops.object.mode_set(mode='OBJECT')
lm=bpy.data.materials.new('l');lo.data.materials.clear();lo.data.materials.append(lm);tn=lm.node_tree.nodes.new('ShaderNodeTexImage');lm.node_tree.nodes.active=tn;sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.5
hi.select_set(True);lo.select_set(True);C.view_layer.objects.active=lo
def bake(n,typ,cs,sp,**k):
    t=time.time();sc.cycles.samples=sp;im=bpy.data.images.new(n,R_,R_);im.colorspace_settings.name=cs;tn.image=im;bpy.ops.object.bake(type=typ,use_selected_to_active=True,cage_extrusion=.03,max_ray_distance=.075,margin=8,**k);im.filepath_raw=f'{PRE}{n}.png';im.file_format='PNG';im.save();print(n,round(time.time()-t,1),'s',flush=True)
bake('col','DIFFUSE','sRGB',2,pass_filter={'COLOR'});
if not PRE:ac.attribute_name='cr';bake('raw','DIFFUSE','sRGB',2,pass_filter={'COLOR'})
bake('nm','NORMAL','Non-Color',2);bake('rg','ROUGHNESS','Non-Color',1);bake('ao','AO','Non-Color',24)
if PRE:ar.attribute_name='mt';bake('mt','ROUGHNESS','Non-Color',1)
me=lo.data;me.calc_loop_triangles();uv=me.uv_layers.active.data;at=me.attributes['it'].data;cn=me.corner_normals;O={n:dict(p=[],n=[],u=[],i=[],x={})for n,_,_ in IT}
for t in me.loop_triangles:
    i=at[t.polygon_index].value;q=O[IT[i][0]];x0=((i%4)*SP,(i//4)*SP)
    for l in t.loops:
        v=me.vertices[me.loops[l].vertex_index].co;n=cn[l].vector;u=uv[l].uv;k=tuple(round(a,4)for a in(v.x-x0[0],v.z,x0[1]-v.y,n.x,n.z,-n.y,u.x,u.y))
        if k not in q['x']:q['x'][k]=len(q['x']);q['p']+=k[:3];q['n']+=k[3:6];q['u']+=k[6:]
        q['i'].append(q['x'][k])
for i,o in NB: # 不佔貼圖：整件借用別的零件上的一點顏色
    q=O[IT[i][0]];me=o.data;me.calc_loop_triangles();cn=me.corner_normals;x0=((i%4)*SP,(i//4)*SP)
    def near(k,P):
        r=O[k];b=min(range(0,len(r['p']),3),key=lambda a:math.dist(r['p'][a:a+3],P)+(0 if r['n'][a+1]>.5 else 9));return r['u'][b//3*2:b//3*2+2]
    ps=[near(*a)for a in NOB[IT[i][0]][1]]
    for t in me.loop_triangles:
        for l in t.loops:
            v=me.vertices[me.loops[l].vertex_index].co;n=cn[l].vector;p=(v.x-x0[0],v.y-x0[1],v.z);u=ps[NOB[IT[i][0]][0](p)];k=tuple(round(a,4)for a in(p[0],p[2],-p[1],n.x,n.z,-n.y,*u))
            if k not in q['x']:q['x'][k]=len(q['x']);q['p']+=k[:3];q['n']+=k[3:6];q['u']+=k[6:]
            q['i'].append(q['x'][k])
for q in O.values():del q['x']
json.dump(O,open(PRE+'mesh.json','w'));print('完成',round(time.time()-T0,1),'s')
