from math import *
import sympy as s
c=lambda x,y,d=2:abs(x-y)<=.5*10**-d+1e-9
for n,v in zip((1,10,100,1000,10**4,10**5),(2,2.59374,2.70481,2.71692,2.71815,2.71827)): assert c((1+1/n)**n,v,5),n
assert c(exp(2),7.389,3) and c(exp(-1),.368,3) and c(4*e,10.873,3) and c(10*exp(-2),1.353,3) and s.simplify(s.E**5*s.E**2/s.E**3-s.E**4)==0
assert [round(exp(x),2) for x in(-2,-1,0,1,2)]==[.14,.37,1,2.72,7.39]
assert 5*exp(0)-1==4
assert c(2000*exp(.045*6),2619.93) and c(150*exp(2.8),2466.7,1) and c(90*exp(-.6),49.39) and c(70+120*exp(-.75),126.68)
assert c(e,2.718,3) and c(exp(3),20.086,3) and c(exp(.5),1.6487,4) and c(exp(-2),.135,3) and c(20*exp(-1),7.358,3) and s.simplify(s.E**6/(s.E**2*s.E)-s.E**3)==0
assert c(800*exp(.15),929.47) and c(1500*exp(.24),1906.87) and c(200*exp(1.8),1210,0) and c(50*exp(-.8),22.47) and c(68+110*exp(-.8),117.43)
assert c(round(5000*exp(.6),2)-round(5000*1.06**10,2),156.35),(5000*exp(.6),5000*1.06**10)
# added examples
assert s.simplify((s.E**4)**2/s.E**3-s.E**5)==0 and c(exp(-3),.050,3) and c(exp(3),20.086,3) and exp(0)-3==-2 and c(20000*exp(-.2),16374.6,1)
