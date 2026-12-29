# 把烘焙結果壓成遊戲用的資料（省效能：1024 一張含陰影；高畫質：1536 加凹凸與光澤）
import json,io,base64,numpy as np
from PIL import Image
b=lambda x:base64.b64encode(x).decode()
op=lambda n,m:Image.open(n+'.png').convert(m)
O=json.load(open('mesh.json'));M={}
for k,q in O.items():
    assert len(q['p'])//3<65536
    M[k]=dict(p=b(np.round(np.array(q['p'])*20000).astype('<i2').tobytes()),n=b(np.round(np.array(q['n'])*127).astype('i1').tobytes()),u=b(np.round(np.clip(q['u'],0,1)*65535 if 0 else np.clip(np.array(q['u']),0,1)*65535).astype('<u2').tobytes()),i=b(np.array(q['i']).astype('<u2').tobytes()))
def enc(im,S,q):
    f=io.BytesIO();im.resize((S,S),Image.LANCZOS).save(f,'WEBP',quality=q,method=6);print(S,q,len(f.getvalue())//1024,'KB');return'data:image/webp;base64,'+b(f.getvalue())
ao=np.array(op('ao','L')).astype('f4')/255;a=(.45+.55*np.clip(ao*1.08,0,1))[...,None];w=np.array([1,.94,.89])**((1-a)*1.2)
sh=lambda n,g=1.05:Image.fromarray((np.clip((np.array(op(n,'RGB')).astype('f4')/255)*a*w*g,0,1)*255).astype('u1'))
orm=Image.merge('RGB',(op('ao','L'),op('rg','L'),Image.new('L',(ao.shape[1],ao.shape[0]),0)))
T=dict(lo=[enc(sh('col'),1024,80),enc(sh('raw'),768,76)],hi=[enc(op('col','RGB'),1536,82),enc(op('raw','RGB'),1024,78),enc(op('nm','RGB'),1536,82),enc(orm,1024,72)])
s='const FDD='+json.dumps(dict(m=M,t=T),separators=(',',':'))+';\n';open('../dev/food_data.js','w').write(s);print('總共',len(s)//1024,'KB，模型',len(json.dumps(M))//1024)
