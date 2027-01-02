"""Practice tests of ap-calculus-ab, ap-calculus-bc and clep-calculus. X(codes, topic, question...) : codes 'A1a' = AB, Test 1, part a (no calculator); b = calculator.
A question can be in a test of more than one book. Topics are numbered as in the AP books; the CLEP number is found by cl().
R(codes, topic, question, answer, True): written question."""
from _ep import *
import _calc
J=lambda f0,a_,b_,v=x:simplify(Int(f0,(v,a_,b_)).doit())
dv=lambda f,at,n_=1:simplify(D(f,x,n_).subs(x,at))
CODE=[]
def X(codes,*q,**kw):T(*q,**kw);CODE.append(codes.split())
def R(codes,topic,q,ans,v):W(q,ans,v,topic);CODE.append(codes.split())
# ---------- Test 1 ----------
X('A1a C1a B1a','1.3',r'$\lm{x}{5}\dfrac{x^2-25}{x^2-4x-5}=$\tall',Q(5,3),['1','0','does not exist',r'\frac52'],lim((x**2-25)/(x**2-4*x-5),5),r'$\frac{x+5}{x+1}$ at 5')
X('A1a C1a B1a','1.7',r'$\lm{x}{\infty}\dfrac{4x-x^3}{2x^3+7}=$\tall',Q(-1,2),['2','0',r'-\infty',r'\frac12'],lim((4*x-x**3)/(2*x**3+7),oo),'Compare the highest powers.')
X('A1a C1a B1a','1.5',r'$f(x)=\begin{cases}\dfrac{\sin4x}{x},&x\ne0\\k,&x=0\end{cases}$ \quad For which $k$ is $f$ continuous at 0?',4,['0','1',r'\frac14','no value of $k$'],lim(sin(4*x)/x,0),r'$k$ must be the limit.')
X('A1a','1.6',r'Which line is a vertical asymptote of $y=\dfrac{x^2-9}{x^2-x-6}$?\tall','$x=-2$',['$x=3$','$x=2$','$y=1$'],'hand','The factor $x-3$ cancels.')
X('A1b C1b','1.8',r'\calc $f(x)=e^{-x}+x^3-3$ is continuous. In which interval must $f$ have a zero?',r'$(1,2)$',['$(0,1)$','$(2,3)$','$(3,4)$','$(-1,0)$'],[(exp(-x)+x**3-3).subs(x,q)>0 for q in(0,1,2,3,4)]==[False,False,True,True,True],'$f(1)<0<f(2)$')
X('A1a C1a B1a','2.2',r'$\lm{h}{0}\dfrac{\ln(3+h)-\ln3}{h}$ is\tall',Q(1,3),['0',r'\ln3','does not exist','3'],Q(1,3),r"$f'(3)$ for $f(x)=\ln x$")
X('A1a C1a','2.5',r"If $f(x)=2x^3-\dfrac{4}{\sqrt x}$, then $f'(1)$ is\tall",8,['4','6','-2','10'],dv(2*x**3-4/sqrt(x),1))
X('A1a C1a B1a','2.8',r"$f(3)=4$, $f'(3)=-2$, and $g(x)=\dfrac{f(x)}{x}$. Then $g'(3)$ is\tall",Q(-10,9),['-2',r'-\frac23',r'\frac{10}{9}',r'-\frac29'],Q(-2*3-4,9),r"$\frac{3f'(3)-f(3)}{9}$")
X('A1a C1a','2.9',r'The tangent line to $y=x\cos x$ at $x=0$ is','y=x',['y=1','y=-x','y=x+1','y=0'],same(dv(x*cos(x),0),1),'Slope $\\cos0-0\\sin0=1$')
X('A1b C1b B1b','2.3',r'\calc The number of visitors is $N(t)=200+45t\,e^{-0.1t}$, $t$ in hours. At $t=4$ the rate of change is about',F(D(200+45*t*exp(-t/10),t).subs(t,4),'visitors per hour',1),['30.2 visitors per hour','80.2 visitors per hour','4.5 visitors per hour','42.2 visitors per hour'],D(200+45*t*exp(-t/10),t).subs(t,4))
X('A1a C1a B1a','3.1',r"If $y=\sqrt{\cos x+3}$, then $\dydx$ at $x=\frac\pi2$ is",r'-\frac{\sqrt3}{6}',[r'\frac{\sqrt3}{6}',r'-\frac{1}{4\sqrt3}',r'-\sqrt3',r'-\frac12'],dv(sqrt(cos(x)+3),pi/2))
X('A1a C1a B1a','3.3',r'If $x^2y+y^2=12$, then $\dydx$ at $(1,3)$ is',Q(-6,7),['-1',r'\frac67',r'-\frac76',r'-\frac27'],-Q(2*3,1+6),r'$2xy+x^2y^\prime+2yy^\prime=0$')
X('A1a C1a','3.5',r'$\Ddx\big(x\arctan x\big)=$\tall',r'\arctan x+\frac{x}{1+x^2}',[r'\frac{1}{1+x^2}',r'\arctan x+\frac{1}{1+x^2}',r'\frac{x}{1+x^2}',r'\arctan x-\frac{x}{1+x^2}'],D(x*atan(x),x))
f1=x**3+x+sin(x)
X('A1b C1b B1b','3.4',r"\calc $f(x)=x^3+x+\sin x$ and $g=f^{-1}$. $f(1.2)\approx3.860$. Then $g'(3.860)$ is about",F(1/dv(f1,1.2),'',3),[F(dv(f1,1.2),'',3),'0.259','0.188','0.022'],1/dv(f1,1.2),r"$\frac{1}{f'(1.2)}$")
E(near(f1.subs(x,1.2),3.860))
X('A1a C1a B1a','4.2',r'A particle has the position $x(t)=t^3-9t^2+24t$. For $t\ge0$ it moves to the left when','$2<t<4$',['$t<3$','$t>4$','$0<t<2$','$t<2$ or $t>4$'],set(solve(D(t**3-9*t**2+24*t,t)))=={2,4},r'$v=3(t-2)(t-4)<0$')
X('A1a C1a','4.5',r'The linear approximation of $f(x)=x^4$ from $x=2$ gives $(2.01)^4\approx$','16.32',['16.08','16.04','16.64','16.16'],16+32*Q(1,100))
X('A1a C1a B1a','4.6',r'$\lm{x}{0}\dfrac{e^{2x}-1-2x}{x^2}=$\tall',2,['1','0','4','does not exist'],lim((exp(2*x)-1-2*x)/x**2,0),"L'Hospital two times")
X('A1b C1b','4.4',r'\calc A kite is 40 m high. The wind moves it away at 3 m/s, always 40 m high. How fast must the string get longer when 50 m of string is out?','1.8 m/s',['3 m/s','2.4 m/s','5 m/s','3.75 m/s'],3*Q(30,50)==Q(9,5),r'$x=30$, $z\,z^\prime=x\,x^\prime$')
X('A1b B1b','4.1',r"\calc The depth of a river is $D(t)=5+2\sin\dfrac{t}{4}$ m, $t$ in hours. How fast does it change at $t=9$?\tall",F(D(5+2*sin(t/4),t).subs(t,9),'m per hour',3),['0.389 m per hour','6.556 m per hour','-1.256 m per hour'],D(5+2*sin(t/4),t).subs(t,9))
X('A1a C1a B1a','5.1',r"$f(x)=x^3-x$ on $[0,2]$. The $c$ from the Mean Value Theorem is",r'\frac{2\sqrt3}{3}',['1',r'\frac{\sqrt3}{3}',r'\frac43',r'-\frac{2\sqrt3}{3}'],[q for q in solve(3*x**2-1-3,x) if q>0][0])
X('A1a C1a B1a','5.3',r"$f'(x)=\dfrac{(x+2)(x-5)}{x^2+1}$. $f$ has a relative maximum at\tall",'$x=-2$',['$x=5$','$x=0$','$x=-2$ and $x=5$','no $x$'],'hand',r"$f'$ changes from $+$ to $-$.")
X('A1a C1a','5.5',r"The graph of $y=x^3-6x^2+4x$ has a point of inflection at",'$x=2$',['$x=0$','$x=4$','no $x$','$x=0$ and $x=4$'],solve(D(x**3-6*x**2+4*x,x,2))==[2])
g1=r"\gr[ylabel={$y=f'(x)$}]{-1.6}{5.6}{-3.6}{3.6}{\addplot[domain=-1.6:5.6]{3-(x-2)^2*.9};}"
X('A1a C1a B1a','5.6',r"The graph of $f'$ is shown. For which $x$ is $f''(x)=0$?\newline"+g1,'$x=2$',['$x\\approx0.2$ and $x\\approx3.8$','$x=3$','$x=0$','no $x$'],'hand',r"$f''$ is the slope of the graph of $f'$.")
X('A1a C1a','5.4',r'The absolute maximum of $f(x)=x^3-3x^2+1$ on $[-1,3]$ is',1,['-3','3','5','0'],max((x**3-3*x**2+1).subs(x,q) for q in(-1,0,2,3)),'Compare $f(-1)=-3$, $f(0)=1$, $f(2)=-3$, $f(3)=1$.')
fp=exp(-x/3)*sin(2*x)-.3
z1=rt(fp,1.3)
X('A1b C1b B1b','5.3',r"\calc $f'(x)=e^{-x/3}\sin(2x)-0.3$ for $0<x<2$. $f$ has a relative maximum at",F(z1,'',3),['0.161','0.703','1.571','0.785'],z1,r"$f'$ changes from $+$ to $-$.")
E(near(rt(fp,.2),.161))
X('A1b C1b B1b','5.8',r'\calc A can without a top holds 500 cm$^3$. The radius that needs the least metal is about',F((500/pi)**Q(1,3),'cm',3),['4.301 cm','6.310 cm','12.616 cm','7.937 cm'],rt(D(pi*x**2+1000/x,x),5),r'$S=\pi r^2+\frac{1000}{r}$')
X('A1a C1a B1a','6.5',r"$g(x)=\dint_1^{2x}\dfrac{dt}{1+t^3}$. Then $g'(1)$ is\tall",Q(2,9),[r'\frac19',r'\frac12',r'\frac23','1'],Q(2,9),r"$g'(x)=\frac{2}{1+8x^3}$")
X('A1a C1a B1a','6.2',r'\tb{5}{x&1&3&4&8\\\hline f(x)&2&5&6&3} The trapezoidal sum with 3 intervals for $\dint_1^8f(x)\,dx$ is','30.5',['38','26','61','31.5'],7+Q(11,2)+18)
X('A1a C1a','6.7',r'$\dint\left(\sqrt x+\dfrac{2}{x^2}\right)dx=$\tall',r'\frac23x^{3/2}-\frac2x+C',[r'\frac{1}{2\sqrt x}-\frac{4}{x^3}+C',r'\frac32x^{3/2}-\frac2x+C',r'\frac23x^{3/2}+\frac{2}{x}+C',r'\frac23x^{3/2}-\frac{2}{3x^3}+C'],AD(sqrt(x)+2/x**2))
X('A1a C1a B1a','6.9',r'$\dint_0^{\pi/6}\cos^2x\sin x\,dx=$\tall',r'\frac{8-3\sqrt3}{24}',[r'\frac{3\sqrt3}{8}',r'\frac{\sqrt3-2}{6}',r'\frac{1}{24}',r'\frac{3\sqrt3-8}{24}'],J(cos(x)**2*sin(x),0,pi/6),r'$u=\cos x$: $-\frac{u^3}{3}$')
X('A1a','6.10',r'$\dint_0^2\dfrac{x^2+3}{x+1}\,dx=$\tall',r'4\ln3',[r'4\ln3-2',r'\frac{14}{3}\ln3','4'],J((x**2+3)/(x+1),0,2),r'Divide: $x-1+\frac{4}{x+1}$')
X('A1b C1b B1b','6.8',r"\calc $f'(x)=\sqrt{x^3+2}$ and $f(0)=-1$. Then $f(2)$ is about",F(-1+NI(sqrt(x**3+2),0,2),'',3),['3.162','3.873','2.162','3.858'],-1+NI(sqrt(x**3+2),0,2),r'$-1+\int_0^2f^\prime(x)\,dx$') 
X('A1b C1b','6.6',r"\calc $g(x)=\dint_0^x\cos(t^2)\,dt$ for $0\le x\le2$. The largest value of $g$ is about\tall",F(NI(cos(x**2),0,sqrt(pi/2)),'',3),['1.253','0.461','1.000','0.905'],NI(cos(x**2),0,sqrt(pi/2)),r'$g^\prime=0$ at $x=\sqrt{\pi/2}$')
X('A1a B1a','7.4',r"$\dydx=\dfrac{2x}{y}$ and $y(1)=3$. Then $y(2)$ is\tall",r'\sqrt{15}',['\\sqrt{13}','5',r'\sqrt{12}'],sqrt(2*4+7),r'$y^2=2x^2+7$')
s1=r'\slopes[.5]{-3}{3}{-3}{3}{\x-\y}{}'
X('A1a','7.2',r'Which equation belongs to this slope field?\newline'+s1,r'\dydx=x-y',[r'\dydx=x+y',r'\dydx=xy',r'\dydx=y-x'],'hand','The slope is 0 on the line $y=x$, and positive to the right of it.')
X('A1a','7.1',r"For which $k$ is $y=kx^2$ a solution of $xy'-y=4x^2$?",4,['2','8',r'\frac43'],solve(2*k-k-4,k)[0])
X('A1b C1b','7.5',r'\calc A city grows at a rate proportional to its size. It has 40,000 people in 2010 and 52,000 in 2020. The model gives for 2035 about',F(40000*1.3**2.5,'people',0),['70,000 people','67,600 people','82,500 people','87,880 people'],True,r'$40{,}000\cdot1.3^{2.5}$')
E(abs(40000*1.3**2.5-77076)<.5)
X('A1a C1a B1a','8.1',r'The average value of $f(x)=\dfrac{1}{x}$ on $[1,e^2]$ is\tall',r'\frac{2}{e^2-1}',['2',r'\frac{1}{e^2-1}',r'\frac{2}{e^2}',r'\frac{e^2-1}{2}'],J(1/x,1,e**2)/(e**2-1))
X('A1a','8.6',r'The base of a solid is the region under $y=e^x$, $0\le x\le1$. Cross sections perpendicular to the $x$-axis are squares. The volume is',r'\frac{e^2-1}{2}',['e-1',r'\frac{\pi(e^2-1)}{2}','(e-1)^2'],J(exp(2*x),0,1))
q0=rt(4*sin(x)-x**2,1.9)
X('A1b C1b B1b','8.4',r'\calc The area enclosed by $y=4\sin x$ and $y=x^2$ is about',F(NI(4*sin(x)-x**2,0,q0),'',3),['1.934','2.411','6.832','5.420'],NI(4*sin(x)-x**2,0,q0),r'They meet at $x\approx1.934$.')
E(near(q0,1.934) or print(q0))
X('A1b C1b','8.2',r'\calc A particle has $v(t)=t^2-5\cos t$, $0\le t\le3$, and $x(0)=2$. Its position at $t=3$ is about',F(2+NI(t**2-5*cos(t),0,3),'',3),['8.294','13.950','11.950','11.706'],2+NI(t**2-5*cos(t),0,3))
X('A1b','8.8',r'\calc The region enclosed by $y=4\sin x$ and $y=x^2$ turns around the $x$-axis. The volume is about',F(pi*NI(16*sin(x)**2-x**4,0,q0),'',3),['37.905','17.063','44.360'],pi*NI(16*sin(x)**2-x**4,0,q0))
# more questions of the CLEP Test 1
X('C1a','3.7',r"If $f(x)=x^2e^x$, then $f''(0)$ is",2,['0','1','4','3'],dv(x**2*exp(x),0,2))
X('C1a','5.8',r'A farmer has 80 m of fence for three sides of a rectangle. A river is the fourth side. The largest area is',r'800 m$^2$',[r'400 m$^2$',r'1600 m$^2$',r'600 m$^2$','711 m$^2$'],(x*(80-2*x)).subs(x,20)==800)
X('C1a','6.4',r'$\dint_0^5f\,dx=9$ and $\dint_3^5f\,dx=-2$. Then $\dint_0^3f\,dx$ is\tall',11,['7','-11','-7','-18'],11)
X('C1a','6.3',r'$\lm{n}{\infty}\displaystyle\sum_{k=1}^n\sqrt{\frac{4k}{n}}\cdot\frac4n=$\tall',Q(16,3),[r'\frac83','8','4',r'\frac{32}{3}'],J(sqrt(x),0,4),r'$\int_0^4\sqrt x\,dx$')
X('C1b','6.9',r'\calc $\dint_0^1\dfrac{\arctan x}{1+x^2}\,dx$ is about\tall',F(pi**2/32,'',3),['0.617','0.393','0.785','0.161'],NI(atan(x)/(1+x**2),0,1),r'$u=\arctan x$: $\frac{(\pi/4)^2}{2}$')
X('C1b','8.3',r'\calc Water flows into a tank at $9-e^{0.4t}$ liters per minute. How much flows in from $t=0$ to $t=5$?',F(NI(9-exp(.4*t),0,5),'liters',2),['1.61 liters','45.00 liters','38.61 liters','26.53 liters'],NI(9-exp(.4*t),0,5))
X('C1b','8.5',r'\calc The curves $x=y^2$ and $x=6-y$ enclose a region. Its area is about',F(J(6-y-y**2,-3,2,y),'',3),['7.333','13.500','15.625','6.167'],J(6-y-y**2,-3,2,y),'With $dy$ from $-3$ to 2')
X('C1b','8.1',r'\calc The temperature is $T(t)=18+7\sin\dfrac{\pi t}{12}$ degrees, $t$ in hours. The average from $t=0$ to $t=6$ is about\tall',F(18+14/pi,'degrees',2),['25.00 degrees','21.50 degrees','22.95 degrees','20.23 degrees'],NI(18+7*sin(pi*t/12),0,6)/6)
X('C1b','5.2',r"\calc How many critical points has $f(x)=\sin(x^2)-x$ for $0<x<2$?",2,['1','3','0','4'],len([1 for i in range(1,2000) if (2*(i/1000)*mp.cos((i/1000)**2)-1)*(2*((i+1)/1000)*mp.cos(((i+1)/1000)**2)-1)<0]))
X('C1b','4.3',r'\calc A round oil spot grows by 30 m$^2$ per minute. When its area is 500 m$^2$, the radius grows at about',F(30/(2*pi*sqrt(500/pi)),'m per minute',3),['2.378 m per minute','0.757 m per minute','0.060 m per minute','0.030 m per minute'],30/(2*pi*sqrt(500/pi)))
exec(open(os.path.dirname(os.path.abspath(__file__))+'/_calctests2.py').read())
exec(open(os.path.dirname(os.path.abspath(__file__))+'/_calctests3.py').read())
cl=lambda z_:{'7.5':'7.1',**{f'8.{i}':f'7.{i+1}' for i in range(1,6)}}.get(z_,z_)
def part(code,seed,wr=False):
    r_=[(q if code[0]!='C' else q[:4]+(cl(q[4]),)) for q,c_ in zip(_calc.L,CODE) if code in c_]
    if wr:return parts(fmt(lay(r_,seed,'q'))),len(r_)
    random.Random(seed).shuffle(r_);return fmt(lay(r_,seed,'q',five=code[0]=='C')),len(r_)
