# 人物（試做：連帽外套女生）：沿用 animal_build.py 的雕塑與烘焙流程，輸出 h_mesh.json 與 h_*.png
# 可換色的部位都烤成淺色：皮膚以 SK0 為底、頭髮和布料烤成灰白，遊戲裡再乘上顏色
import sys
SRC=open('animal_build.py').read();i=SRC.index("A={}\n");j=SRC.index("IT=[]\nfor k,a in A.items():");k=SRC.index("SP=2.2\n");exec(SRC[:i])
_one=one
def one(q,P):return q['fn'](P)if'fn'in q else _one(q,P)
_box=box
def box(L):
    R=[q for q in L if'fn'not in q];lo,hi=_box(R)if R else(np.full(3,9.),np.full(3,-9.))
    for q in L:
        if'fn'in q:lo=np.minimum(lo,q['lo']);hi=np.maximum(hi,q['hi'])
    return lo-.03,hi+.03 # 融合處會鼓出來，要留空間
def FN(c,k,cls,fn,lo,hi):return dict(c=c,k=k,m=cls,fn=fn,lo=np.array(lo),hi=np.array(hi),e=2)
def chain(c,k,cls,P,R):return[K(c,k,cls,*P[i],R[i],*P[i+1],R[i+1])for i in range(len(P)-1)]
SK0='#f6cfa8';HY=.25;PI=math.pi;ab=np.abs
# ---------- 頭 ----------
EX,EY=.114,.236
def d_head(p):
    f=p.z>.1;d=np.hypot(p.x-.178,(p.y-.135)*1.3);p.p('#f0846c',sm(.075,.005,d)*f*.5);p.p('#e8937a',sm(.05,.0,np.hypot(p.x,p.y-.172))*f*.4);p.p('#e0a080',sm(.05,-.08,p.y)*(p.z<.2)*.4);p.p('#ee9b85',sm(.045,.015,np.hypot(p.x,(p.y-.045)*1.6))*(p.z>.2)*.2);p.p('#eab898',sm(.092,.07,np.hypot((p.x-EX),(p.y-EY)*.9))*f*.3)
HEAD=[E(SK0,.06,'s',0,.292,-.012,.3,.3,.292),E(SK0,.16,'s',0,.15,.045,.225,.205,.215),*M(E(SK0,.12,'s',.105,.14,.12,.12,.09,.115)),E(SK0,.03,'s',0,.172,.308,.025,.021,.024)]
def face(x,y):
    lo,hi=0.,.5
    for _ in range(40):
        m=(lo+hi)/2;v=sdf(HEAD,np.array([[x,y,m]]))[0]
        if v<0:lo=m
        else:hi=m
    return lo
EP=np.array([EX,EY,face(EX,EY)]);EN=grad(HEAD,EP[None],1e-3)[0];EN=un(EN*np.array([1,.4,1]));EU=un(np.cross([0,1,0],EN));EV=np.cross(EN,EU);EC=EP-EN*.012;EA=np.array([.063,.076,.027])
print('眼睛位置',EC,EN)
def eyeb(P):
    q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],-1)-EC;q=np.stack([q@EU,q@EV,q@EN],-1);k0=np.linalg.norm(q/EA,axis=1);k1=np.linalg.norm(q/EA**2,axis=1);return k0*(k0-1)/np.maximum(k1,1e-5)
