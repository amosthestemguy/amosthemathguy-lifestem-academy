# Picture: number line -10 to 30 with the four temperatures plotted at their values.
from readpr import check
T=dict(L=31,D=14,Z=-9,N=-4)
a,b=sum([-3,2,-4,1]),sum([-1,-1,0,-1]); assert a<b
y=8-12+9
check('missions/02',[sorted(T.values()),T['L']-T['Z'],T['N']-7+15,8849+10935,-30+12-5+8,(6,-150,6*-150,(1200-900)//150),(y,10-y),b-a,(20-4*(45//5),(20+24)//4*5)])
