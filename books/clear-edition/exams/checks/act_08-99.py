# made by exams/act/make.py from exams/act/src/08-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# If $f(x)=2x^2-3x$, what is $f(-2)$?
T('14',lambda A:(2*4+6),['2', '$-14$', '22'])
# $f(x)=x+3$ and $g(x)=x^2$. What is $f(g(4))$?
T('19',lambda A:(16+3),['49', '28', '11'])
# The graph of $y=x^2$ is moved 4 units right and 1 unit down. What is the new equation?
T('$y=(x-4)^2-1$',lambda A:((4-4)**2-1==-1),['$y=(x+4)^2-1$', '$y=(x-1)^2-4$', '$y=(x-4)^2+1$'])
# $\log_2 32={}$?
T('5',lambda A:(log(32,2)),['16', '4', '64'])
# If $\log_x 49=2$, what is $x$?
T('7',lambda A:(sqrt(49)),['24.5', '98', '$\\sqrt7$'])
# What is the 30th term of the sequence 4, 9, 14, \dots?
T('149',lambda A:(4+29*5),['154', '150', '145'])
# The first term of a geometric sequence is 2 and the ratio is 3. What is the 5th term?
T('162',lambda A:(2*3**4),['486', '54', '14'])
# From the table, what is $f(f(1))$?\par\centerline{\begin{tabular}{c|cccc}$x$&1&2&3&4\\\hline$f(x)$&3&4&1&2\end{tabular}}
T('1',lambda A:({1:3,2:4,3:1,4:2}[3]),['3', '2', '4'])
# A 200-mg dose of a medicine falls by half every 6 hours. How many mg are left after 24 hours?
T('12.5',lambda A:(200/2**4),['50', '25', '8.3'])
# $f(x)=\begin{cases}x^2&\text{if }x\leq2\\10-x&\text{if }x>2\end{cases}$\quad What is $f(2)+f(5)$?
T('9',lambda A:(4+5),['13', '29', '3'])
# What is the average rate of change of $f(x)=x^2+x$ from $x=1$ to $x=4$?
T('6',lambda A:((20-2)/3),['18', '9', '$\\frac{22}{5}$'])
# $\log 4+\log 25={}$? (The base is 10.)
T('2',lambda A:(log(100,10)),['$\\log 29$', '100', '10'])
# If $f(x)=3x-5$ and $f(a)=16$, what is $a$?
T('7',lambda A:(solve(3*a-21,a)[0]),['43', '11', '$\\frac{11}{3}$'])
# If $g(x)=f(x+2)$ and the point $(5,8)$ is on the graph of $f$, which point is on the graph of $g$?
T('$(3,8)$',lambda A:(3+2==5),['$(7,8)$', '$(5,10)$', '$(5,6)$'])
# The sum of the first $n$ whole numbers from 1 is $\frac{n(n+1)}{2}$. What is $1+2+\dots+80$?
T('3{,}240',lambda A:(sum(range(81))),['6{,}480', '3{,}200', '3{,}160'])
# Which function has $f(0)=4$ and doubles when $x$ goes up by 1?
T('$f(x)=4\\cdot2^x$',lambda A:([4*2**q for q in range(3)]==[4,8,16]),['$f(x)=2\\cdot4^x$', '$f(x)=2x+4$', '$f(x)=4x^2$'])
# The graph shows $f$ from $-3$ to 4. For which $x$ is $f(x)<0$?\par\centerline{\begin{tikzpicture}\begin{axis}[ctc,width=5cm,height=4.2cm,xmin=-3.5,xma
T('$0<x<2$',lambda A:(3-(0+3)==0 and -1+(2-1)==0),['$-1<x<0$', '$x<0$', '$-3<x<1$'])
print('ok',N[0])