def d_eye(p):
    q=np.stack([p.x,p.y,p.z],-1)-EC;X=q@EU+.003;Y=q@EV;r=np.hypot(X/.055,Y/.0715);p.p('#c9bfc0',sm(.02,.07,Y)*.8);p.p('#2a140c',np.clip((1-r)/.05+.5,0,1));p.p('#5c2f17',np.clip((.88-r)/.08+.5,0,1));p.p('#a9693a',np.clip((.84-r)/.1+.5,0,1)*sm(.15,-.6,Y/.067)*.9);a=np.arctan2(Y,X);p.p('#3a1c10',np.clip((.86-r)/.06+.5,0,1)*(.5+.5*np.sin(a*26))*.2)
    p.p('#120807',np.clip((.5-np.hypot(X/.055,Y/.069))/.05+.5,0,1));p.p('#1a0d0a',np.clip((1-r)/.05+.5,0,1)*sm(.1,.75,Y/.067)*.75);p.p('#1e1210',sm(.86,.95,np.hypot(X/EA[0],Y/EA[1]))*sm(-.02,.03,Y+.25*X));p.p('#b98a78',sm(.88,.98,np.hypot(X/EA[0],Y/EA[1]))*sm(.0,-.03,Y)*.7);p.ro=np.full_like(p.ro,.08);s=np.sign(p.X)
    for dx,dy,q_,k_ in((-.014,.027,.0125,1),(.019,-.023,.0065,.7)):
        d=np.hypot(X*s-dx,Y-dy);p.p('#ffffff',np.clip((q_-d)/.003+.5,0,1)*k_)
EYE=[FN('#fbf7f4',.002,'e',eyeb,(-.2,.14,.1),(.2,.33,.33))]
# ---------- 頭髮：一束一束 ----------
CC=np.array([0,.285,-.02]);RR=np.array([.308,.322,.314]);LK=[]
def lock(th,end,r0,r1,off=.0,sw=0,n=12,st=.12,curl=0,tip=.35):
    P=[];R=[];th=math.radians(th)
    for i in range(n+1):
        t=i/n;ph=st+(PI*.5-st)*min(1,t*1.0/ max(.15,end[0])) if end[0]>0 else 0;ph=min(ph,PI*.5*1.0);a=th+sw*t
        if end[1]=='c':ph=st+(end[0]-st)*t;q=CC+RR*(1+off)*np.array([math.sin(ph)*math.sin(a),math.cos(ph),math.sin(ph)*math.cos(a)])
        else:
            q=CC+RR*(1+off)*np.array([math.sin(ph)*math.sin(a),math.cos(ph),math.sin(ph)*math.cos(a)]);u=max(0,t-end[0])/(1-end[0]);d=np.array([math.sin(a),0,math.cos(a)]);q=q+np.array([0,-(CC[1]-end[1])*u,0])+d*(curl*(u**2))*1.0
        P.append(tuple(q));R.append(r0+(r1-r0)*math.sin(min(1,t*1.5)*PI/2)if t<.62 else r1*(1-(1-tip)*((t-.62)/.38)**1.6))
    return P,R
HC0='#cfcac6'
def strand(c,k,cls,P,R): # 一整束當成一個形狀，節與節之間才不會鼓起來
    A_=np.array(P);Q=np.array(R)
    def fn(X):
        d=None
        for i in range(len(A_)-1):
            b_=A_[i+1]-A_[i];h=np.clip((X-A_[i])@b_/(b_@b_),0,1);e=np.linalg.norm(X-A_[i]-h[:,None]*b_,axis=1)-(Q[i]+(Q[i+1]-Q[i])*h);d=e if d is None else np.minimum(d,e)
        return d
    return[FN(c,k,cls,fn,(A_-Q[:,None]).min(0),(A_+Q[:,None]).max(0))]
def addl(*a,**k_):
    P,R=lock(*a,**k_);LK.append((np.array(P),np.array(R)));return strand(HC0,.011,'f',P,R)
rr=np.random.default_rng(11);HAIR=[E(HC0,.03,'f',0,.3,-.04,.322,.326,.316),E(HC0,.06,'f',0,.1,-.115,.262,.25,.2)]
for a,e,sw in((-55,1.5,.02),(-43,1.33,.06),(-31,1.24,.12),(-19,1.19,.16),(-7,1.16,.16),(5,1.17,.1),(17,1.2,-.08),(29,1.25,-.12),(42,1.33,-.08),(55,1.5,-.02)):HAIR+=addl(a,(e+rr.uniform(-.03,.03),'c'),.028,.041,.03,sw,tip=.16)# 瀏海
for s in(-1,1):
    HAIR+=addl(s*71,(.48,-.03),.032,.042,.03,s*.03,curl=-.05,tip=.12);HAIR+=addl(s*84,(.45,-.1),.032,.048,.025,0,curl=-.055,tip=.15)
