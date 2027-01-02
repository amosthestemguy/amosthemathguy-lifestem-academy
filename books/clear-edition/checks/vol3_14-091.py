from math import *
def solve(A=None,a=None,b=None,c=None):
    if A is None:
        if c is None:c=hypot(a,b)
        if a is None:a=sqrt(c*c-b*b)
        if b is None:b=sqrt(c*c-a*a)
        A=degrees(atan2(a,b))
    else:
        t=radians(A)
        if c is None:c=a/sin(t) if a else b/cos(t)
        a,b=c*sin(t),c*cos(t)
    return [round(v,1) for v in (A,90-A,a,b,c)]
assert solve(a=9,b=12)==[36.9,53.1,9,12,15] and solve(a=10,c=26)==[22.6,67.4,10,24,26] and solve(a=7,b=10)==[35.0,55.0,7,10,12.2]
assert solve(A=35,c=14)==[35,55,8.0,11.5,14] and solve(A=27,c=18)==[27,63,8.2,16.0,18]
assert solve(A=28,a=7)==[28,62,7,13.2,14.9] and solve(A=48,b=11)==[48,42,12.2,11,16.4]
assert round(120/tan(radians(9)),1)==757.7 and round(1000/sin(radians(8)))==7185 and solve(a=24,c=30)[0::3]==[53.1,18]
# practice
assert solve(a=5,b=9)==[29.1,60.9,5,9,10.3] and solve(a=8,b=15)==[28.1,61.9,8,15,17] and solve(a=6,c=10)==[36.9,53.1,6,8,10]
assert solve(a=9,c=13)==[43.8,46.2,9,9.4,13] and 13**2-81==4*22 and isclose(10*cos(radians(30)),5*sqrt(3)) and isclose(10*sin(radians(30)),5)
assert solve(A=35,c=20)==[35,55,11.5,16.4,20] and solve(A=62,c=50)==[62,28,44.1,23.5,50]
assert solve(A=40,a=12)==[40,50,12,14.3,18.7] and solve(A=25,b=9)==[25,65,4.2,9,9.9]
b=degrees(acos(6/10)); assert (round(b,1),round(180-2*b,1))==(53.1,73.7) and round(80/tan(radians(24)),1)==179.7
# Added examples (numbers above are from before they were added):
assert solve(a=5,b=5*sqrt(3))==[30,60,5,8.7,10] and solve(A=40,b=10)[2]==8.4 and solve(a=6,c=12)[0]==30
