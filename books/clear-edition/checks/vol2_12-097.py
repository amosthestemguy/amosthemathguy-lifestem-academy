from math import factorial as f
from fractions import Fraction as F
E=lambda r,k=4:[r(n) for n in range(1,k+1)]
def Q(a,r,k=4):
  o=[a]
  while len(o)<k:o.append(r(o[-1]))
  return o
assert E(lambda n:3*n-1)==[2,5,8,11] and E(lambda n:n*n)==[1,4,9,16] and 4*30-1==119 and E(lambda n:(-1)**(n+1)*2**n)==[2,-4,8,-16] and E(lambda n:F(n,n+1))==[F(1,2),F(2,3),F(3,4),F(4,5)]
assert Q(4,lambda a:2*a-3,5)==[4,5,7,11,19] and Q(5,lambda a:a+4)==[5,9,13,17] and Q(2,lambda a:3*a+1)==[2,7,22,67]
assert E(lambda n:4*n+1)==[5,9,13,17] and E(lambda n:F(n,3*n-1))==[F(1,2),F(2,5),F(3,8),F(4,11)] and Q(3,lambda a:2*a)==[3,6,12,24]
assert f(5)==120 and f(7)//f(5)==42 and f(8)//f(3)//f(5)==56 and f(6)==720 and f(10)//f(8)==90 and f(9)//2//f(7)==36 and f(0)==1
assert E(lambda n:2*n+5)==[7,9,11,13] and E(lambda n:n*n-1)==[0,3,8,15] and E(lambda n:(-1)**n*3*n)==[-3,6,-9,12] and 6*50-4==296
assert Q(10,lambda a:a-3)==[10,7,4,1] and Q(1,lambda a:4*a+2)==[1,6,26,106] and Q(5,lambda a:a+4)[2]==13 and E(lambda n:3*n+4)==[7,10,13,16] and 3*12+4==40
assert Q(2,lambda a:5*a)==[2,10,50,250] and Q(20,lambda a:a-6)==[20,14,8,2] and Q(1,lambda a:2*a,5)[-1]==16
# added examples
assert E(lambda n:(-1)**n*n*n)==[-1,4,-9,16] and Q(3,lambda a:2*a+1,3)==[3,7,15] and Q(18,lambda a:a-5)==[18,13,8,3] and F(f(5),f(0)*f(4))==5
