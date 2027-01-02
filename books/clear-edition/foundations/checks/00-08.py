# pictures: clock faces 3:00, 3:15, 3:30, 3:45, 7:15, 9:40, 5:00, 2:50
from _ch00_01 import *
def cl(h,m,d): t=h*60+m+d; return [(t//60-1)%12+1,t%60]
d=date; day=lambda x:x.strftime('%A')
assert cl(9,30,40)==[10,10] and day(d(2026,7,1)+timedelta(10))=='Saturday' and day(d(2026,7,1))=='Wednesday'
assert (d(2026,10,20)-d(2026,10,1)).days==19 and d(2026,5,25)+timedelta(10)==d(2026,6,4) and (d(2026,7,25)-d(2026,4,28)).days==88>12*7
assert (d(2026,7,4)-d(2026,6,12)).days==22 and day(d(1969,7,16))=='Wednesday' and day(d(1969,7,24))=='Thursday'
assert day(d(2026,10,1))=='Thursday' and (d(2026,12,25)-d(2026,10,1)).days==85==12*7+1
pr('topics/00-08',[[5,0,5],[2,50,10,3],[2,15],[11,30],'quarter to seven',120,35,84//7,31,(d(2026,3,17)-d(2026,3,3)).days,cl(4,45,50),day(d(2026,10,8)),(d(2027,1,1)-d(2026,12,25)).days,(d(2026,12,18)-d(2026,9,7)).days,day(d(2026,7,3)+timedelta(16)),day(d(2026,12,25))])
assert day(d(2026,7,3))=='Friday'
