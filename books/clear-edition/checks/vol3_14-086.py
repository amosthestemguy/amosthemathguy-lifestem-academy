from sympy import sqrt
def cl(*s):
    a,b,c=sorted(s,key=float)
    if float(a+b)<=float(c): return 'none'
    d=a*a+b*b-c*c
    return 'right' if d==0 else 'acute' if d>0 else 'obtuse'
ex=[(8,15,17),(4,5,6),(9,40,41),(2,3,sqrt(13)),(7,8,12),(10,11,13),(5,7,9),(8,11,13),(4,5,10)]
assert [cl(*t) for t in ex]==['right','acute','right','right','obtuse','acute','obtuse','acute','none']
obt=lambda a,b:[x for x in range(max(a,b),99) if cl(a,b,x)=='obtuse']
assert obt(6,8)==[11,12,13] and cl(9,12,15)==cl(9,12,3*sqrt(7))=='right'
d2=lambda P,Q:(P[0]-Q[0])**2+(P[1]-Q[1])**2
tri=lambda A,B,C:sorted([d2(A,B),d2(B,C),d2(A,C)])
assert tri((1,1),(5,3),(3,7))==[20,20,40]
pr=[(6,8,10),(7,9,12),(20,21,29),(3,sqrt(7),4),(5,6,10),(9,12,14),(12,16,20),(11,13,17),(3,5,9),(6,6,8)]
assert [cl(*t) for t in pr]==['right','obtuse','right','right','obtuse','acute','right','acute','none','acute']
assert obt(8,15)==[18,19,20,21,22] and cl(8,10,6)==cl(8,10,2*sqrt(41))=='right'
assert tri((0,0),(5,0),(5,12))==[25,144,169] and 5*12/2==30
assert tri((0,0),(4,2),(1,8))==[20,45,65] and tri((0,0),(6,0),(2,5))==[29,36,41]
# Added examples (numbers above are from before they were added):
assert [cl(5,13,12),cl(60,80,100),cl(5,5,7)]==['right','right','acute'] and 25+169==194
