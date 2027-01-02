# picture: trail 0 to 900 m to scale, waterfall at 650
from _ch00_01 import *
a=date(2026,6,26); assert a.strftime('%A')=='Friday' and 28//4==7 and 9*60+15+50==10*60+5
b=a+timedelta(9); assert b.strftime('%B %A')=='July Sunday' and 'July' in answers('missions/00')[8][1] and 'Sunday' in answers('missions/00')[8][1]
assert 47%2==1 and 'lake' in answers('missions/00')[0][1]
pr('missions/00',[47,sorted([39,52,45,54]),[600,700,650-400],60-8*6,F(3,4)*24,divmod(60,28),20-6-2*3,divmod(10*60+45+40,60),b.day])
