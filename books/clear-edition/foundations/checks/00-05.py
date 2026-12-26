# pictures: 3 x 4 dots turned; 12 x 7 split into 10 x 7 and 2 x 7
from _ch00_01 import *
rows=re.findall(r'^(\d+)&([\d&]+)\\\\\\hline',load('topics/00-05'),re.M); assert len(rows)==12
for a,r in rows: assert [int(x) for x in r.split('&')]==[int(a)*k for k in range(1,13)]
pr('topics/00-05',[[5,2,2+2+2+2+2],30,90,6*7,8*9,12*12,0,[32,40,48],2,35//5,96//8,[3,12,4,9,6,6],8*7,4*2+2*3,[n for n in range(1,50) if n%6==0 and n%8==0]])
