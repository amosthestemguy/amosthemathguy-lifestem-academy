# python3 exams/physics/sparse.py BOOK : pages with little ink (candidates for tight.txt)
import sys,subprocess,glob,os
from PIL import Image
import numpy as np
b=sys.argv[1];os.makedirs('out/phb',exist_ok=True)
for f in glob.glob('out/phb/*'):os.remove(f)
subprocess.run(['pdftoppm','-r','40','-gray','-png',f'out/{b}.pdf','out/phb/p'])
for f in sorted(glob.glob('out/phb/*.png')):
    a=np.array(Image.open(f))<200;h=a.shape[0];r=np.where(a[int(.09*h):int(.93*h)].any(1))[0]
    e=(r.max()/(.84*h)) if len(r) else 0
    n=int(f[-7:-4])
    if e<.42:print(n,round(e,2),subprocess.run(['pdftotext','-f',str(n),'-l',str(n),f'out/{b}.pdf','-'],capture_output=True,text=True).stdout.split('\n')[:3])
