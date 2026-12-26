
from sympy import *
import re
R=Rational; h=R(1,2); a=sqrt(2)/2; b=sqrt(3)/2; D=lambda d:R(d)*pi/180
assert [sin(D(t)) for t in(0,30,45,60,90)]==[0,h,a,b,1] and [cos(D(t)) for t in(0,30,45,60,90)]==[1,b,a,h,0]
# the 12 labels of the unit circle picture, read from the tex file
s=open(__file__.replace('checks/vol3_03-020.py','vol3/03-020.tex')).read(); L=re.search(r'\\foreach \\a/\\r/\\x/\\y in \{(.*?)\}\n',s,re.S).group(1)
val=lambda t:sympify(re.sub(r'\\frac12','(1/2)',re.sub(r'\\frac\{\\sqrt(\d)\}\{2\}',r'(sqrt(\1)/2)',t)),rational=True)
ang=lambda t:sympify(re.sub(r'\\frac\{(\d*)\\pi\}\{(\d)\}',lambda m:f'({m[1] or 1}*pi/{m[2]})',t))
n=0
for it in L.split(','):
    d,r_,x,y=it.split('/'); d=D(int(d)); assert ang(r_)==d and val(x)==cos(d) and val(y)==sin(d); n+=1
assert n==12
assert [sin(pi/2),sin(0),cos(0),cos(pi),sin(pi/6),cos(pi/4),sin(D(60))]==[1,0,1,-1,h,a,b]
assert [sin(2*pi/3),cos(2*pi/3),cos(7*pi/4),sin(-pi/6),sin(D(225)),cos(D(225)),sin(19*pi/6),cos(19*pi/6)]==[b,-h,a,-h,-a,-a,-h,-b]
o=lambda v,s:s*sqrt(1-v**2)
assert [o(R(-3,5),-1),o(R(7,25),-1),o(R(-5,13),1)]==[R(-4,5),R(-24,25),R(12,13)]
S=lambda f,v:{D(t) for t in range(0,360,15) if simplify(f(D(t))-v)==0}
assert S(cos,-a)=={3*pi/4,5*pi/4} and S(sin,h)=={pi/6,5*pi/6} and S(sin,-b)=={4*pi/3,5*pi/3}
# practice
assert [sin(pi),cos(3*pi/2),cos(pi/6),sin(D(45)),sin(5*pi/6),cos(5*pi/6),cos(4*pi/3),sin(D(315)),sin(D(210)),cos(D(210)),cos(-pi/3),sin(9*pi/4)]==[0,0,b,a,h,-b,-h,-a,-h,-b,h,a]
assert [o(R(4,5),-1),o(R(-8,17),-1),o(R(1,3),1)]==[R(-3,5),R(-15,17),2*sqrt(2)/3]
assert S(cos,h)=={pi/3,5*pi/3} and S(sin,-h)=={7*pi/6,11*pi/6} and S(sin,1)=={pi/2}
# added examples
import sympy as sp; _r=sp.pi/180; _t=sp.Symbol('t')
assert sp.sin(3*sp.pi/2)==-1 and sp.cos(150*_r)==-sp.sqrt(3)/2 and sp.solveset(sp.cos(_t),_t,sp.Interval.Ropen(0,2*sp.pi))=={sp.pi/2,3*sp.pi/2}
