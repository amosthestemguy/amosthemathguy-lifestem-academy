from fractions import Fraction as R
m=lambda a,b,c:R(b)*c/a
assert m(4,52,5)==65 and m(15,40,9)==24 and 240*R(25,10)**2==1500
assert 12+15>9 and m(4,32,R(55,10))==44 and m(3,20,R(18,10))==12 and (m(4,10,6),R(10,4))==(15,R(5,2)) and R(7,2)*25==R(175,2)
assert 35*200/100==70 and m(100,60,150)==90 and m(45,75,54)==90 and 6*R(5,2)**2==R(75,2) and [i*R(5,15) for i in(9,12)]==[3,4] and 9*R(16,12)**2==16
