from sympy import *
R=Rational;m=lambda a,b,c:R(b,a)*c      # a matches b, c matches ?
sim=lambda p,q:len({R(a,b) for a,b in zip(sorted(p),sorted(q))})==1
assert R(12,8)==R(3,2) and m(12,8,9)==6 and m(8,12,12)==18 and 180-50-60==70
assert sim((6,10),(9,15)) and not sim((6,10),(8,12)) and 60!=90
assert m(36,48,9)==12 and (m(4,7,36),32*R(7,4)**2)==(63,98) and R(3,5)**2==R(9,25) and sqrt(R(50,128))==R(5,8)
# practice
assert m(10,15,8)==12 and m(10,15,14)==21 and (m(6,9,9),m(6,9,8))==(R(27,2),12) and 180-35-80==65
assert sim((4,6),(10,15)) and not sim((3,5),(6,8)) and not sim((1,1),(1,2))
assert m(3,4,27)==36 and R(2,5)**2==R(4,25) and 7*2**2==28 and 40*R(5,2)**2==250 and sqrt(R(45,80))==R(3,4) and 24*sqrt(R(50,18))==40
# Added examples (numbers above are from before they were added):
assert m(6,9,8)==12 and R(4*180,6)==120 and 8*R(15,10)**2==18==R(8,100)*225
