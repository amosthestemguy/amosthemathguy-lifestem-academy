from _vol1_ch01_02 import *
n='02-99'; ex,pr=load(n)
assert -8+15-4==3 and 8*-15==-120 and 2*(-6)-7==-19
w=['-25','18','-23','75','59','1336','-24','-60','7','6']
assert [abs(-30+12),-18+7-12,-45+120,38-(-21),1250-(-86),6*-4,-240//4,-5+12,-18//-3]==[int(x) for x in w[1:]]
for v,(p,a) in zip(w,pr): assert v in re.sub(r'[$,\\]','',a),(v,a)
assert [sols(math(a.split(';')[0]))[1] for _,a in pr[8:]]==[[7],[6]]
show(n)
