from _vol1_ch01_02 import *
from math import gcd,lcm
n='01-99'; ex,pr=load(n)
assert 2450-780+1125==2795 and divmod(312,45)==(6,42) and 42/6==7
w=[1245-138+206,1086-397-412,38*26,12*48//32,gcd(48,36),lcm(12,18),27+58,31-14,348//6,5*240]
assert w==[1313,277,988,18,12,36,85,17,58,1200] and 12*48%32==0 and 348%6==0
for v,(p,a) in zip(w,pr): assert re.search(r'(?<!\d)%s(?!\d)'%v,a.replace(',','')),(v,a)
for p,a in pr[6:]: x,s=sols(math(a.split(';')[0])); assert s[0] in w
show(n)
