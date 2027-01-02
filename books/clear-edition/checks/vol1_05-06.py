from vol1_ch5_ch6_helper import *
f=F
def s(L,R=0):                       # solve a linear equation L(x)=R(x)
    g=lambda x:L(Fr(x))-(R(Fr(x)) if callable(R) else F(R)); a=g(1)-g(0); x=-g(0)/a; assert g(x)==0; return x
E=[s(lambda x:x+f('3.7'),'9.25'),s(lambda x:x-f('1.2'),'3.8'),s(lambda x:x-f('.45'),'2.1'),s(lambda x:x+f('1.75'),'4.6'),
 s(lambda x:f('.4')*x,'13.2'),s(lambda x:3*x,'8.1'),s(lambda x:f('1.5')*x,6),s(lambda x:x/f('.2'),5),
 s(lambda x:f('2.5')*x-f('1.8'),'6.7'),s(lambda x:f('1.2')*x+f('.6'),'4.2'),s(lambda x:f('.3')*x-f('1.5'),'.6'),s(lambda x:x/f('.25')-3,5),
 s(lambda x:f('.4')*(x+5),6),s(lambda x:f('.5')*x+f('1.2'),lambda x:f('.3')*x+2),s(lambda x:f('1.5')*(x-2),lambda x:f('.5')*x+4),
 s(lambda x:f('.3')*x+f('.7'),'2.2'),s(lambda x:f('.25')*x-f('1.5'),2),s(lambda x:f('.05')*x+f('.1')*(20-x),'1.6')]
P=[s(lambda x:x+f('2.5'),9),s(lambda x:x+f('4.8'),'7.15'),s(lambda x:x-f('1.6'),'.75'),s(lambda x:x+f('5.45'),'8.3'),s(lambda x:f('.5')*x,12),s(lambda x:7*x,'9.1'),s(lambda x:-f('.6')*x,'4.2'),s(lambda x:x/f('.3'),9),
 s(lambda x:f('2.5')*x-3,'9.5'),s(lambda x:f('.8')*x+f('1.4'),5),s(lambda x:x/f('.5')+f('1.2'),'7.2'),s(lambda x:f('.2')*(x+6),3),s(lambda x:f('.9')*x+f('.5'),lambda x:f('.4')*x+3),
 s(lambda x:f('2.4')*(x-1),lambda x:f('.4')*x+f('5.6')),s(lambda x:f('.15')*x-f('.6'),'.9'),s(lambda x:f('.25')*x+f('.1')*(30-x),'4.5')]
check('05-06',E,P)
