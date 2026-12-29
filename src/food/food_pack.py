# 把烘焙結果壓成遊戲用的資料（省效能：1024 一張含陰影；高畫質：1536 加凹凸與光澤）
import json,io,base64,numpy as np
from PIL import Image
b=lambda x:base64.b64encode(x).decode()
# 烘焙沒打到的像素（粗糙度會是 0）用最近的有效像素補上
from scipy import ndimage as nd
_ix={}
def fill(pre):
    if pre not in _ix:
        bad=np.array(Image.open(pre+'rg.png').convert('L'))<14;bad=nd.binary_dilation(bad,iterations=1);print(pre or 'food','補洞',round(bad.mean()*100,1),'%');_ix[pre]=nd.distance_transform_edt(bad,return_distances=False,return_indices=True)
    return _ix[pre]
def op(n,m):
    j=fill('p_'if n.startswith('p_')else '');return Image.fromarray(np.array(Image.open(n+'.png').convert(m))[j[0],j[1]])
def mesh(f):
    M={}
    for k,q in json.load(open(f)).items():
        assert len(q['p'])//3<65536 and max(map(abs,q['p']))<1.63
        M[k]=dict(p=b(np.round(np.array(q['p'])*20000).astype('<i2').tobytes()),n=b(np.round(np.array(q['n'])*127).astype('i1').tobytes()),u=b(np.round(np.clip(np.array(q['u']),0,1)*65535).astype('<u2').tobytes()),i=b(np.array(q['i']).astype('<u2').tobytes()))
    return M
def enc(im,S,q):
    f=io.BytesIO();im.resize((S,S),Image.LANCZOS).save(f,'WEBP',quality=q,method=6);print(S,q,len(f.getvalue())//1024,'KB');return'data:image/webp;base64,'+b(f.getvalue())
fl=lambda n:np.array(op(n,'L')).astype('f4')/255
def shade(pre):
    ao=fl(pre+'ao');a=(.45+.55*np.clip(ao*1.08,0,1))[...,None];w=np.array([1,.94,.89])**((1-a)*1.2);return lambda n,g=1.05:Image.fromarray((np.clip((np.array(op(pre+n,'RGB')).astype('f4')/255)*a*w*g,0,1)*255).astype('u1'))
def orm(pre):return Image.merge('RGB',(op(pre+'ao','L'),op(pre+'rg','L'),op(pre+'mt','L')if pre else Image.new('L',op('ao','L').size,0)))
F,P=shade(''),shade('p_');O=lambda n:op(n,'RGB')
M=mesh('mesh.json');Q=mesh('p_mesh.json')
T=dict(lo=[enc(F('col'),1024,80),enc(F('raw'),768,76),enc(P('col'),1024,78)],hi=[enc(O('col'),1536,82),enc(O('raw'),1024,78),enc(O('nm'),1536,82),enc(orm(''),1024,72),enc(O('p_col'),1536,80),enc(O('p_nm'),1024,80),enc(orm('p_'),1024,74)])
s='const FDD='+json.dumps(dict(m=M,q=Q,t=T),separators=(',',':'))+';\n';open('../dev/food_data.js','w').write(s);print('總共',len(s)//1024,'KB')
