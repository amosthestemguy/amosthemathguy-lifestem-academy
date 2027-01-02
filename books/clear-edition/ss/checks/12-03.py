from fractions import Fraction as Q
from itertools import accumulate as ac
def pos(L0,c,f,p):  # value at position p; L0 = first lower boundary
    F=0
    for i,g in enumerate(f):
        if F+g>=p:return Q(L0)+c*i+Q(p-F)/g*c
        F+=g
r=lambda x,n=1:round(float(x)+1e-9,n)
f=[5,12,18,15,10];g=lambda p:pos('.5',10,f,p)
assert list(ac(f))==[5,17,35,50,60] and r(Q(25,60)*100)==41.7
assert (200//4,100,150,180)==(50,200//2,200*3//4,200*90//100)
assert (round(g(30)),round(g(15)),round(g(45)))==(28,19,37) and [r(g(p),2) for p in(15,30,45)]==[18.83,27.72,37.17]
assert [r(g(p)) for p in(30,15,45,48,40,25)]==[27.7,18.8,37.2,39.2,33.8,24.9] and r(g(45)-g(15))==18.3 and r((g(45)-g(15))/2)==9.2 and g(26)==25.5
h=[8,16,28,20,8];k=lambda p:pos('4.5',5,h,p);assert list(ac(h))==[8,24,52,72,80] and r(k(40))==17.4 and k(20)==13.25 and k(60)==21.5 and k(60)-k(20)==8.25
assert 60==200*30//100
# practice
assert list(ac([3,5,8,4]))==[3,8,16,20] and list(ac([6,9,12,3]))==[6,15,27,30] and 50*.6==30 and (20-12,(20-12)/2)==(8,4) and 12/40*100==30
m=lambda p:pos('.5',10,[4,10,16,7,3],p);assert list(ac([4,10,16,7,3]))==[4,14,30,37,40] and m(20)==24.25 and (m(10),m(30))==(16.5,30.5) and (m(30)-m(10))/2==7 and r(m(34))==36.2
o=lambda p:pos(0,10,[10,30,20,15,5],p);assert (o(40),o(60))==(20,30) and 80-75==5
assert r(pos('-.5',10,[5,9,4,2],10),2)==15.06
y=lambda p:pos('.95',1,[12,26,34,20,8],p);assert r(y(50),2)==3.30 and r(y(75)-y(25),2)==1.65,(float(y(50)),float(y(75)-y(25)))
print('ok')
