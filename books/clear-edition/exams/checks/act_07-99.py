# made by exams/act/make.py from exams/act/src/07-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# $(2x-5)(x+4)={}$?
T('$2x^2+3x-20$',lambda A:(expand((2*x-5)*(x+4))),['$2x^2-3x-20$', '$2x^2+13x-20$', '$2x^2-20$'])
# Which is a factor of $6x^2+7x-5$?
T('$2x-1$',lambda A:(expand((2*x-1)*(3*x+5))==6*x**2+7*x-5),['$2x+1$', '$3x-5$', '$6x-5$'])
# What are the solutions of $x^2-4x-7=0$?
T('$2\\pm\\sqrt{11}$',lambda A:(set(solve(x**2-4*x-7,x))=={2+sqrt(11),2-sqrt(11)}),['$2\\pm\\sqrt3$', '$4\\pm\\sqrt{11}$', '$-2\\pm\\sqrt{11}$'])
# If $\frac{3}{x}+\frac{1}{2x}=7$, what is $x$?
T('$\\frac12$',lambda A:(solve(3/x+1/(2*x)-7,x)[0]),['2', '$\\frac{4}{7}$', '$\\frac27$'])
# $(3a-2b)^2={}$?
T('$9a^2-12ab+4b^2$',lambda A:(expand((3*a-2*b)**2)==9*a**2-12*a*b+4*b**2),['$9a^2-4b^2$', '$9a^2+4b^2$', '$9a^2-6ab+4b^2$'])
# How many real solutions does $2x^2+3x+5=0$ have?
T('0',lambda A:(0 if 9-40<0 else 2),['1', '2', '3'])
# If $x^2-y^2=48$ and $x-y=6$, what is $x+y$?
T('8',lambda A:(48/6),['42', '54', '288'])
# What is the greatest value of $y=-2x^2+12x-10$?
T('8',lambda A:(-18+36-10),['3', '$-10$', '26'])
# A rectangle has area 60. Its length is 4 more than its width. What is its width?
T('6',lambda A:(max(solve(w**2+4*w-60,w))),['10', '$\\sqrt{60}$', '8'])
# For $x\neq3$, which equals $\dfrac{x^2+2x-15}{x-3}$?
T('$x+5$',lambda A:(cancel((x**2+2*x-15)/(x-3))),['$x-5$', '$x+3$', '$x^2+5$'])
# A quadratic has zeros 3 and $-5$. Which could it be?
T('$x^2+2x-15$',lambda A:(expand((x-3)*(x+5))),['$x^2-2x-15$', '$x^2+8x-15$', '$x^2-8x+15$'])
# If 2 is a solution of $x^2+bx+10=0$, what is the other solution?
T('5',lambda A:(10/2),['$-5$', '$-7$', '8'])
# What is the $y$-intercept of $y=(x+2)(x-3)(x-1)$?
T('6',lambda A:(2*(-3)*(-1)),['$-6$', '$-4$', '0'])
# For which $x$ is $\dfrac{x+4}{x^2-9}$ not defined?
T('3 and $-3$',lambda A:(set(solve(x**2-9,x))=={3,-3}),['3 only', '$-4$ only', '9 and $-9$'])
# $h=-16t^2+64t$ gives the height of a ball in feet after $t$ seconds. At what times is it 48 feet high?
T('1 and 3 seconds',lambda A:(set(solve(-16*t**2+64*t-48,t))=={1,3}),['2 seconds only', '0 and 4 seconds', '1 second only'])
# Which is equal to $\dfrac{2}{x}+\dfrac{3}{x+1}$?
T('$\\frac{5x+2}{x(x+1)}$',lambda A:(simplify(2/x+3/(x+1)-(5*x+2)/(x*(x+1)))==0),['$\\frac{5}{2x+1}$', '$\\frac{5}{x(x+1)}$', '$\\frac{5x+3}{x(x+1)}$'])
# What is the sum of the solutions of $2x^2-10x+3=0$?
T('5',lambda A:(sum(solve(2*x**2-10*x+3,x))),['$-5$', '10', '$\\frac32$'])
# $(x^2-3x+4)-(2x^2+x-1)={}$?
T('$-x^2-4x+5$',lambda A:(expand((x**2-3*x+4)-(2*x**2+x-1))),['$-x^2-2x+3$', '$x^2+4x-5$', '$-x^2-4x+3$'])
# The graph of a parabola passes through $(1,0)$, $(7,0)$ and $(4,-9)$. Which is its equation?
T('$y=(x-1)(x-7)$',lambda A:((4-1)*(4-7)==-9),['$y=(x+1)(x+7)$', '$y=-(x-1)(x-7)$', '$y=9(x-1)(x-7)$'])
print('ok',N[0])
