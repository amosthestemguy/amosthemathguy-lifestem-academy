from _c0104 import *
t=T('03-04'); P,E=t.P,t.E; a,b,c,x,e=symbols('a b c x e'); h=Rational(1,2)
def idt(f):
    s=[z for z in solve(expand(f(a,e)-a),e) if not z.has(a)]; assert len(s)==1 and expand(f(s[0],a)-a)==0; return s[0]
def inv(f,v): s=solve(f(v,x)-idt(f),x); assert len(s)==1 and expand(f(s[0],v)-idt(f))==0; return s[0]
com=lambda f:expand(f(a,b)-f(b,a))==0; ass=lambda f:expand(f(f(a,b),c)-f(a,f(b,c)))==0
f=lambda a,b:3*a-b+1
E(1,f(4,2));E(2,f(-2,5));f=lambda a,b:a*b+2;E(3,f(2,3),f(f(2,3),4));f=lambda a,b:2*a+b;E(4,solve(f(x,5)-17)[0]);E(5,f(1,3),f(3,1));assert not com(f) and not ass(f)
E(7,f(f(1,2),3),f(1,f(2,3)));g=lambda a,b:a+b+4;assert com(g);E(6,a+b+4);g=lambda a,b:a+b-2;assert ass(g);E(8,expand(g(g(a,b),c)))
m,n=symbols('m n');E(9,8,2*(2*m*n+m+n)+1);assert expand((2*m+1)*(2*n+1)-2*(2*m*n+m+n)-1)==0
g=lambda a,b:a+b-4;E(10,idt(g));E(11,inv(g,7));g=lambda a,b:a+b+a*b;E(12,idt(g),inv(g,3));s=solve(g(a,x),x)[0];E(13,s,solve(denom(together(s)))[0]);g=lambda a,b:a*b/3;E(14,idt(g),inv(g,Integer(6)))
M=[[i*j%5 for j in range(1,5)] for i in range(1,5)];tb=[re.sub(r'\\textbf','',r).split('&') for r in re.findall(r'\d&\\?[\\textbf\d]+&[^\\]*(?:\\textbf\d[^\\]*)?',t.ex[14][1]+t.s[t.s.index(r'$\ast$&1&2&3&4'):])]
z=t.s[t.s.index(r'$\ast$&1&2&3&4\\\hline')+len(r'$\ast$&1&2&3&4\\\hline'):];z=z[:z.index(r'\end{tab')].replace(r'\textbf','');assert [[int(v) for v in r.split('&')][1:] for r in z.split(r'\\')]==M
assert M[2][1]==1 and M==[list(r) for r in zip(*M)] and M[0]==[1,2,3,4];t.hand([15]);t.W(5,1,4)
assert (3+2)%4==1 and (3+1)%4==0
f=lambda a,b:2*a+3*b;P(1,f(5,1));P(2,f(1,-4));P(3,(-3)**2-4);P(4,6-1+6);f=lambda a,b:a+3*b;P(5,f(2,f(1,2)));P(6,solve(3*x+4-19)[0]);P(7,3,-3,'No');P(8,'Yes');f=lambda a,b:Rational(1,2)*(a+b);P(9,f(f(2,4),6),f(2,f(4,6)),'no')
S={-1,0,1};assert not {i+j for i in S for j in S}<=S and {i*j for i in S for j in S}<=S;P(10,'Addition: no','Multiplication: yes')
P(11,idt(lambda a,b:a+b+6));g=lambda a,b:a+b-5;P(12,idt(g),inv(g,8));P(13,inv(lambda a,b:a+b-1,-3));g=lambda a,b:a+b+2*a*b;P(14,idt(g),inv(g,1));P(15,solve(denom(together(solve(g(a,x),x)[0])))[0]);g=lambda a,b:a*b/5;P(16,idt(g),inv(g,Integer(10)));P(17,M[1].index(3)+1);t.done()
