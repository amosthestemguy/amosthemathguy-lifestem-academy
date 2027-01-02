from fractions import Fraction as R
D=lambda p,k,c=(0,0):tuple(c[i]+k*(p[i]-c[i]) for i in(0,1));h=R(1,2);k0=lambda p,q:{R(b,a) for a,b in zip(p,q)}
assert [D(p,3) for p in[(1,-1),(2,1),(-1,1)]]==[(3,-3),(6,3),(-3,3)] and D((4,-6),h)==(2,-3) and D((2,3),2)==(4,6) and D((4,1),2)==(8,2)
assert [D(p,-2) for p in[(1,1),(3,1),(1,2)]]==[(-2,-2),(-6,-2),(-2,-4)]
assert k0((4,6),(2,3))=={h} and k0((3,5),(12,20))=={4} and R(18,12)**2==R(9,4)
assert (D((4,0),2.5),D((0,2),2.5))==((10,0),(0,5)) and 4*2/2==4 and 10*5/2==25==4*2.5**2
assert 4*5==20 and R(24,10)*3==R(72,10) and R(24,10)*5==12 and R(24,10)**2==R(576,100)
assert D((4,5),3,(2,2))==(8,11) and D((0,4),3,(2,2))==(-4,8);a=D((1,3),2);assert (a[0]+5,a[1]-1)==(7,5)
# practice
assert D((2,3),3)==(6,9) and D((-3,5),4)==(-12,20) and D((6,-8),h)==(3,-4) and D((1,1),-2)==(-2,-2) and [D(p,2.5) for p in[(0,0),(3,0),(0,4)]]==[(0,0),(7.5,0),(0,10)]
assert 1.5>1 and [D(p,3) for p in[(1,1),(2,1),(1,2)]]==[(3,3),(6,3),(3,6)] and k0((6,9),(4,6))=={R(2,3)} and R(9,6)**2==R(9,4) and 5*9==45 and 84*R(21,14)**2==189
assert D((4,6),3,(2,2))==(8,14) and D((5,1),h,(1,3))==(3,2);a=D((2,-1),3);assert (a[0],-a[1])==(6,3)
# Added examples (numbers above are from before they were added):
assert R(4,10)==R(2,5) and 12*h**2==3 and D((3,-2),2)==(6,-4)
