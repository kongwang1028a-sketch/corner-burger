# 動物：先用橢球和膠囊融合出身體，加上毛流／羽毛細節，再烘焙到輕量模型。輸出 a_mesh.json 與 a_*.png
import bpy,math,sys,json,time,numpy as np
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
T0=time.time();R_=int(sys.argv[1])if len(sys.argv)>1 else 2048;ONLY=sys.argv[2].split(',')if len(sys.argv)>2 else None
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.preferences.addon_enable(module='cycles');C=bpy.context;sc=C.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU'
hx=lambda h:np.array([(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4)for x in(int(h[i:i+2],16)/255 for i in(1,3,5))])
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
rg=np.random.default_rng(5);LAT=rg.random((64,64,64)).astype('f4')
def vn(P,s,o=0):return map_coordinates(LAT,(P*s+o+.37).T%64,order=1,mode='grid-wrap')*2-1
def fbm(P,s,o=0,k=3):return sum(vn(P,s*2**i,o+i*7.3)*.5**i for i in range(k))/1.75
un=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6)
# ---- 形狀 ----
def E(c,k,cls,x,y,z,a,b,d,pi=0,ro=0):return dict(c=c,k=k,m=cls,e=1,o=np.array([x,y,z]),r=(a,b,d),t=(math.cos(pi),math.sin(pi),math.cos(ro),math.sin(ro)))
def K(c,k,cls,x,y,z,r,X,Y,Z,R):return dict(c=c,k=k,m=cls,e=0,a=np.array([x,y,z]),b=np.array([X,Y,Z]),r=(r,R))
def M(q): # 左右一對
    p=dict(q)
    if q['e']:p['o']=q['o']*[-1,1,1];t=q['t'];p['t']=(t[0],t[1],t[2],-t[3])
    else:p['a']=q['a']*[-1,1,1];p['b']=q['b']*[-1,1,1]
    return[q,p]
def one(q,P):
    if not q['e']:
        a,b=q['a'],q['b']-q['a'];p=P-a;h=np.clip((p@b)/max(b@b,1e-9),0,1);return np.linalg.norm(p-h[:,None]*b,axis=1)-(q['r'][0]+(q['r'][1]-q['r'][0])*h)
    x,y,z=(P-q['o']).T;cx,sx,cz,sz=q['t'];a=x*cz+y*sz;b=y*cz-x*sz;c=z*cx-b*sx;b=b*cx+z*sx;r=q['r'];k0=np.sqrt((a/r[0])**2+(b/r[1])**2+(c/r[2])**2);k1=np.sqrt((a/r[0]**2)**2+(b/r[1]**2)**2+(c/r[2]**2)**2);return k0*(k0-1)/np.maximum(k1,1e-5)
def sdf(L,P):
    d=None
    for q in L:
        e=one(q,P)
        if d is None:d=e;continue
        h=np.maximum(q['k']-np.abs(d-e),0)/q['k'];d=np.minimum(d,e)-h*h*q['k']*.25
    return d
def box(L):
    lo=np.full(3,9.);hi=-lo
    for q in L:
        for p,r in([(q['o'],max(q['r']))]if q['e']else[(q['a'],q['r'][0]),(q['b'],q['r'][1])]):lo=np.minimum(lo,p-r);hi=np.maximum(hi,p+r)
    return lo,hi
def surf(L,n):
    lo,hi=box(L);s=(hi-lo).max()/n;lo=lo-2.5*s;hi=hi+2.5*s;ax=[np.arange(a,b,s)for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);sh=G.shape[:3];P=G.reshape(-1,3).astype('f4');D=np.concatenate([sdf(L,P[i:i+400000])for i in range(0,len(P),400000)]).reshape(sh);V,F,_,_=marching_cubes(D,0);return V*s+lo,F,s
def grad(L,P,e):return un(np.stack([sdf(L,P+np.eye(3)[i]*e)-sdf(L,P-np.eye(3)[i]*e)for i in range(3)],-1))
# ---- 材質：毛長、粗糙度 ----
CL=dict(l=(.25,.7),f=(1,.8),s=(0,.5),h=(0,.38),e=(0,.06),w=(0,.62),g=(.45,.75))
class Pt:
    def __init__(s,L,P,N,u):
        s.P=P;s.N=N;s.x=np.abs(P[:,0]);s.X=P[:,0];s.y=P[:,1];s.z=P[:,2];D=[one(q,P)for q in L];G=[]
        for hard,uu in((0,u),(1,.0022*u/.014)): # 毛色柔和過渡；眼睛、鼻子、角、蹄邊界要清楚
            W=1e-30;c=0;m=0;dm=np.full(len(P),9.)
            for q,d in zip(L,D):
                if(q['m']in'shel')!=bool(hard):continue
                w=np.exp(-np.maximum(-.02,d-(.0 if q['m']!='e'else .002))/uu)[:,None]+1e-30;W=W+w;c=c+w*hx(q['c']);m=m+w*np.array(CL[q['m']]);dm=np.minimum(dm,d)
            G.append((c/W,m/W,dm))
        t=np.clip((G[0][2]-G[1][2])/(.004*u/.014)+.5,0,1)[:,None];s.c=G[0][0]*(1-t)+G[1][0]*t;s.fur,s.ro=(G[0][1]*(1-t)+G[1][1]*t).T;s.n1=fbm(P,9,3);s.n2=fbm(P,30,9)
    def p(s,h,w):w=np.clip(w,0,1)[:,None];s.c=s.c+(hx(h)-s.c)*w
    def dot(s,h,x,y,z,r,w=.02,j=0,k=1):s.p(h,s.at(x,y,z,r,w,j)*k)
    def at(s,x,y,z,r,w=.02,j=0):
        d=np.linalg.norm(np.stack([s.x-x,s.y-y,s.z-z],-1),axis=1)+j*s.n1;return np.clip((r-d)/w+.5,0,1)
    def bare(s,w):s.fur=s.fur*(1-np.clip(w,0,1))