for a in range(98,264,15):HAIR+=addl(a,(.42,-.17+rr.uniform(-.025,.02)),.032,.056,.014+(.012 if a%2 else 0),rr.uniform(-.06,.06),curl=-.045,tip=.2)
SA=np.concatenate([p[:-1]for p,_ in LK]);SB=np.concatenate([p[1:]for p,_ in LK]);SR=np.concatenate([(r[1:]+r[:-1])/2 for _,r in LK]);SI=np.concatenate([np.full(len(r)-1,i)for i,(_,r)in enumerate(LK)])
def hflow(V,N):
    best=np.full(len(V),9.);F_=np.zeros_like(V);I_=np.zeros(len(V),int)
    for a,b_,r,i in zip(SA,SB,SR,SI):
        d=b_-a;h=np.clip((V-a)@d/(d@d),0,1);e=np.linalg.norm(V-a-h[:,None]*d,axis=1)-r;t=e<best;best=np.where(t,e,best);F_[t]=d;I_[t]=i
    F_=un(F_);F_=F_-(F_*N).sum(1,keepdims=True)*N;hflow.id=I_;return un(F_)
def d_hair(p):
    j=vn(np.stack([hflow.id*3.7,hflow.id*1.3,hflow.id*0.],-1),1.);p.c=p.c*(1+j*.1)[:,None];p.p('#8d8783',sm(.12,-.12,p.y)*.3);p.p('#ffffff',sm(.055,.0,ab(p.y-.475-.012*np.sin(np.arctan2(p.X,p.z)*14)))*.38);p.ro=np.full_like(p.ro,.42)
# ---------- 上衣 ----------
W0='#d9d7d4'
def ringP(n,y,rx,rz,z0,dy,r):
    P=[];R=[]
    for i in range(n+1):
        a=(i/n)*2*PI;b_=(1-math.cos(a))/2;P.append((math.sin(a)*rx,y+dy(b_),z0+math.cos(a)*rz));R.append(r(b_))
    return P,R
hoodP,hoodR=ringP(18,1.298,.128,.118,.0,lambda b_:.028*b_-.03*(1-b_)**2,lambda b_:.032+.032*b_)
TOR=[E(W0,.09,'f',0,1.12,.0,.208,.2,.155),E(W0,.1,'f',0,.96,.002,.205,.16,.158),*M(E(W0,.07,'f',.155,1.225,-.005,.092,.082,.088)),K(W0,.05,'f',0,1.2,-.005,.13,0,1.3,-.01,.085),E(W0,.03,'f',0,.885,.0,.22,.05,.17),FN('#bdbab6',.02,'g',lambda P:np.maximum((np.hypot(P[:,0]/.214,P[:,2]/.17)-1)*.17,ab(P[:,1]-.838)-.03)-.008,(-.23,.79,-.19),(.23,.885,.19)),*chain(W0,.03,'f',hoodP,hoodR),E(W0,.05,'f',0,1.2,-.165,.135,.125,.075,-.15),E(W0,.04,'f',0,1.1,-.185,.075,.07,.045)]
def pocket(x,y):# 袋鼠口袋的邊界距離（正＝裡面）
    a=ab(x);return np.minimum(np.minimum(y-.885,1.035-y),np.minimum(.145-a,(.145-a)*.75+(1.035-y)*.62-.028))
