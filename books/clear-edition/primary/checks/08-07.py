from fractions import Fraction as F
av=lambda *l:sum(F(d) for d,t in l)/sum(F(t) for d,t in l)
ms=lambda v:F(v)*5/18
kh=lambda v:F(v)*18/5
# pictures: boxes and graphs drawn to scale in hours; graph 1: (2,120),(2.5,120),(4,210); practice boxes 1 h + 3 h; practice graph (1,80),(2,80),(4,160)
assert av((20,10),(20,20))==F(4,3) and av((100,2),(50,1))==50 and av((120,2),(0,F(1,2)),(90,F(3,2)))==F(105,2) and av((60,2),(60,1))==40 and av((180,3),(90,2))==54
assert ms(72)==20 and ms(90)==25 and ms(18)==5 and kh(15)==54 and 400/50==8 and kh(8)==F(144,5) and 120000/60==2000 and 90*60/1000==5.4 and 200/8==25 and kh(25)==90
assert av((70,1),(170,3))==60 and av((80,1),(0,1),(80,2))==40 and av((60,1),(60,2))==40 and av((150,2),(90,2))==60 and av((30,2),(30,3))==12 and ms(36)==10 and ms(54)==15 and ms(108)==30 and kh(5)==18 and 30000/60==500 and kh(20)==72>70
assert av((100,F(3,2)),(0,F(1,2)),(80,1))==60 and kh(200/10)==72