def eyes(x,y,z,r,c='#2a1812',lid=None,k=.012):
    return M(E(lid or'#3a2a24',k,'l',x,y+r*.1,z-r*.3,r*1.2,r*1.27,r*.95))+M(E(c,.004,'e',x,y,z,r,r*1.12,r*.82))
def shine(p,x,y,z,r):
    for s in(-1,1): # 反光點兩眼同方向
        for dx,dy,q,k in((-.32,.42,.27,1),(.32,-.38,.16,.8)):
            d=np.hypot(p.X-(s*x+dx*r),p.y-(y+dy*r));p.p('#ffffff',np.clip((q*r-d)/(.1*r)+.5,0,1)*(p.ro<.3)*k*(p.z>z))
def paw(c,t,h,w,claw=None,n=3):
    L=[K(c,.05,'f',0,.03,0,w*1.2,0,-h*.5,-.01,w*.86),K(c,.05,'f',0,-h*.5,-.01,w*.86,0,-h+w*.75,0,w*.84),E(t,.05,'f',0,-h+w*.62,w*.35,w*1.02,w*.62,w*1.2)]
    for i in range(n):
        x=(i-(n-1)/2)*w*(.62 if n==3 else .5);L.append(E(t,.018,'f',x,-h+w*.46,w*1.32-abs(x)*.35,w*.36,w*.42,w*.42))
        if claw:L.append(K(claw,.006,'h',x,-h+w*.42,w*1.62-abs(x)*.35,w*.12,x,-h+w*.22,w*2.0-abs(x)*.35,w*.03))
    return L
def hoof(c,t,h,w):
    return[K(c,.06,'f',0,.03,0,w*1.25,0,-h*.42,.01,w*.74),E(c,.04,'f',0,-h*.48,.015,w*.84,w*.9,w*.86),K(c,.04,'f',0,-h*.5,.005,w*.68,0,-h+w*1.1,0,w*.66),*M(K(t,.012,'h',w*.3,-h+w*.9,.01,w*.48,w*.36,-h+w*.36,w*.32,w*.5))]
def claw(c,h,r=.021):
    L=[K(c,.02,'w',0,.02,0,r*1.5,0,-h+.03,0,r)]
    for a,l in((0,.095),(.62,.082),(-.62,.082),(PI_,.05)):
        d=(math.sin(a),math.cos(a));m=(d[0]*l*.7,d[1]*l*.7);L+=[K(c,.014,'w',0,-h+.024,0,r*.95,m[0],-h+.018,m[1],r*.8),K('#5a3d22',.006,'h',m[0]*1.05,-h+.019,m[1]*1.05,r*.6,d[0]*l*1.25,-h+.008,d[1]*l*1.25,r*.12)]
    return L
PI_=math.pi
def fan(c,cls,x,y,z,r,T): # 尾羽
    L=[]
    for X,Y,Z,R in T:L+=(M if X else lambda q:[q])(K(c,.022,cls,x*bool(X),y,z,r,X,Y,Z,R))
    return L
A={}
# --- 農場與野外 ---
def d_hen(p):
    p.p('#e2c9a4',sm(.17,.24,p.x)*sm(.1,-.1,p.z)*sm(.6,.45,p.y)*.55);p.p('#d8b88c',sm(-.24,-.42,p.z)*sm(.5,.8,p.y)*.6);p.p('#f3e0c4',sm(.42,.24,p.y)*.7);p.dot('#f0a090',.095,.735,.32,.03,.03,0,.7);shine(p,.09,.785,.317,.032)
R1='#d8281f'
A['hen']=dict(L=[E('#fff8ec',.1,'w',0,.4,-.04,.245,.235,.31),E('#fff8ec',.12,'w',0,.41,.13,.2,.205,.175),K('#fff8ec',.12,'w',0,.52,.14,.15,0,.71,.2,.1),E('#fff8ec',.05,'w',0,.765,.225,.118,.118,.122),K('#fff8ec',.12,'w',0,.48,-.2,.15,0,.6,-.32,.085),*fan('#f2e2c8','w',.03,.58,-.3,.055,[(0,.9,-.44,.034),(.055,.87,-.45,.032),(.1,.8,-.46,.03),(.12,.72,-.46,.028)]),*M(E('#f6e8d2',.025,'w',.222,.42,-.06,.052,.13,.215,-.3)),*M(E('#ecd8b8',.02,'w',.24,.37,-.17,.035,.075,.15,-.4)),*[E(R1,.018,'s',0,y,z,.022,h,.03,t)for y,z,h,t in((.875,.32,.034,.4),(.905,.275,.046,.15),(.91,.22,.05,-.1),(.89,.165,.044,-.35),(.855,.125,.03,-.6))],*M(E(R1,.014,'s',.022,.655,.335,.025,.052,.024)),*M(E('#f4dcd0',.01,'s',.107,.735,.2,.014,.026,.02)),K('#f2a024',.008,'h',0,.752,.33,.036,0,.728,.425,.008),K('#d0801a',.006,'h',0,.728,.33,.024,0,.717,.39,.008),*eyes(.09,.785,.307,.032,'#1c100c',R1,.008)],d=d_hen,leg=claw('#eb9a2a',.22),at=[[-.09,.02],[.09,.02]],h=.22,sk='feather',nose=(0,.74,.36),fs=(.062,.04))
def d_bird(p):
    p.p('#7c2f14',sm(.3,.2,p.y)*.8);p.p('#f3b548',sm(.62,.72,p.y)*sm(.36,.2,p.z)*(p.fur<.1)*(p.ro>.55)*sm(-.12,0,p.z)*.7);p.p('#174f45',sm(.17,.21,p.x)*sm(-.05,-.14,p.z)*(p.y<.5));p.p('#e8b04a',sm(.18,.21,p.x)*sm(.03,0,np.abs(p.y-.47+p.z*.15))*sm(-.2,-.1,p.z)*(p.z<.12)*.8);shine(p,.08,.845,.327,.025)
