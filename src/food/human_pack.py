# 把人物烘焙結果壓成遊戲用的資料（格式和 animal_pack.py 相同）
s=open('animal_pack.py').read()
for a,b in(("'a_rg.png'","'h_rg.png'"),("'a_'+n","'h_'+n"),("'a_mesh.json'","'h_mesh.json'"),("z=D['z'],",""),("const BSD=","const HMD="),("beast_data.js","human_data.js")):assert s.count(a)==1,a;s=s.replace(a,b)
s=s.replace('(.5+.5*np.clip(ao*1.1,0,1))','(.68+.32*np.clip(ao*1.1,0,1))')
exec(s)
