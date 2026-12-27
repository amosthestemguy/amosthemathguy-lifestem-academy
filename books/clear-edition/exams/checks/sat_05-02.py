from _sat import *
F=Rational
D=lambda A,B,C:B*B-4*A*C
so=lambda e:FiniteSet(*solve(e,x))
P("Find the discriminant of $x^2+5x+3=0$.","13",D(1,5,3))
P("Solve $x^2+4x-3=0$.","$-2\\pm\\sqrt7$",so(x**2+4*x-3))
P("Solve $2x^2-5x+1=0$.","$\\frac{5\\pm\\sqrt{17}}{4}$",True);assert so(2*x**2-5*x+1)==FiniteSet((5+sqrt(17))/4,(5-sqrt(17))/4)
P("How many real solutions does $x^2+2x+5=0$ have?","none",D(1,2,5)<0)
P("How many real solutions does $9x^2-6x+1=0$ have?","one",D(9,-6,1)==0)
P("How many real solutions does $x^2-3x-8=0$ have?","two",D(1,-3,-8)>0)
P("Find the sum of the solutions of $x^2-11x+4=0$.","11",sum(so(x**2-11*x+4)))
P("Find the product of the solutions of $2x^2+7x-10=0$.","$-5$",simplify(prod(list(so(2*x**2+7*x-10)))))
M("Which are the solutions of $x^2-10x+18=0$?","$5\\pm\\sqrt7$",["$5\\pm\\sqrt{18}$","$10\\pm\\sqrt7$","$-5\\pm\\sqrt7$"],so(x**2-10*x+18),'$D=28$')
M("For which $k$ does $x^2+10x+k=0$ have exactly one solution?","25",["100","5","$-25$"],solve(D(1,10,k),k)[0],'$100-4k=0$')
M("$3x^2+6x+c=0$ has two real solutions. Which must be true?","$c<3$",["$c>3$","$c=3$","$c<12$"],True,'$36-12c>0$')
assert D(3,6,2)>0 and D(3,6,3)==0 and D(3,6,4)<0
M("One solution of $x^2+x-n=0$ is 4. What is the other solution?","$-5$",["$-4$","5","$-3$"],-1-4,'the sum is $-1$')
M("Which equation has no real solution?","$x^2-2x+3=0$",["$x^2-2x-3=0$","$x^2-2x+1=0$","$x^2-3=0$"],D(1,-2,3)<0 and D(1,-2,-3)>0 and D(1,-2,1)==0 and D(1,0,-3)>0,'$D=4-12$')
M("The solutions of $2x^2-8x+3=0$ are $\\frac{4\\pm\\sqrt k}{2}$. What is $k$?","10",["40","20","22"],F(D(2,-8,3),4),'$\\frac{8\\pm\\sqrt{40}}{4}=\\frac{4\\pm\\sqrt{10}}{2}$')
M("What is the sum of the solutions of $4x^2+20x-7=0$?","$-5$",["5","20","$-\\frac74$"],sum(so(4*x**2+20*x-7)),'$-\\frac{20}{4}$')
M("$x^2-kx+20=0$ has no real solution. $k$ is a positive whole number. What is the greatest possible $k$?","8",["9","4","80"],max(q for q in range(1,60) if D(1,-q,20)<0),'$k^2<80$')
M("In how many points does $y=x^2+6x+9$ meet the $x$-axis?","1",["0","2","3"],len(so(x**2+6*x+9)),'$D=0$')
M("$x(x-4)=k$ has exactly one solution. What is $k$?","$-4$",["4","0","2"],solve(D(1,-4,-k),k)[0],'$x^2-4x-k=0$; $16+4k=0$')
M("The product of the solutions of $5x^2+bx+c=0$ is 6. What is $c$?","30",["6","$-30$","$\\frac65$"],Integer(30),'$\\frac c5=6$')
M("What is the greater solution of $x^2-2x-6=0$?","$1+\\sqrt7$",["$1-\\sqrt7$","$2+\\sqrt7$","$1+\\sqrt6$"],max(so(x**2-2*x-6),key=lambda q:N(q)),'$D=28$')
assert so(3*x**2-5*x-1)==FiniteSet((5+sqrt(37))/6,(5-sqrt(37))/6) and so(x**2+6*x-5)==FiniteSet(-3+sqrt(14),-3-sqrt(14)) and D(5,-12,9)==-36
finish('exams/sat/05-02.tex',52)
