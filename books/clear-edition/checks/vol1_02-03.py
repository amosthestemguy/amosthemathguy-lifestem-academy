from _vol1_ch01_02 import *
n='02-03'; simplifies(n,skip=(16,17,18)); ex,pr=load(n)
D2=lambda p:abs(int.__sub__(*[int(x) for x in re.findall(r'-?\d+',p.replace('$',''))]))
for p,b in ex[15:]: assert ev(split(b)[-1].split(' & ')[0].split('=')[-1])==D2(p),p
for p,a in pr[14:]: assert int(a.split()[0])==D2(p),p
practice(n,skip=(15,16)); show(n)
