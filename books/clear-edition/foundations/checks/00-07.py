# pictures: circles for 1/2, 1/4, 3/4; bars for 3/4 of 20 and 2/3 = 8/12
from _ch00_01 import *
assert F(5,6)*42==35 and 36-F(5,9)*36==16 and 6/F(1,4)==24 and 18/F(2,3)==27 and F(8,12)==F(2,3) and F(5,8)*48==30 and F(1,2)*F(1,2)*16==4
a=answers('topics/00-07')[10][1]; assert all(x==F(2,5) for x in nums(a)) and len(nums(a))==3
pr('topics/00-07',[9,3,2,F(1,3)*18,F(1,6)*42,F(2,5)*20,F(3,8)*24,F(3,4)*200,F(1,2)*10,F(3,4)*20,[F(2,5)]*3,[20,F(20,2),F(36,4)],12/F(2,3),[F(3,5)*40,F(2,5)*40],[F(2,4),F(1,2)],20/(1-F(1,2)-F(1,4))])
assert 'a half of 20' in answers('topics/00-07')[11][1]
