from fractions import Fraction as F
pt=lambda m,p:(F(m),p[1]-F(m)*p[0])                     # slope, intercept
two=lambda p,q:pt(F(q[1]-p[1],q[0]-p[0]),p)
perp=lambda m,p:pt(-1/F(m),p)
bis=lambda p,q:perp(two(p,q)[0],(F(p[0]+q[0],2),F(p[1]+q[1],2)))
assert pt(2,(1,4))==(2,2) and pt(-3,(0,4))==(-3,4) and two((2,3),(6,5))==(F(1,2),2)
assert pt(-3,(-2,5))==(-3,-1) and perp(2,(6,1))==(F(-1,2),4) and pt(F(1,2),(4,-1))==(F(1,2),-3) and perp(F(1,2),(4,-1))==(-2,7)
assert pt(3,(2,4))==(3,-2) and bis((1,2),(7,10))==(F(-3,4),9)
assert 2*1-3==-1 and 3*2==6 and -2*-3==6 and F(-1,2)*2+2==1
assert pt(3,(0,2))==(3,2) and pt(-2,(3,1))==(-2,7) and two((1,2),(4,11))==(3,-1) and two((-4,1),(4,7))==(F(3,4),4)
assert pt(4,(1,6))==(4,2) and perp(3,(3,2))==(F(-1,3),3) and pt(-2,(-3,4))==(-2,-2) and perp(F(-2,5),(2,-5))==(F(5,2),-10)
assert bis((0,1),(4,9))==(F(-1,2),6) and pt(5,(1,8))==(5,3) and 1+2==3 and 2*6==12==3*4 and -3+4==1
assert 3*2-1==5   # workbook 62 no. 12: (2,1) is ON 3x-y=5, so no different parallel line passes through it
# added examples
assert 2*7+3==17 and -8/4+5==3 and 4*(-1/4)==-1 and -2*4+8==0
