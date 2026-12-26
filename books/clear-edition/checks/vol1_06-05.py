from vol1_ch5_ch6_helper import *
f=F; cm=f('2.54'); km=f('1.61'); lb=f('2.2'); qt=f('1.06')
assert 3*lb>f('6.5') and 5*lb>f('10.5') and 10>6*km
E=[12*cm,5*km,rnd(30/cm,'.1'),rnd(5/km,'.1'),66*cm,10*lb,68*lb,176/lb,f('.5')*lb,4*qt,f('10.6')/qt,rnd(8/qt,'.1'),60*km,rnd(100/km,'1'),(3*lb,'3\\text{ kg is heavier}')]
P=[2*cm,f('7.5')*cm,f('50.8')/cm,62*cm,40*km,rnd(20/km,'.1'),23*lb,55/lb,f('.75')*lb,2*qt,f('5.3')/qt,rnd(12/qt,'.1'),30*km,rnd(80/km,'1'),('5 kg',5*lb),('10 km',6*km)]
check('06-05',E,P)
