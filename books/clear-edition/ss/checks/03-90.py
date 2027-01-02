from _c0104 import *
from itertools import product
t=T('03-90'); P,E=t.P,t.E; S=lambda s:r'\{'+','.join(map(str,sorted(s)))+r'\}'; a,x=symbols('a x')
U=set(range(1,9));A={1,2,3,4};B={2,4,6};assert U-(A&B)==(U-A)|(U-B);E(1,S(A&B),S(U-(A&B)),S(U-A),S(U-B));assert U-A-B=={5,7,8} and A-B=={1,3} and B-A=={6}
V=range(3);sub=[{v for v in V if k>>v&1} for k in range(8)];u=set(V)
for p,q in product(sub,sub): assert (p&q)|(p&(u-q))==p and u-(p-q)==(u-p)|q and (p|q)&(p|(u-q))==p and p-q==p&(u-q)
E(2,'=A ');E(3,r"=A'\cup B ");g=lambda a,b:a+b+3*a*b;s=solve(g(a,x),x)[0];E(4,0,s,-Rational(1,3))
z=t.s[t.s.index(r'&$s$\\\hline')+11:];z=z[:z.index(r'\end{tab')].replace('$','').strip();T4=[r.split('&') for r in z.split(r'\\')];k='pqrs';T4=[r[1:] for r in T4]
assert T4==[[k[(i+j)%4] for j in range(4)] for i in range(4)];st=lambda m,n:T4[k.index(m)][k.index(n)]
assert st('q','s')=='p' and st(st('q','r'),'s')=='r' and st('s','s')=='r';t.hand([5])
P(1,'$A$');P(2,r"A\cap B'");P(3,S(set(range(1,10))-{1,4,9,3,6}));P(4,7,solve(10+x-7-7)[0]);P(5,solve(3+x-3*x)[0],1);assert solve(a+x-a*x,x)[0]==a/(a-1);P(6,'Yes','='+st('r','r'));t.done()
