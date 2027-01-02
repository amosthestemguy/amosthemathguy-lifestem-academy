from _sat import *
F=Rational
def mt(l,r_,**kw):
    d=expand(l-r_);return solve(Poly(d,x).coeffs(),dict=True)
def fac(s,e):
    u=one(s.strip('$'));return expand(u-e)==0
P("Factor $x^2-64$.","$(x-8)(x+8)$",x**2-64)
P("Factor $25x^2-1$.","$(5x-1)(5x+1)$",25*x**2-1)
P("Factor $x^2-14x+49$.","$(x-7)^2$",x**2-14*x+49)
P("Factor $2x^2-18$ completely.","$2(x-3)(x+3)$",2*x**2-18)
P("$x^2+kx+36$ is a perfect square and $k>0$. Find $k$.","12",2*sqrt(36))
P("$(x+3)(x-8)=x^2+bx-24$ for all $x$. Find $b$.","$-5$",expand((x+3)*(x-8)).coeff(x))
P("$x^2-y^2=45$ and $x+y=9$. Find $x-y$.","5",F(45,9))
P("$x^2+8x+3=(x+4)^2+q$ for all $x$. Find $q$.","$-13$",expand(x**2+8*x+3-(x+4)**2))
M("Which is equal to $16a^2-9b^2$?","$(4a-3b)(4a+3b)$",["$(4a-3b)^2$","$(8a-3b)(2a+3b)$","$(16a-9b)(a+b)$"],16*a**2-9*b**2,'$(4a)^2-(3b)^2$')
M("Which is equal to $(2x-5)^2$?","$4x^2-20x+25$",["$4x^2-25$","$4x^2+25$","$4x^2-10x+25$"],(2*x-5)**2,'the middle term is $2\\cdot2x\\cdot(-5)$')
M("$(x+a)^2=x^2+22x+121$ for all $x$. What is $a$?","11",["22","$-11$","60.5"],Integer(11) if expand((x+11)**2)==x**2+22*x+121 else 0,'half of 22')
M("$(3x+k)(x-2)=3x^2+x-14$ for all $x$. What is $k$?","7",["$-7$","5","1"],mt((3*x+k)*(x-2),3*x**2+x-14)[0][k],'$-2k=-14$')
M("$m+n=10$ and $mn=21$. What is $m^2+n^2$?","58",["100","79","121"],100-42,'$100-2\\cdot21$')
M("$\\frac{4x+3}{x-2}=4+\\frac{A}{x-2}$ for $x\\ne2$. What is $A$?","11",["3","$-5$","5"],simplify(4*x+3-4*(x-2)),'$4x+3=4x-8+A$')
M("$5x^3-20x$ is equal to","$5x(x-2)(x+2)$",["$5x(x-4)$","$5x(x-2)^2$","$5(x-2)(x+2)$"],5*x**3-20*x,'take out $5x$ first')
M("$ax^2+bx+c=(2x-3)(4x+1)+5$ for all $x$. What is $a+b+c$?","0",["5","$-5$","2"],((2*x-3)*(4*x+1)+5).subs(x,1),'put in $x=1$: $(-1)(5)+5$')
M("$x^2-12x+k=(x-p)^2$ for all $x$. What is $k-p$?","30",["42","24","36"],36-6,'$p=6$, $k=36$')
M("Which is a factor of $x^4-81$?","$x^2+9$",["$x+9$","$x-9$","$x^2+3$"],True,'$(x^2-9)(x^2+9)$')
assert rem(x**4-81,x**2+9,x)==0 and all(rem(x**4-81,q,x)!=0 for q in(x+9,x-9,x**2+3))
M("$(ax+2)(bx+5)=6x^2+cx+10$ for all $x$, and $a+b=5$. Which is a possible value of $c$?","19",["17","11","25"],True,'$a=3$, $b=2$: $15+4$ (or 16 with $a=2$, $b=3$)')
assert {5*u+2*w for u in range(1,6) for w in range(1,6) if u*w==6 and u+w==5}=={19,16}
M("If $x+\\frac1x=5$, what is $x^2+\\frac1{x^2}$?","23",["25","27","24"],25-2,'square: $x^2+2+\\frac1{x^2}=25$')
assert mt((2*x+a)*(3*x-5),6*x**2-x-15)[0][a]==3 and ((3*x-2)*(x+5)-4*x).subs(x,1)==2 and 7**2+2**2==53
finish('exams/sat/04-07.tex',47)