def d_tor(p):
    f=p.z>.03;q=pocket(p.x,p.y)*f-9*(~f);p.bump=np.clip(q/.008,0,1)*.006/1;seam=np.exp(-((q-.012)/.0028)**2);p.bump-=seam*.0016;p.p('#8a8784',np.exp(-((q+.001)/.0035)**2)*.75);p.p('#a19e9a',seam*(np.sin((p.X+p.y)*420)>-.2)*.6)
    rib=(p.y<.872);p.bump+=rib*np.sin(np.arctan2(p.X,p.z*1.25)*64)*.0024;p.p('#8f8c88',np.exp(-((p.y-.873)/.004)**2)*.6);p.p('#8f8c88',np.exp(-((p.x-.0)/.004)**2)*(p.z<-.1)*0)
    p.p('#a5a29e',sm(1.3,1.2,p.y)*sm(1.13,1.24,p.y)*(p.z>.1)*(p.x<.09)*.15)
    if True:
        w=sm(1.08,.9,p.y)*sm(.868,.9,p.y);fo=vn(np.stack([p.X*2.2+p.y*1.2,p.y*15+p.X*3*np.sign(p.X),p.z*2.2],-1),1.)+.5*vn(np.stack([p.X*4,p.y*27,p.z*4],-1),1.,4);p.bump+=fo*.0085*w*np.where(q>0,.35,1);ar=sm(.2,.02,np.linalg.norm(np.stack([p.x-.19,p.y-1.13,p.z-.02],-1),axis=1));p.bump+=vn(np.stack([(p.x+p.y)*4,(p.y-p.x)*17,p.z*3],-1),1.,8)*.009*ar
def d_cord(p):p.p('#c9c5bf',(np.sin(p.y*420)>.2)*(p.y>1.075)*.5)
CORD=[]
for s,L_ in((1,.0),(-1,-.02)):CORD+=chain('#f7f4ee',.004,'h',[(s*.045,1.262,.122),(s*.05,1.225,.146),(s*.052,1.15,.163),(s*.05,1.085+L_,.168)],[.0085]*4)+[K('#b9bdc2',.002,'h',s*.05,1.08+L_,.168,.0095,s*.05,1.045+L_,.167,.0085)]
def denim(p,s=1):
    t=vn(np.stack([p.X,p.y,p.z],-1),70.);p.p('#ffffff',(t>.1)*.1)
PEL=[E('#cfd2d6',.05,'g',0,.835,0,.2,.09,.155),*M(K('#cfd2d6',.06,'g',.09,.81,0,.108,.098,.765,0,.108))]
NECK=[K(SK0,.02,'s',0,1.24,-.01,.082,0,1.4,-.012,.07)]
def d_neck(p):p.p('#c98d6c',sm(1.33,1.42,p.y)*.55)
# ---------- 四肢（局部座標，關節在原點） ----------
def folds(p,y0,w,am,fr=20):
    k_=sm(w,0,ab(p.y-y0));fo=vn(np.stack([p.X*5,p.y*fr+p.X*6,p.z*5],-1),1.,3)+.5*vn(np.stack([p.X*9,p.y*fr*1.9,p.z*9],-1),1.,9);p.bump+=fo*am*k_
