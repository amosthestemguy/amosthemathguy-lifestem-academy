# pictures: two timelines meeting at 0, 24, 48; floor 300 x 240 cm with 5 x 4 tiles
from _ch00_01 import *
assert lcm(6,8)==24 and lcm(15,20)==60 and 300//lcm(4,6,10)==5 and (lcm(8,12)//8,lcm(8,12)//12)==(3,2) and gcd(24,36)==12 and gcd(48,60)==12 and gcd(300,240)==60 and (300//60)*(240//60)==20
sm=lambda f:next(n for n in range(2,9999) if f(n))
assert sm(lambda n:n>3 and n%4==n%5==n%6==3)==63 and 2024+lcm(13,17)==2245 and sm(lambda n:(n%3,n%5,n%7)==(2,3,2))==23
g=gcd
pr('topics/01-12',[lcm(4,6),g(18,30),lcm(3,4),[g(72,90),(72+90)//g(72,90)],lcm(6,8,12),[g(45,60),45//15,60//15],[10,lcm(9,12)],[g(40,56),40//8,56//8],[lcm(10,8)//10,lcm(10,8)//8],[g(84,60),84*60//12**2],[lcm(2,3,4),lcm(2,3,4)//2],sm(lambda n:n%6==n%8==1)])