T1='#14523f';T2='#1f6c78'
A['bird']=dict(L=[E('#c25f22',.1,'w',0,.42,-.03,.215,.21,.31),E('#8a3a18',.1,'w',0,.42,.15,.175,.185,.155),K('#e8952c',.1,'w',0,.54,.15,.145,0,.75,.22,.088),E('#d8602a',.04,'w',0,.82,.245,.1,.105,.108),K(T1,.08,'w',0,.5,-.22,.12,0,.68,-.36,.07),*fan(T1,'w',.03,.66,-.35,.07,[(0,.98,-.5,.05),(.05,.95,-.52,.046)]),*M(K(T1,.03,'w',.03,.96,-.52,.05,.05,.86,-.72,.036)),*M(K(T1,.03,'w',.05,.86,-.72,.036,.055,.7,-.8,.014)),K(T1,.03,'w',0,.98,-.5,.05,0,.95,-.72,.036),K(T1,.03,'w',0,.95,-.72,.036,0,.8,-.86,.014),*fan(T2,'w',.05,.62,-.34,.07,[(.085,.82,-.54,.046),(.09,.7,-.56,.042),(.07,.58,-.52,.034)]),*M(K(T2,.025,'w',.085,.82,-.54,.046,.1,.68,-.72,.014)),*M(K(T2,.025,'w',.09,.7,-.56,.042,.1,.54,-.68,.012)),*M(E('#8a3f1c',.03,'w',.205,.44,-.05,.05,.128,.215,-.3)),*M(E('#6e2e14',.02,'w',.222,.385,-.17,.032,.07,.15,-.4)),*[E(R1,.016,'s',0,y,z,.02,h,.03,t)for y,z,h,t in((.935,.345,.036,.4),(.985,.295,.056,.15),(.995,.235,.062,-.1),(.96,.175,.05,-.4))],*M(E(R1,.014,'s',.028,.695,.34,.022,.058,.021)),*M(E(R1,.02,'s',.072,.815,.3,.03,.045,.035)),K('#e89a2a',.008,'h',0,.82,.335,.033,0,.79,.43,.008),K('#c07a1a',.006,'h',0,.795,.335,.022,0,.78,.4,.007),*eyes(.08,.845,.32,.025,'#1c100c',R1,.008)],d=d_bird,leg=claw('#d89a3a',.24),at=[[-.085,.02],[.085,.02]],h=.24,sk='feather',nose=(0,.81,.37),fs=(.066,.038),sp=.35)
CP=[(.36,1.02,.12,.27),(-.34,1.05,-.42,.27),(.12,1.24,-.6,.2),(-.4,.75,.3,.17),(.36,.72,-.5,.16)]
def d_cow(p):
    q=p.P
    for a,b,c,r in CP:
        d=np.linalg.norm(q-[a,b,c],axis=1)+p.n1*.11+fbm(q,5,30)*.08;p.p('#241d20',np.clip((r-d)/.025+.5,0,1)*(p.z<.55)*sm(.6,.68,p.y))
    d=np.hypot(p.x-.19,p.y-1.31)+p.n1*.04;p.p('#241d20',np.clip((.115-d)/.02+.5,0,1)*sm(.5,.56,p.z)*(p.fur>.4));p.p('#e8d6c4',sm(.75,.55,p.y)*.4);p.p('#241d20',sm(.7,.66,p.y)*sm(-.77,-.8,p.z))
    p.dot('#6e3a38',.062,1.165,1.085,.03,.014);p.p('#8a4a48',sm(.012,.004,np.abs(p.y-1.085+p.x*.12))*(p.z>.98)*(p.x<.13)*.9);p.bare(p.at(0,1.13,1.0,.17,.04));shine(p,.13,1.29,.85,.056);p.dot('#f0b4aa',.33,1.34,.68,.07,.05,0,.75)
A['cow']=dict(L=[E('#fbf5ea',.16,'f',0,.87,-.08,.355,.34,.58),E('#fbf5ea',.14,'f',0,.9,.28,.3,.34,.27),*M(E('#fbf5ea',.12,'f',.17,.84,.32,.15,.26,.18)),E('#fbf5ea',.14,'f',0,.97,-.44,.31,.27,.26),*M(E('#fbf5ea',.12,'f',.2,.8,-.46,.15,.24,.2)),K('#fbf5ea',.14,'f',0,.98,.4,.22,0,1.2,.62,.16),K('#fbf5ea',.08,'f',0,.78,.5,.09,0,1.04,.66,.07),E('#fbf5ea',.08,'f',0,1.29,.69,.185,.18,.19),E('#fbf5ea',.08,'f',0,1.22,.82,.145,.14,.14),K('#f3b0a6',.05,'s',0,1.15,.92,.128,0,1.135,.98,.12),*M(E('#f3b0a6',.03,'s',.062,1.16,1.045,.05,.045,.045)),*M(E('#2a2226',.03,'f',.29,1.335,.655,.14,.062,.045,0,-.3)),E('#f0b0a4',.05,'s',0,.6,-.3,.17,.11,.17),*[K('#e89a90',.02,'s',x,.53,z,.026,x,.46,z,.018)for x in(-.08,.08)for z in(-.36,-.23)],K('#fbf5ea',.05,'f',0,1.04,-.68,.05,0,.66,-.83,.03),E('#241d20',.03,'f',0,.58,-.84,.055,.12,.055),*M(K('#e6d6b4',.02,'h',.1,1.42,.65,.042,.155,1.52,.65,.03)),*M(K('#cdb68e',.01,'h',.155,1.52,.65,.03,.15,1.6,.67,.008)),E('#fbf5ea',.05,'f',0,1.47,.68,.09,.05,.07),*eyes(.13,1.29,.838,.056,'#120a08','#4a3a3c')],d=d_cow,leg=hoof('#fbf5ea','#3a3032',.6,.1),at=[[-.2,-.44],[.2,-.44],[-.2,.34],[.2,.34]],h=.6,sk='fur',nose=(0,1.15,1.05),am=.45,fl=0)
def d_boar(p):
    ax=p.x;p.p('#2a1a12',sm(.78,.96,p.y+np.maximum(0,-p.z)*.18)*sm(.2,.1,ax)*(p.z<.45)*.9);p.p('#9a7656',sm(.5,.36,p.y)*.6);p.p('#a5825e',sm(.05,0,np.abs(p.y-.5+(p.z-.5)*.3))*sm(.5,.62,p.z)*(p.z<.78)*(ax>.08)*.6);p.p('#3a281e',sm(.0,.5,p.n1)*.4)
    p.dot('#2c1512',.04,.51,.955,.024,.008);p.fur*=.75+.9*sm(.86,1.0,p.y)*sm(.17,.05,ax);p.bare(p.at(0,.5,.94,.12,.03));shine(p,.128,.715,.69,.038)
