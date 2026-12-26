from sympy import *
x=symbols('x');v=symbols('v',positive=True)
def R(p,n,dn,r,A): assert {p+s for s in solve((p+x)*(n-dn*x)-r)}==set(A),(p,n,solve((p+x)*(n-dn*x)-r))
R(10,40,2,450,[15]);R(12,200,10,2550,[15,17]);R(20,60,2,1250,[25]);R(6,100,10,640,[8]);R(20,150,5,3120,[24,26])
for a,b,r,A in [(500,20,3000,[10,15]),(200,5,1875,[15,25]),(20,1,96,[8,12]),(80,2,750,[15,25]),(90,3,600,[10,20])]: assert set(solve(x*(a-b*x)-r))==set(A)
for d,s,t,c in [(45,12,8,3),(30,8,8,2),(24,10,5,2),(75,20,8,5)]: assert solve(d/(s-v)+d/(s+v)-t,v)==[c]
for d,c,t,s in [(24,2,5,10),(36,3,5,15)]: assert [r for r in solve(d/(v-c)+d/(v+c)-t,v) if r>c]==[s]
for d,k,s in [(60,5,15),(120,10,30),(200,10,40),(12,2,4),(150,5,25),(1200,100,300)]: assert solve(d/v-d/(v+k)-1,v)==[s]
assert 50*8==400 and 120/40==3 and 10-2==8
# added examples
assert {16-r for r in solve((16-x)*(50+5*x)-840)}=={14,12} and set(solve(x*(10-x)-21))=={3,7}
assert solve(480/(200-v)+480/(200+v)-5,v)==[40] and solve(300/v-300/(v+10)-1,v)==[50]