UP=[K(W0,.05,'f',0,-.0,0,.083,.018,-.12,0,.075),K(W0,.05,'f',.018,-.12,0,.075,.022,-.24,0,.072)]
def d_up(p):folds(p,-.22,.14,.008);folds(p,-.03,.1,.006,14);p.p('#8f8c88',np.exp(-((p.y+.0-p.x*.0-.035)/.004)**2)*0)
FA=[K(W0,.05,'f',0,.01,0,.065,0,-.13,.004,.066),E(W0,.03,'f',0,-.165,.004,.07,.04,.066),K('#bdbab6',.01,'g',0,-.2,.006,.052,0,-.232,.008,.05)]
def d_fa(p):folds(p,-.15,.09,.0085,26);folds(p,.0,.07,.006);p.bump+=(p.y<-.196)*np.sin(np.arctan2(p.X,p.z)*26)*.0022;p.p('#8f8c88',np.exp(-((p.y+.196)/.004)**2)*.5)
def fing(x,l,z,spx):return[K(SK0,.008,'s',x,-.292,z,.0135,x+spx*.4,-.292-l*.55,z+.004,.0128),K(SK0,.008,'s',x+spx*.4,-.292-l*.55,z+.004,.0128,x+spx*.45,-.292-l,z+.012,.0105)]
HAND=[K(SK0,.02,'s',0,-.2,.006,.034,0,-.25,.008,.035),E(SK0,.02,'s',0,-.272,.01,.042,.04,.024),*fing(-.03,.05,.01,-.004),*fing(-.0105,.06,.012,-.001),*fing(.0095,.056,.012,.001),*fing(.029,.044,.009,.004),K(SK0,.014,'s',-.03,-.25,.018,.017,-.047,-.278,.034,.0145),K(SK0,.01,'s',-.047,-.278,.034,.0145,-.045,-.305,.042,.0115)]
def d_hand(p):p.p('#ee9c80',sm(-.32,-.35,p.y)*.35);p.p('#fbe0d0',(p.y<-.334)*(p.z<.02)*.3)
J0='#cfd2d6'
TH=[K(J0,.05,'g',0,.0,0,.092,0,-.2,.004,.087),K(J0,.05,'g',0,-.2,.004,.087,0,-.4,0,.077)]
def d_th(p):denim(p);folds(p,-.36,.12,.007);folds(p,-.03,.12,.007,13);p.p('#f6f7f8',sm(.05,.0,p.x)*sm(.17,.0,ab(p.y+.2))*(p.z>0)*.6);p.p('#8d9198',np.exp(-((p.z+.0)/.0035)**2)*(p.x>.05)*.6)
KN=[K(J0,.05,'g',0,.015,0,.0715,0,-.15,-.004,.072),K(J0,.05,'g',0,-.15,-.004,.07,0,-.265,0,.071),FN('#e9ebee',.008,'g',lambda P:np.maximum(ab(np.hypot(P[:,0],P[:,2]-.002)-.0)-.0815+.0*P[:,1],ab(P[:,1]+.292)-.021)-.0025+0*P[:,1],(-.09,-.32,-.09),(.09,-.265,.09))]
def d_kn(p):denim(p);folds(p,-.24,.1,.0085,24);folds(p,-.02,.08,.006);p.p('#f6f7f8',sm(.05,.0,p.x)*sm(.12,.0,ab(p.y+.02))*(p.z>0)*.6);p.p('#8d9198',np.exp(-((p.z+.0)/.0035)**2)*(p.x>.04)*.6);p.p('#9ba0a6',np.exp(-((p.y+.278)/.003)**2)*.5)
def sole(P):
    x,y,z=P.T;w=.062+.017*sm(-.02,.13,z)-.012*np.exp(-((z-.01)/.05)**2);zc=np.clip(z,-.035,.115);r=np.hypot(x,z-zc);return np.maximum((r-w)*.8,ab(y+.402)-.017)-.004
SHOE=[E('#fbfaf7',.03,'h',0,-.352,.112,.066,.042,.078),K('#fbfaf7',.05,'h',0,-.325,.0,.058,0,-.34,.07,.055),K('#fbfaf7',.03,'h',0,-.29,-.012,.052,0,-.35,-.018,.062),FN('#efece4',.004,'h',sole,(-.095,-.425,-.12),(.095,-.38,.21)),E('#f0eee9',.012,'h',0,-.29,.045,.033,.034,.018,-.7)]+[K('#ffffff',.004,'h',-.034,-.303-.0125*i,.052+.02*i,.0075,.034,-.303-.0125*i,.052+.02*i,.0075)for i in range(4)]
def d_shoe(p):
    up=p.y>-.383;p.p('#b8b4ac',np.exp(-((p.y+.3835)/.003)**2)*.8);p.p('#d8d4cb',(~up)*(np.sin(p.z*260+p.X*0)>.2)*(p.y>-.408)*.6);st=up*(p.x>.035)*np.clip((.011-ab(p.z-.035-(p.y+.345)*.7))/.003+.5,0,1);p.p('#3b4a63',st);p.p('#3b4a63',up*(p.z<-.066)*sm(-.33,-.32,p.y));p.p('#cfcac1',np.exp(-((np.hypot(p.x,p.z-.09)-.062)/.003)**2)*up*(p.z>.1)*.7);p.ro=np.full_like(p.ro,.55);p.p('#6d675f',(p.y<-.417)*.8)