A['boar']=dict(L=[E('#6b4a36',.16,'f',0,.68,.1,.3,.35,.35),*M(E('#6b4a36',.1,'f',.18,.6,.24,.14,.24,.17)),E('#6b4a36',.16,'f',0,.6,-.32,.26,.28,.3),*M(E('#6b4a36',.1,'f',.16,.52,-.36,.13,.2,.17)),K('#6b4a36',.14,'f',0,.67,.36,.25,0,.57,.6,.165),K('#7d5b44',.07,'f',0,.54,.66,.128,0,.505,.84,.098),*M(E('#4a3022',.03,'f',.18,.92,.38,.075,.145,.04,-.25,-.35)),*M(E('#85634a',.05,'f',.165,.53,.54,.075,.085,.1)),K('#4a3022',.03,'f',0,.68,-.58,.036,0,.46,-.66,.022),E('#241610',.02,'f',0,.41,-.67,.04,.07,.04),*[E('#2a1a12',.03,'f',0,1.0-abs(i-2)*.018-max(0,i-3)*.02,.3-i*.1,.05,.075,.09,-.5)for i in range(7)],K('#b57f70',.02,'s',0,.503,.83,.098,0,.503,.85,.096),E('#c58f7e',.012,'s',0,.505,.93,.106,.09,.03,.1),*M(K('#f6eed2',.01,'h',.1,.5,.77,.03,.15,.58,.83,.021)),*M(K('#fffbe8',.008,'h',.15,.58,.83,.021,.145,.68,.82,.004)),*eyes(.128,.715,.68,.038,'#160c08','#2e1d15')],d=d_boar,leg=hoof('#4e3526','#1e1512',.4,.09),at=[[-.17,-.38],[.17,-.38],[-.18,.26],[.18,.26]],h=.4,sk='fur',nose=(0,.51,.92),am=1.9,fl=.034)
def d_bear(p):
    v=np.abs(p.y-(.66+(p.x**1.05)*.82));p.p('#fff3d4',np.clip((.05+.02*p.n1-p.x*.05-v)/.02+.5,0,1)*(p.z>.35)*(p.x<.36)*(p.y<.98)*(p.y>.6));p.p('#4a4048',sm(.2,.6,p.n1)*.35);p.dot('#6a5550',.25,1.39,.65,.055,.03);p.p('#5a463c',sm(.1,.02,np.abs(p.at(0,1.05,.92,.2,.1)-.5))*.0);p.p('#2a1c18',sm(.01,.003,np.abs(p.y-.985-p.x*.18))*(p.z>.9)*(p.x<.12));p.p('#2a1c18',sm(.008,.002,p.x)*(p.z>1.0)*(p.y<1.06)*(p.y>.985));p.fur*=1+.35*p.at(0,.86,.3,.5,.2);shine(p,.125,1.2,.9,.046)
B1='#25222b'
A['bear']=dict(L=[E(B1,.2,'f',0,.8,-.2,.44,.45,.53),*M(E(B1,.12,'f',.26,.66,-.4,.2,.3,.24)),E(B1,.18,'f',0,.9,.22,.39,.41,.34),*M(E(B1,.12,'f',.26,.72,.28,.18,.3,.2)),E(B1,.14,'f',0,1.13,.62,.31,.29,.28),*M(E(B1,.08,'f',.2,1.05,.64,.16,.16,.16)),K('#a88e78',.05,'g',0,1.06,.86,.135,0,1.035,.98,.098),*M(E('#a88e78',.03,'g',.05,1.02,.98,.06,.05,.055)),*M(E(B1,.04,'f',.245,1.39,.57,.1,.105,.06)),E(B1,.05,'f',0,.88,-.72,.09,.09,.08),E('#121014',.012,'s',0,1.095,1.055,.056,.04,.036),*eyes(.125,1.2,.884,.046,'#0e0a0a','#7a6152')],d=d_bear,leg=paw(B1,'#2f2b34',.5,.15,'#cfc6b8',5),at=[[-.25,-.46],[.25,-.46],[-.25,.3],[.25,.3]],h=.5,sk='fur',nose=(0,1.08,1.03),am=1.6,fl=.046)
def d_cat(p):
    ax=p.x;S=[]
    rr=np.random.default_rng(4)
    for i in range(420):
        z=rr.uniform(-.46,.3);a=rr.uniform(.0,1.95);S.append((math.sin(a)*.165,.43+math.cos(a)*.155,z))
    keep=[]
    for s in S:
        if all(math.dist(s,k)>.072 for k in keep):keep.append(s)
    d,_=cKDTree(np.array(keep)).query(np.stack([ax,p.y,p.z],-1)+np.stack([p.n1,p.n2,p.n1],-1)*.012);sp=np.clip((.027-d)/.007+.5,0,1);co=np.clip((.013-d)/.008+.5,0,1);b=(p.z<.3)*(p.z>-.48)*(p.y>.3)*(p.fur>.5);p.p('#3f2612',sp*b);p.p('#9a5f2c',co*b*.75)
    p.p('#fbf0da',sm(.36,.28,p.y)*(p.z<.5)*.85);p.p('#3f2612',(np.sin(p.z*44)>.25)*(p.z<-.5)*.9);p.p('#2c1a0e',sm(-.8,-.86,p.z));f=(p.z>.25)*(p.y>.68)
    p.p('#3f2612',f*np.clip((.013-np.abs(ax-.075))/.006+.5,0,1)*sm(.7,.74,p.y)*(p.y<.86));p.p('#fff8e8',f*np.clip((.011-np.abs(ax-.036))/.006+.5,0,1)*(p.y<.84));p.p('#3f2612',np.clip((.009-np.abs(p.y-.63-(ax-.13)*.35))/.005+.5,0,1)*(ax>.115)*(p.z>.33)*(p.y<.72));p.p('#fff8e8',p.at(.085,.63,.47,.045,.03)*.8);p.dot('#f3e8d6',.118,.86,.29,.035,.02);p.p('#5a2f22',sm(.007,.002,np.abs(p.y-.598-np.abs(ax-.03)*.5))*(p.z>.47)*(ax<.06));shine(p,.08,.69,.484,.035)
