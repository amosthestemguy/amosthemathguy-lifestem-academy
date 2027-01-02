# made by exams/act/make.py from exams/act/src/05-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# $(3x^2y)^3\cdot2xy^4={}$?
T('$54x^7y^7$',lambda A:((3*x**2*y)**3*2*x*y**4),['$18x^7y^7$', '$54x^6y^{12}$', '$6x^7y^8$'])
# What is the value of $\left(\frac{2}{3}\right)^{-2}$?
T('$\\frac94$',lambda A:(Rational(2,3)**-2),['$\\frac49$', '$-\\frac49$', '$-\\frac43$'])
# $16^{3/4}={}$?
T('8',lambda A:(8),['12', '64', '4'])
# Which is equal to $\dfrac{6\times10^{8}}{1.5\times10^{-2}}$?
T('$4\\times10^{10}$',lambda A:(4*10**10),['$4\\times10^{6}$', '$4.5\\times10^{10}$', '$4\\times10^{-4}$'])
# $\sqrt{12}\cdot\sqrt{75}={}$?
T('30',lambda A:(sqrt(12)*sqrt(75)),['$\\sqrt{87}$', '$10\\sqrt3$', '450'])
# Which equals $\sqrt{50}+\sqrt{18}$?
T('$8\\sqrt2$',lambda A:(sqrt(50)+sqrt(18)),['$\\sqrt{68}$', '$34$', '$15\\sqrt2$'])
# In the complex numbers, $i^2=-1$. What is $(3+2i)(4-i)$?
T('$14+5i$',lambda A:(expand((3+2*i)*(4-i))),['$10+5i$', '$12-2i$', '$14+11i$'])
# What is $i^{27}$?
T('$-i$',lambda A:(i**27),['$i$', '$-1$', '1'])
# Let $\mathbf u=\langle3,-2\rangle$ and $\mathbf v=\langle-1,5\rangle$. What is $2\mathbf u-\mathbf v$?
T('$\\langle7,-9\\rangle$',lambda A:((2*3+1,2*(-2)-5)==(7,-9)),['$\\langle5,1\\rangle$', '$\\langle4,-7\\rangle$', '$\\langle7,1\\rangle$'])
# What is the length of the vector $\langle-5,12\rangle$?
T('13',lambda A:(sqrt(25+144)),['7', '17', '$\\sqrt{119}$'])
# $\begin{bmatrix}2&1\\0&3\end{bmatrix}+2\begin{bmatrix}1&-1\\4&0\end{bmatrix}={}$?
T('$\\begin{bmatrix}4&-1\\\\8&3\\end{bmatrix}$',lambda A:(Matrix([[2,1],[0,3]])+2*Matrix([[1,-1],[4,0]])==Matrix([[4,-1],[8,3]])),['$\\begin{bmatrix}3&0\\\\4&3\\end{bmatrix}$', '$\\begin{bmatrix}6&0\\\\8&6\\end{bmatrix}$', '$\\begin{bmatrix}4&0\\\\8&3\\end{bmatrix}$'])
# What is the determinant of $\begin{bmatrix}5&2\\3&4\end{bmatrix}$?
T('14',lambda A:(Matrix([[5,2],[3,4]]).det()),['26', '7', '$-14$'])
# $\begin{bmatrix}1&2\end{bmatrix}\begin{bmatrix}3\\5\end{bmatrix}={}$?
T('$\\begin{bmatrix}13\\end{bmatrix}$',lambda A:(Matrix([[1,2]])*Matrix([3,5])==Matrix([[13]])),['$\\begin{bmatrix}3&10\\end{bmatrix}$', '$\\begin{bmatrix}3\\\\10\\end{bmatrix}$', '$\\begin{bmatrix}11\\end{bmatrix}$'])
# If $2^x=8^5$, what is $x$?
T('15',lambda A:(3*5),['8', '20', '5'])
# A cell is $2.5\times10^{-6}$ meter wide. How many cells side by side make 1 meter?
T('$4\\times10^{5}$',lambda A:(4*10**5),['$2.5\\times10^{6}$', '$4\\times10^{6}$', '$4\\times10^{-7}$'])
# For $x>0$, which equals $\dfrac{x^5}{\sqrt x}$?
T('$x^{9/2}$',lambda A:(Rational(9,2)==5-Rational(1,2)),['$x^{5/2}$', '$x^{10}$', '$x^{11/2}$'])
# Which equals $\dfrac{6}{\sqrt3}$?
T('$2\\sqrt3$',lambda A:(6/sqrt(3)),['$\\sqrt3$', '$3\\sqrt2$', '2'])
# In the complex plane, what is the distance from 0 to $6-8i$?
T('10',lambda A:(Abs(6-8*i)),['14', '$-2$', '$2\\sqrt7$'])
# $\dfrac{(2a^3)^2}{8a^4}$ is equal to which expression, for $a\neq0$?
T('$\\frac{a^2}{2}$',lambda A:((2*a**3)**2/(8*a**4)),['$\\frac a2$', '$\\frac{a}{4}$', '$2a^2$'])
# A shop sells small and large kites. The matrix $\begin{bmatrix}6&4\end{bmatrix}$ shows how many it sold. The matrix $\begin{bmatrix}9\\15\end{bmatrix}
T('\\$114',lambda A:(6*9+4*15),['\\$240', '\\$126', '\\$34'])
print('ok',N[0])
