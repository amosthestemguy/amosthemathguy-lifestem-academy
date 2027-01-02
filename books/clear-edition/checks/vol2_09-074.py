from sympy import *
w=symbols('w',positive=True);s=sqrt
def d(L,area,A): # L in terms of w
    r=solve(w*L-area,w); assert {(simplify(v),simplify(L.subs(w,v))) for v in r if L.subs(w,v)>0}=={(simplify(a),simplify(b)) for a,b in A},(L,area,r)
for L,a,A in [(w+3,54,[(6,9)]),(w+3,108,[(9,12)]),(w+5,84,[(7,12)]),(2*w-1,45,[(5,9)]),(w+2,20,[(s(21)-1,s(21)+1)]),(17-w,66,[(6,11),(11,6)]),(14-w,48,[(6,8),(8,6)]),
 (w+2,24,[(4,6)]),(w+4,60,[(6,10)]),(2*w,72,[(6,12)]),(2*w+3,65,[(5,13)]),(w+4,9,[(s(13)-2,s(13)+2)]),(13-w,40,[(5,8),(8,5)]),(20-w,96,[(8,12),(12,8)])]: d(L,a,A)
for a,b,t,x in [(10,15,336,3),(6,8,120,2),(8,10,143,Rational(3,2)),(6,8,80,1),(9,12,180,Rational(3,2)),(20,30,1200,5)]: assert solve((a+2*w)*(b+2*w)-t,w)==[x]
for k,D,A in [(7,13,5),(5,25,15),(2,10,6),(3,15,9),(7,17,8)]: assert solve(w**2+(w+k)**2-D**2,w)==[A]
assert expand(w*(w+2))==w**2+2*w and expand(2*w+2*(w+2))==4*w+4
# added examples
d(3*w,75,[(5,15)]); d(25-w,144,[(9,16),(16,9)]); d(30-2*w,100,[(5,20),(10,10)])
assert solve((10+2*w)*(12+2*w)-168,w)==[1] and expand((10+2*w)*(12+2*w)-168-4*(w+12)*(w-1))==0