NEED={'A':(29,13,2,4),'C':(27,17),'B':(29,13,2,4)}
def tests(book,B_,intro):
    o=['\\input{exams/calculus/tools}'+intro]
    for n_ in '12':
        o.append('\\backpart{Practice Test %s}\\startexam{t%s}'%(n_,n_))
        H=(('a','Section 1: 27 questions, 50 minutes, no calculator'),('b','Section 2: 17 questions, 40 minutes, graphing calculator')) if B_=='C' else (('a','Multiple Choice, Part A: 29 questions, 62 minutes, no calculator'),('b','Multiple Choice, Part B: 13 questions, 38 minutes, graphing calculator'))
        for (c_,h_),k_ in zip(H,NEED[B_]):
            q_,g_=part(B_+n_+c_,int(n_)*10+ord(c_)+ord(B_)*3)
            if g_!=k_:say(book,'Test',n_,c_,'has',g_,'needs',k_)
            o+=['\\fsub{%s}'%h_,'\\begin{multicols}{2}\\raggedcolumns']+q_+['\\end{multicols}']
        if B_!='C':
            for c_,h_,k_ in(('f','Written Questions, Part A: 2 questions, 30 minutes, graphing calculator',2),('g','Written Questions, Part B: 4 questions, 60 minutes, no calculator',4)):
                q_,g_=part(B_+n_+c_,1,True)
                if g_!=k_:say(book,'Test',n_,c_,'has',g_,'needs',k_)
                o+=['\\clearpage'+('\\startexam{w%s}'%n_ if c_=='f' else '')+'\\fsub{%s}'%h_]+q_
    for n_ in '12':
        o.append('\\backpart{Answers: Practice Test %s}The colored number is the topic to study again.\\par\\vspace{6pt}\\showanswers{t%s}'%(n_,n_))
        if B_!='C':o.append('\\fsub{Written answers and points: Practice Test %s}\\showanswers{w%s}'%(n_,n_))
    os.makedirs(ROOT+'exams/books/'+book,exist_ok=True);put('exams/books/'+book+'/tests.tex','\n'.join(o)+'\n')