O1='#cb9450'
A['cat']=dict(L=[E(O1,.12,'f',0,.42,-.12,.145,.152,.33),*M(E(O1,.07,'f',.075,.4,-.3,.085,.13,.12)),E(O1,.1,'f',0,.43,.15,.14,.16,.17),*M(E(O1,.06,'f',.08,.4,.17,.075,.12,.09)),E('#fbf0da',.08,'f',0,.36,.23,.09,.115,.095),K(O1,.1,'f',0,.5,.21,.1,0,.62,.31,.085),E(O1,.06,'f',0,.67,.345,.168,.146,.146),*M(E(O1,.04,'f',.08,.63,.39,.075,.065,.07)),*M(E('#fff4e0',.02,'g',.033,.615,.478,.044,.036,.038)),E('#fff4e0',.02,'g',0,.585,.455,.04,.03,.04),*M(E('#8a5a2c',.03,'f',.115,.825,.305,.062,.1,.03,-.1,-.25)),K(O1,.07,'f',0,.48,-.42,.062,0,.41,-.62,.058),K(O1,.05,'f',0,.41,-.62,.058,0,.54,-.82,.05),E('#b05a4c',.008,'s',0,.648,.517,.022,.016,.014),*eyes(.08,.69,.468,.035,'#160b05','#2c1a0e',.008)],d=d_cat,leg=paw(O1,'#e8cfa4',.3,.06),at=[[-.09,-.32],[.09,-.32],[-.09,.18],[.09,.18]],h=.3,sk='fur',nose=(0,.65,.52),am=1.,fl=.015)
# --- 店寵物 ---
def catface(p,d,nx,ny,nz,s=1):p.p('#b0605a',sm(.008,.003,np.abs(p.y-ny+.036-np.abs(p.x-.032)*.45))*(p.z>nz-.06)*(p.x<.062));p.p('#b0605a',sm(.006,.002,p.x)*(p.z>nz-.03)*(p.y<ny)*(p.y>ny-.04))
def d_pcat(p):
    a=p.x;q=p.z+.03*p.n1+.12*np.abs(a);w=(np.sin(q*29)>.1);p.p('#c26f24',np.clip(np.sin(q*29)*2.2-.4,0,1)*sm(.42,.52,p.y)*(p.z<.06)*(p.fur>.5)*.9);f=(p.z>.2)*(p.y>.88);p.p('#c26f24',f*np.clip((.014-np.abs(a-.062))/.008+.5,0,1)*(a<.12)*(p.fur>.6));p.p('#c26f24',f*np.clip((.014-a)/.008+.5,0,1))
    for y0 in(.79,.72):p.p('#c26f24',np.clip((.011-np.abs(p.y-y0-(a-.2)*.25))/.007+.5,0,1)*(a>.205)*(p.z>.2)*(p.z<.5))
    p.dot('#f4aea6',.188,1.0,.335,.05,.025);p.bare(p.at(.188,1.0,.335,.05,.03)*.8);p.dot('#f7a08e',.19,.745,.5,.045,.05,0,.35);catface(p,0,0,.762,.56);shine(p,.118,.82,.52,.054)
G1='#f0a14c';W1='#fff4e4'
A['p_cat']=dict(L=[E(G1,.12,'f',0,.42,-.1,.225,.22,.33),*M(E(G1,.08,'f',.13,.37,-.2,.12,.17,.16)),E(W1,.09,'f',0,.4,.17,.17,.18,.16),*M(E(G1,.06,'f',.12,.42,.08,.1,.15,.13)),E(G1,.07,'f',0,.805,.32,.28,.232,.222),*M(E(G1,.05,'f',.15,.74,.38,.125,.1,.12)),*M(E(W1,.03,'g',.048,.725,.522,.066,.052,.05)),E(W1,.025,'g',0,.685,.495,.055,.04,.05),*M(E(G1,.035,'f',.185,1.0,.29,.082,.15,.042,-.08,-.28)),E('#e07a78',.01,'s',0,.764,.565,.026,.018,.016),*eyes(.118,.82,.498,.054,'#160b07','#5a2c10',.01)],d=d_pcat,leg=paw(G1,W1,.27,.077),at=[[-.12,.17],[.12,.17],[-.13,-.28],[.13,-.28]],h=.27,sk='fur',nose=(0,.76,.56),am=1.2,fl=.024)
def d_pdog(p):
    a=p.x;p.dot(W1,.085,.935,.47,.038,.025);p.dot('#f4b8a4',.182,1.01,.32,.045,.03,0,.8);p.p('#c07a34',sm(.75,1.05,p.y)*(p.z<.35)*(p.fur>.5)*.4);p.p('#3a201c',sm(.009,.003,np.abs(p.y-.705-np.abs(a-.045)*.45))*(p.z>.5)*(a<.095));p.p('#3a201c',sm(.006,.002,a)*(p.z>.56)*(p.y<.77)*(p.y>.7));p.dot('#f7a08e',.2,.75,.47,.045,.05,0,.3);shine(p,.114,.835,.51,.047)
