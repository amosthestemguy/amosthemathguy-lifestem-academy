from vol2_ch11_13_helper import *
from itertools import combinations
from math import perm
E,P,done=load('13-999')
L=[4,7,7,9,13,20]; E(1,'mean%sminutes'%mean_(L),'median%sminutes'%med(L)); E(2,sum(1 for c in combinations('MMMMMMMWWWWW',4) if c.count('W')==2)); E(3,'2.5\\%')
P(1,200-84-56-36,'%s\\%%'%Rational(2400,200)); P(2,86*4-82-91-76); L=[16,17,17,18,57]; P(3,mean_(L),med(L)); L=[0,2,3,5,6,8,10,13,35]; q=quart(L); P(4,'Q_1='+dec(q[0]),'Q_2='+dec(q[1]),'Q_3='+dec(q[2]),fences(L)[1]); assert 35>fences(L)[1]
L=[3,5,7,9,11]; m=mean_(L); P(5,'mean%skg'%m,rnd(sqrt(sum((v-m)**2 for v in L)/5))); P(6,165-14,165+14); P(7,perm(10,3)); P(8,Rational(30-(18+14-6),30)); P(9,Rational(36,90)); P(10,'%scm'%dec(1.2*5+4),'%sweeks'%solve(12*x/10+4-16,x)[0]); done()
