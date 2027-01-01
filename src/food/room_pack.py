# 店面烘焙結果 → dev/room_data.js
import json,io,base64,numpy as np
from PIL import Image
s=open('food_pack.py').read();i=s.index("def mesh(f):");s=s[:i].replace("j=fill('p_'if n.startswith('p_')else '')","j=fill('r_')")+s[s.index("def enc("):s.index("F,P=shade(''),shade('p_')")]
exec(s)
D=json.load(open('r_mesh.json'));M={}
for k,q in D['m'].items():
    p=np.array(q['p'])/D['s'][k];z=np.abs(p).max()/1.6;M[k]=dict(s=round(float(z),5),p=b(np.round(p/z*20000).astype('<i2').tobytes()),n=b(np.round(np.array(q['n'])*127).astype('i1').tobytes()),u=b(np.round(np.clip(np.array(q['u']),0,1)*65535).astype('<u2').tobytes()),i=b(np.array(q['i']).astype('<u2').tobytes()))
R=shade('r_');T=dict(lo=[enc(R('col'),1024,82)],hi=[enc(op('r_col','RGB'),1536,84),enc(op('r_nm','RGB'),1280,82),enc(orm('r_'),1024,74)])
s='const RMD='+json.dumps(dict(m=M,t=T),separators=(',',':'))+';\n';open('../dev/room_data.js','w').write(s);print('總共',len(s)//1024,'KB')
