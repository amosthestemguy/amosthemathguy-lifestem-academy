from _sat import *
s1=lambda e,v=x:solve(e,v)[0]
def cnt(l,r_):
    d=expand(l-r_);return 'infinitely many' if d==0 else 'none' if d.coeff(x)==0 else 'one'
for q,l,r_ in [("2x+3=2x+5",2*x+3,2*x+5),("7x=3x",7*x,3*x),("5(x-1)=5x-5",5*(x-1),5*x-5),("x+6=6-x",x+6,6-x),("3(2x+1)=6x",3*(2*x+1),6*x),("8-2x=-2(x-4)",8-2*x,-2*(x-4))]:
    w=cnt(l,r_);P(f"How many solutions does ${q}$ have?",w,True)
def nos(l,r_,u,v):   # value of u that makes the coefficients equal
    d=expand(l-r_);z0=solve(d.coeff(x),u);assert z0==[v] and d.subs(x,0).subs(u,v)!=0,(l,r_);return v
def inf(l,r_,u,v):
    d=expand(l-r_).subs(u,v);assert expand(d)==0;return v
P("For which $k$ does $kx+1=4x+9$ have no solution?","4",nos(k*x+1,4*x+9,k,4))
P("For which $c$ is $2x+c=2(x+7)$ true for all $x$?","14",inf(2*x+c,2*(x+7),c,14))
P("For which $a$ does $3(ax+1)=12x-5$ have no solution?","4",nos(3*(a*x+1),12*x-5,a,4))
M("Which equation has no solution?","$3x-1=3x+1$",["$3x=x$","$3x-1=1-3x$","$3x-3=3(x-1)$"],True,'same coefficients, different constants')
assert [cnt(*q) for q in((3*x-1,3*x+1),(3*x,x),(3*x-1,1-3*x),(3*x-3,3*(x-1)))]==['none','one','one','infinitely many']
M("Which equation is true for every value of $x$?","$2(x+4)-x=x+8$",["$2(x+4)=2x+4$","$2x+8=x+8$","$2(x+4)=x+8$"],True,'the left side is $x+8$')
assert [cnt(*q) for q in((2*(x+4)-x,x+8),(2*(x+4),2*x+4),(2*x+8,x+8))]==['infinitely many','none','one']
M("$5x+3=bx+3$ has exactly one solution. Which value can $b$ \\emph{not} have?","5",["3","0","$-5$"],Integer(5),'with $b=5$ both sides are the same')
M("$\\frac12(8x+6)=kx+3$ has infinitely many solutions. What is $k$?","4",["8","2","3"],inf((8*x+6)/2,k*x+3,k,4),'the left side is $4x+3$')
M("$px-7=3(x+2)+2x$ has no solution. What is $p$?","5",["3","2","$-5$"],nos(p*x-7,3*(x+2)+2*x,p,5),'the right side is $5x+6$')
M("How many solutions does $4(x-1)-3x=x+4$ have?","0",["1","2","infinitely many"],True,'$x-4=x+4$ is false')
assert cnt(4*(x-1)-3*x,x+4)=='none'
M("$ax+b=6(x-2)$ has infinitely many solutions. What is $a+b$?","$-6$",["4","18","$-2$"],6-12,'$a=6$, $b=-12$')
M("How many solutions does $0.5x+2=\\frac{x+4}{2}$ have?","infinitely many",["0","1","2"],True,'the right side is $0.5x+2$')
assert cnt(x/2+2,(x+4)/2)=='infinitely many'
M("$2(kx-3)=8x-6$ has more than one solution. What is $k$?","4",["8","2","3"],inf(2*(k*x-3),8*x-6,k,4),'more than one means all')
M("$7x-c=7x+5$ has no solution. Which must be true?","$c\\ne-5$",["$c=-5$","$c\\ne5$","$c=0$"],True,'$-c$ and 5 must differ')
M("$-3(x+t)=9-3x$ has infinitely many solutions. What is $t$?","$-3$",["3","9","$-27$"],inf(-3*(x+t),9-3*x,t,-3),'$-3t=9$')
assert inf(Rational(2,3)*(9*x-6)+r*x,10*x-4,r,4)
finish('exams/sat/01-04.tex',14)