D1='#dc9648'
A['p_dog']=dict(L=[E(D1,.12,'f',0,.42,-.1,.23,.228,.33),*M(E(D1,.08,'f',.13,.37,-.2,.12,.17,.16)),E(W1,.09,'f',0,.41,.18,.18,.2,.165),*M(E(D1,.06,'f',.13,.42,.08,.1,.15,.13)),E(D1,.08,'f',0,.81,.3,.268,.235,.225),*M(E(W1,.05,'f',.13,.73,.4,.125,.1,.11)),K(W1,.05,'g',0,.745,.47,.1,0,.738,.565,.072),E(W1,.02,'g',0,.685,.53,.06,.036,.06),*M(E(D1,.04,'f',.185,1.0,.26,.08,.135,.046,-.05,-.2)),E('#231614',.012,'s',0,.785,.63,.04,.03,.026),E('#ee7f7c',.008,'s',0,.662,.585,.032,.016,.034,.5),*eyes(.114,.835,.488,.047,'#140a07','#5a2c12',.01)],d=d_pdog,leg=paw(D1,W1,.27,.08),at=[[-.12,.17],[.12,.17],[-.13,-.28],[.13,-.28]],h=.27,sk='fur',nose=(0,.78,.62),am=1.3,fl=.028)
def d_rab(p):
    a=p.x;e=p.at(.31,.6,.275,.12,.05)*(a>.23)*(p.z>.215);p.p('#f3b0aa',e*.8);p.bare(e*.6);p.dot('#ffc0ba',.165,.625,.34,.05,.05,0,.7);p.p('#e6d2be',sm(.32,.18,p.y)*.35);p.p('#c07a78',sm(.007,.002,np.abs(p.y-.625-np.abs(a-.025)*.5))*(p.z>.36)*(a<.05));p.p('#c07a78',sm(.006,.002,a)*(p.z>.38)*(p.y<.66)*(p.y>.625));shine(p,.114,.705,.375,.047)
H1='#fff6ec';H2='#f0dcc8'
A['p_rab']=dict(L=[E(H1,.12,'f',0,.34,-.1,.25,.255,.3),*M(E(H1,.08,'f',.15,.27,-.12,.13,.17,.18)),E(H1,.1,'f',0,.36,.1,.175,.19,.155),E(H1,.08,'f',0,.675,.2,.235,.205,.195),*M(E(H1,.05,'f',.12,.625,.26,.1,.085,.1)),*M(E(H1,.025,'g',.036,.632,.365,.05,.038,.04)),*M(K(H2,.03,'f',.15,.85,.16,.05,.27,.76,.18,.065)),*M(E(H2,.03,'f',.3,.6,.2,.052,.17,.09,0,.18)),E(H1,.03,'f',0,.37,-.41,.1,.1,.085),E('#e8808a',.008,'s',0,.668,.402,.022,.016,.014),*eyes(.114,.705,.36,.047,'#1a0b08','#7a4c3c',.01)],d=d_rab,leg=paw(H1,H1,.16,.078),at=[[-.11,.12],[.11,.12],[-.15,-.16],[.15,-.16]],h=.16,sk='fur',nose=(0,.67,.4),am=1.4,fl=.03)
def d_pbird(p):
    a=p.x;w=sm(.17,.2,a)*(p.y<.72);p.p('#ffcf3a',w*sm(.55,.6,p.y+.0*p.z)*(p.y<.68)*.9);p.p('#1f9a5c',w*sm(.57,.53,p.y)*sm(.44,.5,p.y)*.8);p.p('#c42a20',sm(.75,.9,p.y)*(p.z<.05)*.4);
    for y0 in(.845,.865,.885):p.p('#c8302a',np.clip((.004-np.abs(p.y-y0))/.003+.5,0,1)*(a>.09)*(p.z>.12)*(p.ro>.45)*(a<.17)*.7*(p.z>.16))
    shine(p,.1,.905,.235,.034)
R2='#e33a2e';U1='#2468cc'
A['p_bird']=dict(L=[E(R2,.12,'w',0,.5,0,.2,.268,.21),E('#ffc93c',.05,'w',0,.4,.1,.145,.18,.13),E(R2,.1,'w',0,.87,.055,.18,.175,.178),*M(E('#fff6ec',.03,'s',.098,.87,.155,.07,.085,.07)),*M(E(U1,.03,'w',.2,.5,-.04,.052,.225,.165,.25,-.08)),*M(E('#1c52a8',.02,'w',.205,.36,-.12,.034,.14,.1,.35,-.05)),*fan(U1,'w',.03,.32,-.16,.06,[(0,.06,-.46,.03),(.055,.09,-.44,.028),(.09,.14,-.4,.026)]),K('#e8b02a',.03,'w',0,.28,-.2,.05,0,.1,-.38,.026),K(R2,.04,'w',0,1.02,.03,.055,0,1.14,-.07,.026),K(R2,.03,'w',0,1.02,-.02,.05,0,1.1,-.15,.022),K('#2e2422',.012,'h',0,.875,.21,.064,0,.84,.285,.046),K('#2e2422',.012,'h',0,.84,.285,.046,0,.755,.3,.01),K('#3a2e2a',.008,'h',0,.79,.22,.04,0,.775,.26,.024),*eyes(.1,.905,.218,.034,'#1c100c','#e8e0d8',.006)],d=d_pbird,leg=claw('#8a7a70',.22,.022),at=[[-.08,0],[.08,0]],h=.22,sk='feather',nose=(0,.85,.27),fs=(.056,.036))
IT=[]
for k,a in A.items():
    lo,hi=box(a['L']);s=1.62/max((hi-lo).max(),1e-6);IT+=[(k,a,a['L'],s,1),(k+'_l',a,a['leg'],s*1.0,0)]
