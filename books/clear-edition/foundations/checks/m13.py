from _c13 import *
near(40*C[60],20); near(40*S[60],34.64); near(50/T[20],137,0)
r=go((9,90),(12,0)); l=go((10,30),(10,120)); d=r'^\circ'
ans('13','%g minutes'%(40/200*60),'%d'%back(60)+d,'%d'%between(60,300)+d,'%.2f m'%(100*T[40]),'%.2f m'%(30*S[60]),r'30^\circ','%.2f m'%(40/tan(R(30))-40),'%g km, %03d'%(round(r[0],6),round(r[1]))+d,'%.2f km, %d'%(l[0],round(back(l[1])))+d,d='missions')
assert 25/50==S[30]
# map: B at (0,0), 0.075 cm = 1 km, scale bar 1.5 cm = 20 km
s=src('13','missions')
for b,k in((60,40),(300,25),(180,20)):
    e=go((k*.075,b)); assert any(abs(float(x)-e[2])<.002 and abs(float(y)-e[3])<.002 for x,y in re.findall(r'\\fill\[navy\] \(([-\d.]+),([-\d.]+)\)',s)),b
print('ok')