RULE=r"""{\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}p{2.1in}>{\centering\arraybackslash}p{.9in}>{\centering\arraybackslash}p{.9in}>{\raggedright\arraybackslash}p{2.1in}@{}}\toprule
\textbf{Part}&\textbf{Questions}&\textbf{Minutes}&\textbf{Calculator}\\\midrule
%s\bottomrule\end{tabular}}\par\vspace{8pt}
"""
AP=r"""\fronthead{Two Full Practice Tests}
Each test has the same parts, the same number of questions and the same minutes as the exam. The shares of the units are close to those of the exam. Every question is our own. Sit in a quiet room and use a timer. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
"""+RULE%(r"""Multiple choice, Part A&29&62&none\\
Multiple choice, Part B&13&38&graphing calculator, radian mode\\
Written questions, Part A&2&30&graphing calculator, radian mode\\
Written questions, Part B&4&60&none\\""")+r"""Take Test 1 before you begin the book. Take Test 2 one week before the exam.
\fsub{Count your points}
Multiple choice: 1 point for each right answer, 42 in all. Written: 9 points for each question, 54 in all. Each half is 50\% of the exam. To see your percent: $50\times\frac{\text{right}}{42}+50\times\frac{\text{written points}}{54}$. This number only shows you where you are. It is not an AP score.
\fsub{In the written answers}
Show the set-up before a calculator value: write the integral, the derivative or the equation. Give calculator values with three decimal places. Give units when the problem has units. Write a reason as a full sentence."""
CL=r"""\fronthead{Two Full Practice Tests}
Each test has the same sections, the same number of questions and the same minutes as the exam. The shares of limits, derivatives and integrals are close to those of the exam. Every question is our own. Sit in a quiet room and use a timer. Do the questions you know first. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
"""+RULE%(r"""Section 1&about 27&50&none\\
Section 2&about 17&40&online graphing calculator (TI-84 Plus CE), radian mode\\""")+r"""Take Test 1 before you begin the book. Take Test 2 one week before the exam. Most questions on the exam have five choices, as these do. For a few, you type a number. After each test, count the right answers and write down the topics you missed."""
if __name__=='__main__':
    tests('ap-calculus-ab','A',AP);tests('clep-calculus','C',CL)
    if any('B1a' in c_ for c_ in CODE) and '9.' in ''.join(q[4] for q in _calc.L):tests('ap-calculus-bc','B',AP)
    print(len(_calc.L),'questions in the pool,',_calc.bad,'PROBLEMS')
