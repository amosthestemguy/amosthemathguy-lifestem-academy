from _c13 import *
table(src('13-02')); assert 3*3+4*4==5*5 and 5*5+12*12==13*13 and 8*8+15*15==17*17
near(10*S[30],5); near(20*C[40],15.32); near(12*T[35],8.4024,4); near(12*T[35],8.40); near(7/S[30],14); near(10/T[40],11.92)
near(10*S[70],9.40); near(10*C[70],3.42); near(2*10*C[70],6.84)
for a,v in{30:(1/2,sqrt(3)/2,1/sqrt(3)),45:(1/sqrt(2),1/sqrt(2),1),60:(sqrt(3)/2,1/2,sqrt(3))}.items():
    for x,y in zip(v,(sin,cos,tan)): assert abs(x-y(R(a)))<1e-12
near(5*sqrt(3),8.66); near(10*S[60],8.66); near(400*S[20],136.8)
near(sin(R(25)),.4226,4); near(sin(R(5)),.0872,4)
F=r'\frac{%d}{%d}'; g='%.2f cm'
ans('13-02',', '.join(F%z for z in((5,13),(12,13),(5,12))),', '.join(F%z for z in((15,17),(8,17),(15,8))),'%g cm'%(8*S[30]),'%g cm'%(10*C[60]),'%g cm'%(10*T[45]),g%(30*.4226),'%.2f m'%(8*T[50]),
 '%.1f cm'%(50*C[20]),g%(20*T[60]),'%g cm'%(9/S[30]),g%(14/T[35]),'%.2f cm and %.2f cm'%(20*S[50],2*20*C[50]),'%.2f m'%(6*S[70]),'%.2f m'%(9*.0872)); print('ok')
# pictures: every triangle is drawn from its true angle
