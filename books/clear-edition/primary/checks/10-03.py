from _ch09_12 import *
t=T('10-03');D,E,R=alg(t);a,b,m,n,p,q,x,y=[D[c] for c in 'abmnpqxy']
E(1,3*a*4*b,'12ab');E(2,2*x*5*x,'10x^2');E(3,5*m*2*n,'10mn');E(4,12*a*b/(3*a),'4b');E(5,15*x**2/(3*x),'5x');E(6,6*x+9,'3(2x+3)');E(7,4*x+8,'4(x+2)');E(8,10*a-15*b,'5(2a-3b)');E(9,x**2+4*x,'x(x+4)');E(10,12*x**2-8*x,'4x(3x-2)');E(11,a/2+a/4,r'\dfrac{3a}{4}');E(12,2*x/3-x/4,r'\dfrac{5x}{12}')
t.world(5*2*5*3)
R(1,2*x*4*y,'8xy');R(2,(5*y+20)/5,'y+4');R(3,6*a*3*b,'18ab');R(4,4*p*3*q,'12pq');R(5,2*x*7*x,'14x^2');R(6,20*p*q/(4*p),'5q');R(7,18*x*y/(6*y),'3x');R(8,3*y+12,'3(y+4)');R(9,14*a-21,'7(2a-3)');R(10,a*b+5*a,'a(b+5)');R(11,6*p**2-9*p,'3p(2p-3)');R(12,x/3+x/6,r'\dfrac{x}{2}');R(13,3*y/4-y/2,r'\dfrac{y}{4}');R(14,3*x*2*x,'6x^2');assert '96' in t.p[13][1] and 12*8==96
t.done()
# grids rows by columns: touch 2x3, ex1 3x4, ex2 2x5, pr1 2x4. Rectangles are not to scale (x is unknown).
