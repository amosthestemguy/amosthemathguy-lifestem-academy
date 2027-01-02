# asymptote = value far out on the flat side; range side = is f above it; y-intercept = f(0)
from fractions import Fraction as F
def feat(f,flat):
    k=round(float(f(flat*60)),6); return k,'>' if f(0)>k else '<',f(0)
P=lambda b,e:F(b)**e
E=[(lambda x:P(2,x),-1,(0,'>',1)),(lambda x:P(F(1,2),x),1,(0,'>',1)),(lambda x:P(3,x),-1,(0,'>',1)),(lambda x:P(2,x)-3,-1,(-3,'>',-2)),
(lambda x:P(2,x-3),-1,(0,'>',F(1,8))),(lambda x:-P(2,x),-1,(0,'<',-1)),(lambda x:-P(F(1,2),x+1)+4,1,(4,'<',F(7,2))),
(lambda x:P(2,x)+3,-1,(3,'>',4)),(lambda x:-P(2,x+1)+5,-1,(5,'<',3)),(lambda x:2*P(3,x)-4,-1,(-4,'>',-2)),
# practice: 1,2,3,5,6,7, graphs 8,9,10
(lambda x:P(2,x)-4,-1,(-4,'>',-3)),(lambda x:4*P(3,x),-1,(0,'>',4)),(lambda x:P(5,x)-4,-1,(-4,'>',-3)),(lambda x:P(2,x-3)-5,-1,(-5,'>',-F(39,8))),
(lambda x:-P(3,x)+2,-1,(2,'<',1)),(lambda x:4*P(F(1,2),x)+1,1,(1,'>',5)),(lambda x:P(2,x)-1,-1,(-1,'>',0)),(lambda x:P(3,x+1),-1,(0,'>',3)),(lambda x:-P(2,x)+4,-1,(4,'<',3))]
for f,s,a in E: assert feat(f,s)==a,(a,feat(f,s))
g=lambda x:-P(F(1,2),x+1)+4
assert [g(x) for x in(-4,-3,-2,-1)]==[-4,0,2,3]
assert P(3,-2)-1==-F(8,9) and 7**2==49 and P(7,-1)==F(1,7) and [3*2**x+2 for x in(0,1)]==[5,8]
assert [2**x-1 for x in(1,2)]==[1,3] and [P(3,x+1) for x in(-1,1)]==[1,9] and [-2**x+4 for x in(1,2)]==[2,0]
assert 5**3==125 and [2*4**x+1 for x in(0,1)]==[3,9]
# shifts and written equations (4, 11, 12): x+6 is left 6; 5^(x+1)+2; -4^x+3, checked by hand
# added examples
assert feat(lambda x:P(2,x-4),-1)[0]==0 and feat(lambda x:P(2,x)-4,-1)[0]==-4 and feat(lambda x:5-P(3,x),-1)==(5,'<',4) and feat(lambda x:-P(2,x)+6,-1)[::2]==(6,5)