def d_ct(p):p.p('#c26f24',np.clip(np.sin(p.y*40)*2.2-.4,0,1)*(p.y<.44)*.9)
IT.append(('cat_t',dict(A['p_cat'],d=d_ct),[K(G1,.06,'f',0,0,0,.056,0,.24,-.14,.056),K(G1,.06,'f',0,.24,-.14,.056,0,.44,-.1,.054),E(W1,.03,'f',0,.5,-.07,.056,.075,.056)],1.7,0))
IT.append(('dog_t',dict(A['p_dog'],d=lambda p:None),[K(D1,.05,'f',0,0,0,.075,0,.2,-.09,.092),K(D1,.05,'f',0,.2,-.09,.092,0,.33,.0,.088),K(W1,.04,'f',0,.31,.03,.075,0,.24,.09,.055)],1.7,0))
if ONLY:IT=[q for q in IT if q[0].replace('_l','')in ONLY]
SP=2.2
def flow(a,P,N,bod):
    f=np.tile(np.array([0,-.5,-1.])if bod else np.array([0,-1.,-.25]),(len(P),1))
    if bod:
        d=P-np.array(a['nose']);r=np.linalg.norm(d,axis=1,keepdims=True);w=np.exp(-(r/.33)**2);f=un(f)*(1-w)+un(d)*w
    f=f-(f*N).sum(1,keepdims=True)*N;return un(f)
def feathers(P,N,f,L,W): # 一片一片疊上去：前面的蓋住後面的
    ix=rg.permutation(len(P));cell={};S=[];m=W*1.02
    for i in ix[:60000]:
        c=tuple((P[i]/m).astype(int));ok=True
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                for dz in(-1,0,1):
                    for j in cell.get((c[0]+dx,c[1]+dy,c[2]+dz),()):
                        if((P[i]-P[j])**2).sum()<m*m:ok=False;break
                    if not ok:break
                if not ok:break
            if not ok:break
        if ok:cell.setdefault(c,[]).append(i);S.append(i)
    S=np.array(S);_,nb=cKDTree(P[S]).query(P,k=10);best=np.full(len(P),-9.);h=np.zeros(len(P));rim=np.zeros(len(P));sh=np.zeros(len(P));id_=np.zeros(len(P),int)
    for k in range(10):
        q=S[nb[:,k]];d=P-P[q];a=(d*f[q]).sum(1);b=np.linalg.norm(d-a[:,None]*f[q]-(d*N[q]).sum(1)[:,None]*N[q],axis=1);A_=a/L;e=np.where(A_>0,(A_)**2,(A_*2.2)**2)+(b/W)**2;ins=(e<1)&((N*N[q]).sum(1)>.3);pr=A_+vn(P[q],50)*.02;t=ins&(pr>best) # 越靠近羽尖代表越上層
        best=np.where(t,pr,best);h=np.where(t,.35+.65*np.clip(A_+.45,0,1.4)/1.4,h);rim=np.where(t,np.clip((e-.62)/.38,0,1),rim);sh=np.where(t,np.exp(-(b/(W*.09))**2)*(A_<.75),sh);id_=np.where(t,q,id_)
    return h,rim,sh,id_,P[id_]
def obj(n,V,F,x0):
    me=bpy.data.meshes.new(n);W=np.stack([V[:,0]+x0[0],-V[:,2]+x0[1],V[:,1]],-1).astype('f4');me.vertices.add(len(W));me.vertices.foreach_set('co',W.ravel());F=np.asarray(F,'i4');me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype='i4'));me.update(calc_edges=True);me.validate();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(n,me);C.collection.objects.link(o);return o
def orient(V,F,L): # 面朝外
    a,b,c=V[F[:200,0]],V[F[:200,1]],V[F[:200,2]];g=grad(L,(a+b+c)/3,1e-3);return F if(np.cross(b-a,c-a)*g).sum()>0 else F[:,::-1]
