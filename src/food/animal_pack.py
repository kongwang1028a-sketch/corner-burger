# 把動物烘焙結果壓成遊戲用的資料
import json,io,base64,numpy as np
from PIL import Image
from scipy import ndimage as nd
b=lambda x:base64.b64encode(x).decode()
bad=np.array(Image.open('a_rg.png').convert('L'))<8;bad=nd.binary_dilation(bad);ix=nd.distance_transform_edt(bad,return_distances=False,return_indices=True)
op=lambda n,m:Image.fromarray(np.array(Image.open('a_'+n+'.png').convert(m))[ix[0],ix[1]])
D=json.load(open('a_mesh.json'));M={}
for k,q in D['m'].items():
    p=np.array(q['p']);s=np.abs(p).max()/1.6;M[k]=dict(s=round(float(s),5),p=b(np.round(p/s*20000).astype('<i2').tobytes()),n=b(np.round(np.array(q['n'])*127).astype('i1').tobytes()),u=b(np.round(np.clip(np.array(q['u']),0,1)*65535).astype('<u2').tobytes()),i=b(np.array(q['i']).astype('<u2').tobytes()))
def enc(im,S,q):
    f=io.BytesIO();im.resize((S,S),Image.LANCZOS).save(f,'WEBP',quality=q,method=6);print(S,q,len(f.getvalue())//1024,'KB');return'data:image/webp;base64,'+b(f.getvalue())
ao=np.array(op('ao','L')).astype('f4')/255;a=(.5+.5*np.clip(ao*1.1,0,1))[...,None];sh=Image.fromarray((np.clip(np.array(op('col','RGB')).astype('f4')/255*a*1.05,0,1)*255).astype('u1'))
T=dict(lo=[enc(sh,1024,82)],hi=[enc(op('col','RGB'),1536,84),enc(op('nm','RGB'),1280,82),enc(Image.merge('RGB',(op('ao','L'),op('rg','L'),op('mt','L'))),1024,74)])
s='const BSD='+json.dumps(dict(m=M,z=D['z'],t=T),separators=(',',':'))+';\n';open('../dev/beast_data.js','w').write(s);print('總共',len(s)//1024,'KB')
