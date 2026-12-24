# 開發版：python3 src/build_dev.py，產生 dev/index.html（先跑 src/build.py）
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'.')
import dev
open('../dev/index.html','w').write(dev.apply(open('../index.html').read()).replace('src="lib/three.min.js"','src="../lib/three.min.js"'))
