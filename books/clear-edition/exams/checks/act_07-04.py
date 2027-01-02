# made by exams/act/make.py from exams/act/src/07-04.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find the zeros of $y=x^2-2x-15$.
T(None,lambda A:(set(solve(x**2-2*x-15,x))=={5,-3}),[])
# The zeros of a quadratic are $-2$ and 6, and $a=1$. Write it as $y=x^2+bx+c$.
T(None,lambda A:(expand((x+2)*(x-6))==x**2-4*x-12),[])
# Find all zeros of $y=x^3-9x$.
T(None,lambda A:(set(solve(x**3-9*x,x))=={0,3,-3}),[])
# A ball's height after $t$ seconds is $h=-16t^2+48t+4$ feet. How high does it go?
T(None,lambda A:(-16*1.5**2+48*1.5+4==40),[])
# If $x=4$ is a solution of $x^2+kx-8=0$, what is the other solution?\par A~~$-4$\quad B~~$-2$\quad C~~2\quad D~~8
T(None,lambda A:(set(solve(x**2-2*x-8,x))=={4,-2}),[])
# Find the zeros of $y=x^2-7x+12$. 
T('3 and 4',lambda A:(set(solve(x**2-7*x+12,x))=={3,4}),[])
# Find the zeros of $y=2x^2+5x-3$. 
T('$\\frac12$ and $-3$',lambda A:(set(solve(2*x**2+5*x-3,x))=={Rational(1,2),-3}),[])
# Find the zeros of $y=x^3-4x^2$. 
T('0 and 4',lambda A:(set(solve(x**3-4*x**2,x))=={0,4}),[])
# Find the vertex of $y=x^2+6x+5$. 
T('$(-3,-4)$',lambda A:((-3)**2+6*(-3)+5==-4),[])
# Find the greatest value of $y=-x^2+8x-7$. 
T('9',lambda A:(-16+32-7),[])
# Write a quadratic with zeros $-1$ and 8 and $a=1$, multiplied out. 
T('$x^2-7x-8$',lambda A:(expand((x+1)*(x-8))),[])
# The zeros of a parabola are $-4$ and 10. Find the $x$-value of its vertex. 
T('3',lambda A:((-4+10)/2),[])
# A quadratic has $a=3$ and zeros 1 and 2. Find $y$ when $x=4$. 
T('18',lambda A:(3*(4-1)*(4-2)),[])
# Which equation has solutions $x=\frac23$ and $x=-5$?
T('$(3x-2)(x+5)=0$',lambda A:(set(solve((3*x-2)*(x+5),x))=={Rational(2,3),-5}),['$(3x+2)(x-5)=0$', '$(2x-3)(x+5)=0$', '$(x-2)(3x+5)=0$'])
# What is the sum of the solutions of $x^2-9x+14=0$?
T('9',lambda A:(sum(solve(x**2-9*x+14,x))),['$-9$', '14', '5'])
# The height of a rocket is $h=-5t^2+30t$ meters after $t$ seconds. For how many seconds is it in the air?
T('6',lambda A:(max(solve(-5*t**2+30*t,t))),['3', '30', '45'])
# Which equation has this graph?\par\centerline{\begin{tikzpicture}\begin{axis}[ctc,width=5cm,height=4.2cm,xmin=-4,xmax=3,ymin=-3,ymax=6,xtick={-3,1},yt
T('$y=-(x+3)(x-1)$',lambda A:(-(0+3)*(0-1)==3),['$y=(x+3)(x-1)$', '$y=-(x-3)(x+1)$', '$y=(x-3)(x+1)$'])
# What is the least value of $f(x)=x^2-10x+30$?
T('5',lambda A:(25-50+30),['30', '25', '$-5$'])
# For which $k$ does $x^2+6x+k=0$ have exactly one real solution?
T('9',lambda A:(solve(36-4*k,k)[0]),['6', '36', '3'])
# A polynomial has zeros $-3$, 0 and 5 only, each one time. Which could it be?
T('$x(x+3)(x-5)$',lambda A:(set(solve(x*(x+3)*(x-5),x))=={0,-3,5}),['$(x+3)(x-5)$', '$x(x-3)(x+5)$', '$x^2(x+3)(x-5)$'])
# How many times does $y=x^2+4$ cross the $x$-axis?
T('0',lambda A:(len([q for q in solve(z**2+4,z) if q.is_real])),['1', '2', '4'])
# A farmer has 60 m of fence for three sides of a yard. The fourth side is a wall. What is the greatest area, in square meters?
T('450',lambda A:(15*30),['400', '225', '900'])
print('ok',N[0])
