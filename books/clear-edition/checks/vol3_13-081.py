from sympy import *
R=Rational;m=lambda a,b,c:R(b)*c/a
def st(A,B,D,E):   # letters of DEF matching A,B,C, or None
    p=[A,B,180-A-B];q={D:'D',E:'E',180-D-E:'F'};return ''.join(q[i] for i in p) if all(i in q for i in p) else None
assert st(40,65,40,180-40-75)=='DEF' and st(50,60,50,70)=='DFE' and st(35,85,85,70) is None and st(90,35,90,35)=='DEF'
assert m(6,10,9)==15 and m(4,10,8)==20 and m(6,9,8)==12 and m(4,30,6)==45
# practice (4 is read from the statement; 12 and Examples 9-11 are proofs, checked by hand)
assert st(52,61,52,67)=='DFE' and st(40,80,80,60)=='FDE' and st(30,100,30,60) is None
assert m(4,12,7)==21 and m(4,10,6)==15 and m(5,10,7)==14 and m(2,30,R(16,10))==24 and m(3,27,4)==36 and sqrt(4*9)==6 and st(90,25,90,65)=='DFE'
# Added examples (numbers above are from before they were added):
assert (180-40)/2==70 and m(4,12,5)==15 and m(4,12,5)==5*R(12,4) and R(5,4)==R(15,12)
