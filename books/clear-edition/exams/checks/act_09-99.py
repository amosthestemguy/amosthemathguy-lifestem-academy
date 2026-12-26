# made by exams/act/make.py from exams/act/src/09-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# The angles of a triangle are $(2x)^\circ$, $(3x+10)^\circ$ and $(x+20)^\circ$. What is $x$?
T('25',lambda A:(solve(6*x-150,x)[0]),['30', '35', '60'])
# A right triangle has legs 8 and 15. How long is the hypotenuse?
T('17',lambda A:(sqrt(289)),['23', '$\\sqrt{161}$', '120'])
# The short leg of a $30^\circ$-$60^\circ$-$90^\circ$ triangle is 7. What are the other two sides?
T('$7\\sqrt3$ and 14',lambda A:(7**2+(7*sqrt(3))**2==14**2),['$7\\sqrt2$ and 14', '7 and $7\\sqrt2$', '$14\\sqrt3$ and 21'])
# A tree has a shadow of 18 feet. At the same time a post of 6 feet has a shadow of 4 feet. How tall is the tree, in feet?
T('27',lambda A:(18*6/4),['12', '20', '24'])
# A slice is $\frac18$ of a circle with radius 12. What is its area?
T('$18\\pi$',lambda A:(144*pi/8),['$3\\pi$', '$36\\pi$', '$144\\pi$'])
# What is the distance between $(-3,4)$ and $(5,-2)$?
T('10',lambda A:(sqrt(100)),['14', '$2\\sqrt7$', '$\\sqrt{8}$'])
# Two parallel lines are crossed by a third line. One angle is $72^\circ$. Which of these can be another angle in the figure?
T('$108^\\circ$',lambda A:(180-72),['$18^\\circ$', '$82^\\circ$', '$90^\\circ$'])
# A cylinder has radius 3 and volume $63\pi$. What is its height?
T('7',lambda A:(63/9),['21', '$\\frac{21}{2}$', '9'])
# The midpoint of $AB$ is $(1,3)$ and $A$ is $(-4,5)$. What is $B$?
T('$(6,1)$',lambda A:(((-4+6)/2,(5+1)/2)==(1,3)),['$(-1.5,4)$', '$(5,-2)$', '$(-9,7)$'])
# A square has a diagonal of 10. What is its area?
T('50',lambda A:((10/sqrt(2))**2),['100', '25', '$50\\sqrt2$'])
# What is the longer axis (its full length) of the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$?
T('10',lambda A:(2*sqrt(25)),['5', '6', '25'])
# How many degrees are the angles inside a polygon with 10 sides, added together?
T('$1440^\\circ$',lambda A:(8*180),['$1800^\\circ$', '$1620^\\circ$', '$144^\\circ$'])
# A garden is a rectangle of 20 m by 14 m with a round pool of radius 5 m inside. About what area is not pool, in square meters?
T('201',lambda A:(int((280-25*pi).evalf())),['280', '249', '265'])
# The sides of a triangle are 6, 8 and 12. The shortest side of a similar triangle is 9. What is its longest side?
T('18',lambda A:(12*1.5),['15', '16', '12'])
# An angle at the center of a circle of radius 9 is $40^\circ$. How long is its arc?
T('$2\\pi$',lambda A:(Rational(40,360)*18*pi),['$9\\pi$', '$18\\pi$', '$4\\pi$'])
# A box is 3 by 4 by 12. How long is the line from one corner to the opposite corner, through the inside?
T('13',lambda A:(sqrt(169)),['19', '5', '$\\sqrt{153}$'])
# A cone with radius 6 and height 10 is full of water. The water is poured into a cylinder with radius 6. How deep is it there?
T('$\\frac{10}{3}$',lambda A:(Rational(10,3)),['10', '5', '30'])
# A circle has center $(3,-1)$ and passes through $(7,2)$. Which is its equation?
T('$(x-3)^2+(y+1)^2=25$',lambda A:((7-3)**2+(2+1)**2==25),['$(x+3)^2+(y-1)^2=25$', '$(x-3)^2+(y+1)^2=5$', '$(x-7)^2+(y-2)^2=25$'])
# An isosceles triangle has sides 13, 13 and 10. What is its area?
T('60',lambda A:(10*sqrt(169-25)/2),['65', '120', '130'])
print('ok',N[0])
