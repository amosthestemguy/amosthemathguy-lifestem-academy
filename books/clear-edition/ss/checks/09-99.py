from math import *
# objective (1 is a definition)
assert 124/2==62 and 180-108==72 and 17**2-8**2==15**2 and 13**2-12**2==5**2 and 6*4==3*8 and (-3-2,4+1)==(-5,5) and 7*9==63 and hypot(-9,12)==15 and (2*4-2,-2-3)==(6,-5)
# 7: y=x swaps (-3,7) -> (7,-3). 9: clockwise (x,y)->(y,-x): (5,-2)->(-2,-5)
# theory 1
AC=sqrt(64+49-2*8*7*cos(radians(60)));A=degrees(acos((64+AC**2-49)/(16*AC)));assert round(AC,2)==7.55 and round(A)==53 and round(3.5/cos(radians(30)),1)==4.0
# theory 2, from coordinates: A=180 deg, B=0, C=64, D=125 on the unit circle
P=lambda t:(cos(radians(t)),sin(radians(t)))
def an(a,o,b):
    u=(a[0]-o[0],a[1]-o[1]);w=(b[0]-o[0],b[1]-o[1]);return round(degrees(acos((u[0]*w[0]+u[1]*w[1])/hypot(*u)/hypot(*w))),6)
a,b,c,d=map(P,(180,0,64,125));t=(c[0]+cos(radians(-26)),c[1]+sin(radians(-26)))
assert [an(b,a,c),an(a,b,c),an(a,d,c),an(b,c,t),an(b,(0,0),c),an((0,0),c,t)]==[32,58,122,32,64,90]
# theory 3
T=[(1,1),(3,1),(3,4)]
assert [(-y,-x) for x,y in T]==[(-1,-1),(-1,-3),(-4,-3)] and [(-y,x) for x,y in T]==[(-1,1),(-1,3),(-4,3)] and [(-2*x,-2*y) for x,y in T]==[(-2,-2),(-6,-2),(-6,-8)] and .5*2*3*4==12
# theory 4
assert (7-1,4-2)==(6,2) and round(hypot(6,2),2)==6.32 and (1+9-7,2+10-4)==(3,8) and ((1+9)/2,(2+10)/2)==((7+3)/2,(4+8)/2)==(5,6)
