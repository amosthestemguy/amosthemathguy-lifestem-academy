# made by exams/act/make.py from exams/act/src/08-05.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find $f(-1)$ and $f(5)$.
T(None,lambda A:((1-3)/2==-1),[])
# For which $x$ is $f(x)=1$?
T(None,lambda A:(-2+2*1.5==1),[])
# Find the average rate of change of $f$ from $x=-1$ to $x=6$.
T(None,lambda A:(Rational(-3-4,6+1)==-1),[])
# Is the function linear? Find its rule.\par\centerline{\begin{tabular}{c|cccc}$x$&1&3&5&7\\\hline$y$&10&16&22&28\end{tabular}}
T(None,lambda A:(all(3*u+7==v for u,v in [(1,10),(3,16),(5,22),(7,28)])),[])
# $f(x)=\begin{cases}x^2+1&\text{if }x<2\\3x-4&\text{if }x\geq2\end{cases}$\quad Find $f(-3)$ and $f(2)$.
T(None,lambda A:((-3)**2+1==10 and 3*2-4==2),[])
# Parking costs \$4 for the first hour or less, and \$3 for each hour after that. What do 5 hours cost?
T(None,lambda A:(4+3*4==16),[])
# Use the graph in this lesson: how many zeros does $f$ have? 
T('2 (at $-3$ and 4.5)',lambda A:(-2+2*1==0 and 1-2*.5==0),[])
# Find the average rate of change of $f(x)=x^2$ from $x=1$ to $x=5$. 
T('6',lambda A:((25-1)/4),[])
# A line passes through $(0,8)$ and $(2,2)$. Find $y$ when $x=5$. 
T('$-7$',lambda A:(8-3*5),[])
# $f(x)=2x$ if $x<0$, and $f(x)=x+5$ if $x\geq0$. Find $f(-3)+f(3)$. 
T('2',lambda A:(2*(-3)+3+5),[])
# Which rule fits the table?\par\centerline{\begin{tabular}{c|cccc}$x$&0&2&4&6\\\hline$y$&11&7&3&$-1$\end{tabular}}
T('$y=-2x+11$',lambda A:(all(-2*u+11==v for u,v in [(0,11),(2,7),(4,3),(6,-1)])),['$y=-4x+11$', '$y=2x+11$', '$y=-2x+7$'])
# The graph of $f$ is a line through $(1,4)$ and $(4,-2)$. For which $x$ is $f(x)=0$?
T('3',lambda A:(solve(4-2*(x-1),x)[0]),['6', '$-2$', '2'])
# $f(x)=\begin{cases}5&\text{if }x<1\\x^2-2&\text{if }x\geq1\end{cases}$\quad What is $f(1)$?
T('$-1$',lambda A:(1-2),['5', '4', '1'])
# A car's value falls from \$24{,}000 to \$15{,}000 in 6 years. What is the average rate of change, in dollars per year?
T('$-1{,}500$',lambda A:((15000-24000)/6),['$1{,}500$', '$-9{,}000$', '$-2{,}500$'])
# For which $x$ is $f(f(x))=3$?\par\centerline{\begin{tabular}{c|cccc}$x$&1&2&3&4\\\hline$f(x)$&4&1&2&3\end{tabular}}
T('1',lambda A:([q for q in (1,2,3,4) if {1:4,2:1,3:2,4:3}[{1:4,2:1,3:2,4:3}[q]]==3]==[1]),['2', '3', '4'])
# A plan costs \$12 for up to 3 GB, and \$5 for each GB above 3. What do 7 GB cost?
T('\\$32',lambda A:(12+5*4),['\\$35', '\\$47', '\\$20'])
# $f(x)=3x+c$ and $f(2)=11$. What is $f(-1)$?
T('2',lambda A:(3*(-1)+5),['5', '$-3$', '8'])
print('ok',N[0])
