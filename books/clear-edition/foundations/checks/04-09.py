# Pictures: the wall (rows 1,2,3,4,5,6,8, drawn to scale) and the 3 number lines (points at 3/4, 4/4, 3/2) checked by eye.
from fractions import Fraction as F; from readpr import check
assert F(3,2)==1+F(1,2) and F(5,7)>F(3,7) and F(1,3)>F(1,4) and F(3,4)>F(2,3) and sorted([F(1,2),F(1,8),F(1,3)])==[F(1,8),F(1,3),F(1,2)]
assert F(2,4)==F(1,2)==F(3,6)==F(4,8) and F(2,9)+F(5,9)==F(7,9) and F(7,10)-F(3,10)==F(2,5) and 1-F(3,8)-F(2,8)==F(3,8)
f=[F(2,9),F(4,9)];f.append(1-sum(f)); assert f.index(max(f))==1 and f.count(max(f))==1
check('topics/04-09',['%s'%{2:'2nd'}[F(2,3)*3],F(1,5),'%s'%{4:'4th'}[F(2,3)*6],(F(5,2)//1,F(5,2)//1+1),4,max(F(4,9),F(7,9)),min(F(1,6),F(1,3)),sorted(F(i,8) for i in(5,1,7,3)),sorted((F(1,i) for i in(5,8,2,3)),reverse=True),1/F(2,6),8*F(3,4),F(3,8)+F(5,8),F(5,12)+F(1,12),F(6,7)-F(2,7),F(3,10)+F(4,10),max(f)])