def subdiv(V,F):
    E_=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u,inv=np.unique(E_[:,0].astype('i8')*len(V)+E_[:,1],return_inverse=True);inv=inv.ravel();m=(V[u//len(V)]+V[u%len(V)])/2;n=len(F);a,b,c=(inv[i*n:(i+1)*n]+len(V)for i in range(3));return np.concatenate([V,m]),np.concatenate([np.stack(q,1)for q in((F[:,0],a,c),(a,F[:,1],b),(c,b,F[:,2]),(a,b,c))])
HI=[];LO=[];tris={};META={}
for i,(n,a,L,s,bod)in enumerate(IT):
    x0=((i%5)*SP,(i//5)*SP);lo,hi=box(L);mid=(lo+hi)/2;V,F,g=surf(L,190 if bod else 70);F=orient(V,F,L);V,F=subdiv(V,F);u=.010/s*1.4
    for _ in range(2):V=V-grad(L,V,g*.3)*sdf(L,V)[:,None]
    N=grad(L,V,g*.5);p=Pt(L,V,N,u);f=flow(a,V,N,bod);P=V*s;a['d'](p)if bod or n in('cat_t','dog_t')else None
    ske=a['sk']
    if ske=='fur':
        st=sum(vn(P+f*(j*.011),95,2)for j in range(-4,5))/9*2.6;cl_=sum(vn(P+f*(j*.03),20,8)for j in range(-3,4))/7*2;fm=p.fur;H=(st*.0032+cl_*.0085)*a.get('am',1)*fm
        t=(1+st*.16*fm+cl_*.13*fm*min(1.4,a.get('am',1)+.3))[:,None];p.c=p.c*np.clip(t,.45,1.6);H+=(1-fm)*(p.ro>.4)*(p.ro<.6)*fbm(P,60)*.0025
        p.ro=np.clip(p.ro+st*.08*fm,.04,1)
    else:
        w=(p.ro>.55)&(np.abs(p.ro-.62)<.03) if bod else np.zeros(len(V),bool);H=fbm(P,60)*.002*(p.ro>.4)
        if bod:
            h,rim,shf,fid,root=feathers(V,N,f,*a['fs']);wf=np.clip(1-np.abs(p.ro-.62)/.05,0,1);barb=sum(vn(P+f*(j*.012),110)for j in range(-3,4))/7*2.4;H=H*(1-wf)+wf*(h*.017+barb*.0014+shf*.002);jit=vn(root,40,5)
            p.c=p.c*(1+wf*(jit*.09+barb*.07+(h-.7)*.45-rim*.2+shf*.1))[:,None];
            if a.get('sp'):p.c=p.c+(hx('#2a1208')-p.c)*(wf*a['sp']*np.clip(rim*1.5,0,1))[:,None]
        else:
            r=np.abs((P[:,1]*26)%1-.5);H+=(p.ro>.5)*np.clip(.18-r,0,.18)*-.025;p.c=p.c*(1-(p.ro>.5)*np.clip(.18-r,0,.18)*1.6)[:,None]
    V2=V+N*(H/s)[:,None];o=obj('H_'+n,(V2-mid)*s+[0,mid[1]*0,0],F,x0);me=o.data;k=len(me.vertices);assert k==len(V),(k,len(V))
    me.color_attributes.new('c','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([np.clip(p.c,0,1),np.ones((k,1))],1).astype('f4').ravel())
    fl=np.clip(p.fur*(1 if ske=='fur'else 0),0,1)
    for q,d in(('ro',p.ro),('fu',fl)):me.attributes.new(q,'FLOAT','POINT').data.foreach_set('value',d.astype('f4'))
    HI.append(o)
    V,F,g=surf(L,95 if bod else 60);F=orient(V,F,L);o=obj('L_'+n,(V-mid)*s,F,x0);C.view_layer.objects.active=o;o.select_set(True);tg=(1500 if n in('cow','bear','bird')else 1350)if bod else(170 if ske=='fur'else 200);m=o.modifiers.new('d','DECIMATE');m.ratio=min(1,tg/len(F));m.use_symmetry=bool(bod);m.symmetry_axis='X';bpy.ops.object.modifier_apply(modifier='d');o.select_set(False);me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);q=np.stack([co[:,0]-x0[0],co[:,2],-(co[:,1]-x0[1])],-1)/s+mid;gn=grad(L,q,g);me.normals_split_custom_set_from_vertices(np.stack([gn[:,0],-gn[:,2],gn[:,1]],-1).tolist());me.attributes.new('it','INT','FACE').data.foreach_set('value',[i]*len(me.polygons));LO.append(o);tris[n]=len(me.polygons);META[n]=(s,mid)
    print(n,k,tris[n],round(time.time()-T0,1),flush=True)
def joinO(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    C.view_layer.objects.active=L[0];bpy.ops.object.join();return C.object
hi=joinO(HI);lo=joinO(LO);print('面數',tris,flush=True)
m=bpy.data.materials.new('h');N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];ac=N.new('ShaderNodeAttribute');ac.attribute_name='c';L.new(ac.outputs['Color'],b.inputs['Base Color']);ar=N.new('ShaderNodeAttribute');ar.attribute_name='ro';L.new(ar.outputs['Fac'],b.inputs['Roughness']);hi.data.materials.clear();hi.data.materials.append(m)
bpy.ops.object.select_all(action='DESELECT');C.view_layer.objects.active=lo;lo.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.003);bpy.ops.object.mode_set(mode='OBJECT')
lm=bpy.data.materials.new('l');lo.data.materials.clear();lo.data.materials.append(lm);tn=lm.node_tree.nodes.new('ShaderNodeTexImage');lm.node_tree.nodes.active=tn;sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.4
hi.select_set(True);lo.select_set(True);C.view_layer.objects.active=lo
def bake(n,typ,cs,sp,**k):
    t=time.time();sc.cycles.samples=sp;im=bpy.data.images.new(n,R_,R_);im.colorspace_settings.name=cs;tn.image=im;bpy.ops.object.bake(type=typ,use_selected_to_active=True,cage_extrusion=.035,max_ray_distance=.09,margin=8,**k);im.filepath_raw=f'a_{n}.png';im.file_format='PNG';im.save();print(n,round(time.time()-t,1),'s',flush=True)
bake('col','DIFFUSE','sRGB',2,pass_filter={'COLOR'});bake('nm','NORMAL','Non-Color',2);bake('rg','ROUGHNESS','Non-Color',1);bake('ao','AO','Non-Color',20);ar.attribute_name='fu';bake('mt','ROUGHNESS','Non-Color',1)
me=lo.data;me.calc_loop_triangles();uv=me.uv_layers.active.data;at=me.attributes['it'].data;cn=me.corner_normals;O={q[0]:dict(p=[],n=[],u=[],i=[],x={})for q in IT}
for t in me.loop_triangles:
    i=at[t.polygon_index].value;nm=IT[i][0];q=O[nm];x0=((i%5)*SP,(i//5)*SP);s,mid=META[nm]
    for l in t.loops:
        v=me.vertices[me.loops[l].vertex_index].co;n=cn[l].vector;w=uv[l].uv;k=tuple(round(float(a),4)for a in((v.x-x0[0])/s+mid[0],v.z/s+mid[1],(x0[1]-v.y)/s+mid[2],n.x,n.z,-n.y,w.x,w.y))
        if k not in q['x']:q['x'][k]=len(q['x']);q['p']+=k[:3];q['n']+=k[3:6];q['u']+=k[6:]
        q['i'].append(q['x'][k])
for k,q in O.items():del q['x']
json.dump(dict(m=O,z={k:dict(at=a['at'],h=a['h'],f=a.get('fl',0))for k,a in A.items()}),open('a_mesh.json','w'));print('完成',round(time.time()-T0,1),'s')