A={};IT=[]
def it(n,L,d,s,sk,tg,sym=1,gr=190):IT.append((n,dict(L=L,d=d,sk=sk,tg=tg,nose=(0,0,0),sym=sym,gr=gr),L,s,1))
it('head',HEAD,d_head,2.25,'skin',1700);it('eye',EYE,d_eye,3.6,'eye',360);it('hair',HAIR,d_hair,1.95,'hair',4200,0,180);it('tor',TOR,d_tor,2.3,'cloth',1300);it('pel',PEL,denim,2.3,'cloth',220)
it('cord',CORD,d_cord,2.6,'eye',150,0,150);it('neck',NECK,d_neck,2.2,'skin',70);it('up',UP,d_up,3,'cloth',240,0,120);it('fa',FA,d_fa,3.2,'cloth',260,0,120);it('hand',HAND,d_hand,5,'skin',300,0,130);it('th',TH,d_th,2.6,'cloth',200,0,120);it('kn',KN,d_kn,2.9,'cloth',280,0,120);it('shoe',SHOE,d_shoe,4.2,'eye',420)
if ONLY:IT=[q for q in IT if q[0]in ONLY]
def detail(a,p,P,N,f,s):
    m=a['sk'];H=np.zeros(len(P))
    if m=='skin':H=fbm(P,70)*.0009;p.c=p.c*(1+p.n1*.018)[:,None];p.ro=np.where(p.ro>.42,.56+p.n2*.05,p.ro)
    if m=='cloth':
        X=P/s;H=p.bump*s;kn_=np.sin(X[:,1]*900+np.sin(X[:,0]*700)*.8)*np.sin(np.arctan2(X[:,0],X[:,2])*150);p.c=p.c*(1+np.clip(p.bump/.012,-1,1)*.13+kn_*.025+p.n1*.03)[:,None];H=H+kn_*.0008;p.ro=np.full_like(p.ro,.86)
    if m=='hair':
        st=sum(vn(P+f*(j*.012),75,2)for j in range(-5,6))/11*2.8;c2=sum(vn(P+f*(j*.03),24,8)for j in range(-4,5))/9*2.2;H=st*.0042+c2*.0022;p.c=p.c*np.clip(1+st*.15+c2*.1,.5,1.5)[:,None];p.ro=np.clip(p.ro+st*.08,.2,.8)
    return H
G=SRC[k:]
def rp(a,b_):
    global G;assert G.count(a)==1,(G.count(a),a);G=G.replace(a,b_)
rp("surf(L,190 if bod else 70)","surf(L,a['gr'])");rp("f=flow(a,V,N,bod);P=V*s;","f=hflow(V,N)if a['sk']=='hair'else flow(a,V,N,bod);P=V*s;p.bump=np.zeros(len(V));")
i_=G.index("    if ske=='fur':\n");j_=G.index("    V2=V+N*(H/s)");G=G[:i_]+"    H=detail(a,p,P,N,f,s)\n"+G[j_:]
rp("if ske=='fur'else 0),0,1)","if ske=='zz'else 0),0,1)");i_=G.index("tg=(1500 if");j_=G.index(";m=o.modifiers.new");G=G[:i_]+"tg=a['tg']"+G[j_:];rp("m.use_symmetry=bool(bod)","m.use_symmetry=bool(a['sym'])")
G=G.replace("f'a_{n}.png'","f'h_{n}.png'").replace("'a_mesh.json'","'h_mesh.json'");rp("cage_extrusion=.035,max_ray_distance=.09","cage_extrusion=.03,max_ray_distance=.08")
rp("o.select_set(False);me=o.data;","o.select_set(False);me=o.data;fillh(me);")
import bmesh
def fillh(me): # 補掉網格上的小破洞
    b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);e=[q for q in b.edges if q.is_boundary];r=bmesh.ops.holes_fill(b,edges=e,sides=0)['faces']if e else[];bmesh.ops.triangulate(b,faces=b.faces);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();print('補洞',len(e),len(r))
exec(G)
