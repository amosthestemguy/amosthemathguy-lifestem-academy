"""Mixed Review of chapter 7. The automatic review leaves out problems with braces, so this one is written by hand."""
from _alg import *
import _alg as A
cs=lambda *u:'$\\begin{cases}'+'\\\\ '.join(u)+'\\end{cases}$'
S=lambda *e:{(u[x],u[y]) for u in solve(e,[x,y],dict=True)}
def R(tp,q,a,v):P(q+'\\enspace{\\footnotesize\\sffamily\\color{side}('+tp+')}',a,v)
R('7.2','Solve: '+cs('4x+y=5','2x-3y=13'),'$(2,-3)$',S(4*x+y-5,2*x-3*y-13)=={(2,-3)})
R('6.1','Solve $x^2+4x-21=0$.','$3$ or $-7$',{3,-7})
R('7.3','Solve: '+cs('y=x^2-4','y=3x'),'$(4,12)$ and $(-1,-3)$',S(y-x**2+4,y-3*x)=={(4,12),(-1,-3)})
R('5.1','Multiply $(2-i)(5+3i)$.','$13+i$',expand((2-I)*(5+3*I)))
R('7.1','Solve: '+cs('y=4x-3','2x+3y=5'),'$(1,1)$',S(y-4*x+3,2*x+3*y-5)=={(1,1)})
R('4.4',r'Solve $|x-2|\leq5$.',r'$-3\leq x\leq7$','hand')
R('7.4','Is $(2,-1)$ a solution? '+cs(r'x+2y\leq0','y>x-4'),'yes',2-2<=0 and -1>2-4)
R('3.5','Factor $3x^2+10x-8$.','$(3x-2)(x+4)$',3*x**2+10*x-8)
R('7.2','How many solutions? '+cs('x-2y=3','-2x+4y=5'),'none',3*-2!=5)
R('6.4',r'Solve $\sqrt{x+5}=x-1$.','$x=4$',solve(sqrt(x+5)-x+1)[0])
R('7.3','Solve: '+cs('x^2+y^2=50','y=x'),'$(5,5)$ and $(-5,-5)$',S(x**2+y**2-50,y-x)=={(5,5),(-5,-5)})
R('2.5','Evaluate $8^{-2/3}$.',r'$\frac14$',Rational(1,4))
R('7.2','Two numbers have sum 31 and difference 9. Find them.','20 and 11',20+11==31 and 20-11==9)
R('3.7',r'Simplify $\dfrac{x^2-16}{3x-12}$.',r'$\frac{x+4}{3}$',(x+4)/3)
R('7.1','Solve: '+cs('x=2y+1','3x-6y=3'),'infinitely many solutions','hand')
R('5.4','Find the coefficient of $x^3$ in $(x+2)^5$.','40',expand((x+2)**5).coeff(x,3))
R('7.3','The product of two positive numbers is 48. One is 2 more than the other. Find them.','6 and 8',6*8==48)
R('6.2','Solve $x^2-2x-5=0$.',r'$1\pm\sqrt6$',{1+sqrt(6),1-sqrt(6)})
R('7.5','How many liters of a 20\\% solution and a 60\\% solution make 40 liters of a 50\\% solution?','10 L of 20\\%, 30 L of 60\\%',10+30==40 and Rational(2,10)*10+Rational(6,10)*30==20)
R('4.5','Two cyclists leave the same place in opposite directions at 15 km/h and 20 km/h. When are they 70 km apart?','after 2 hours',(15+20)*2==70)
new=A.bars('\\topic{}{Mixed Review}\n\\key{These problems are mixed on purpose. First decide what kind of problem it is. Then choose the method. If one is hard, go back to the lesson in brackets.}\n\\begin{practice}\n'+'\n'.join(lay(A.L,1,'pr'))+'\n\\end{practice}\n')
fn=ROOT+'exams/algebra/07-90.tex'
if sys.argv[1:]==['write']:open(fn,'w').write(new)
elif open(fn).read()!=new:say(fn,'is not the same as this list')
print('exams/algebra/07-90.tex 20 problems',A.bad,'problems found')
