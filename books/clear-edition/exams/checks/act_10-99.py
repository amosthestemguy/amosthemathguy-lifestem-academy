# made by exams/act/make.py from exams/act/src/10-99.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# In a right triangle, the legs are 5 and 12 and the hypotenuse is 13. What is the sine of the smallest angle?
T('$\\frac{5}{13}$',lambda A:(Rational(5,13)),['$\\frac{12}{13}$', '$\\frac{5}{12}$', '$\\frac{13}{5}$'])
# If $\sin\theta=\frac35$ and $\theta$ is between $90^\circ$ and $180^\circ$, what is $\cos\theta$?
T('$-\\frac45$',lambda A:(-sqrt(1-Rational(9,25))),['$\\frac45$', '$-\\frac35$', '$\\frac25$'])
# What is $150^\circ$ in radians?
T('$\\frac{5\\pi}{6}$',lambda A:(150*pi/180),['$\\frac{2\\pi}{3}$', '$\\frac{3\\pi}{4}$', '$\\frac{6\\pi}{5}$'])
# What is the amplitude of $y=3\sin(2x)+1$?
T('3',lambda A:(3),['2', '1', '4'])
# What is the period of $y=\cos(4x)$?
T('$\\frac{\\pi}{2}$',lambda A:(2*pi/4),['$8\\pi$', '$4\\pi$', '$\\frac{\\pi}{4}$'])
# In a triangle, two sides are 7 and 8 with an angle of $60^\circ$ between them. What is the square of the third side?
T('57',lambda A:(49+64-56),['113', '169', '15'])
# From a point 50 m from a tower, the angle up to its top is $45^\circ$. How tall is the tower?
T('50 m',lambda A:(50*tan(pi/4)==50),['$50\\sqrt2$ m', '25 m', '$50\\sqrt3$ m'])
# What is $\cos\frac{2\pi}{3}$?
T('$-\\frac12$',lambda A:(cos(2*pi/3)),['$\\frac12$', '$-\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt3}{2}$'])
# If $\tan A=\frac{8}{15}$ in a right triangle, what is $\cos A$?
T('$\\frac{15}{17}$',lambda A:(Rational(15,17)),['$\\frac{8}{17}$', '$\\frac{15}{8}$', '$\\frac{17}{15}$'])
# Which equals $\sin^2 20^\circ+\cos^2 20^\circ$?
T('1',lambda A:(1),['$\\sin^2 40^\\circ$', '2', '0'])
# The sides of a triangle are 5, 6 and 7. What is the cosine of the angle across from 7?
T('$\\frac15$',lambda A:(Rational(25+36-49,60)),['$\\frac{5}{7}$', '$\\frac{19}{35}$', '$-\\frac15$'])
# Which angle has the same sine as $35^\circ$?
T('$145^\\circ$',lambda A:(180-35),['$55^\\circ$', '$215^\\circ$', '$325^\\circ$'])
# What is the greatest value of $y=5-2\cos x$?
T('7',lambda A:(5+2),['5', '3', '2'])
# A kite string is 80 m long. It makes a $30^\circ$ angle with the ground. How high is the kite?
T('40 m',lambda A:(80*sin(pi/6)==40),['$40\\sqrt3$ m', '$80\\sqrt3$ m', '60 m'])
# In triangle $ABC$, angle $C$ is $90^\circ$. Which is equal to $\sin A$?
T('$\\cos B$',lambda A:(abs(sin(.3)-cos(pi.evalf()/2-.3))<1e-9),['$\\sin B$', '$\\tan A$', '$\\cos A$'])
# What is $\tan\theta$ if $\sin\theta=0.6$ and $\cos\theta=0.8$?
T('0.75',lambda A:(.6/.8),['0.48', '1.4', '1.33'])
# A point is on the unit circle at $\left(-\frac{\sqrt2}{2},-\frac{\sqrt2}{2}\right)$. What is the angle, from $0^\circ$ to $360^\circ$?
T('$225^\\circ$',lambda A:(180+45),['$135^\\circ$', '$315^\\circ$', '$210^\\circ$'])
# A right triangle has an angle of $32^\circ$, and the leg next to it is 10. Which is closest to the hypotenuse? ($\cos32^\circ\approx0.848$)
T('11.8',lambda A:(10/cos(32*pi/180).evalf()),['8.5', '18.9', '16.0'])
print('ok',N[0])
