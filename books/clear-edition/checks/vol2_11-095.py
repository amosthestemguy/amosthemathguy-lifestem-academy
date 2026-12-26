from vol2_ch11_13_helper import *
E,P,done=load('11-095')
new=[6, 7, 11, 15]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def cr(eq,V):
    A,B=linear_eq_to_matrix(eq,V); D=A.det(); out=[]
    for i in range(len(V)): C=A.copy(); C[:,i]=B; out.append(C.det())
    return D,out
def e(n,*eq,V=(x,y)):
    D,L=cr(eq,V); t=norm(EX[n-1]); assert D!=0
    vals=[d/D for d in L]
    E(n,*['='+fmt(d) for d in [D]+L],*['='+fmt(q) for q in vals]); assert all(q.subs(dict(zip(V,vals)))==0 for q in eq)
EX=['']*20
e(1,2*x+3*y-12,x-y-1); e(2,3*x+y-9,x+2*y-8); e(3,5*x-2*y-16,3*x+4*y+6); e(4,4*x+3*y-5,2*x-6*y+5); e(5,3*x-2*y-1,y-x-1)
def z0(F,n,*eq):
    r=solve(eq,[x,y]); D,L=cr(eq,(x,y)); assert D==0; F(n,'nosolution' if r==[] else 'infinitelymanysolutions'); assert (r==[])==any(L)
z0(E,6,2*x+4*y-6,x+2*y-5); z0(E,7,2*x+4*y-6,x+2*y-3); z0(E,8,3*x-y-4,-6*x+2*y-1)
V=(x,y,z); e(9,x+y+z-6,x-y+z-2,2*x+y-z-1,V=V); e(10,2*x+y+z-4,x-y+2*z-5,3*x+2*y-z-3,V=V); e(11,x+2*y-4,y-z-3,x+z,V=V)
def p(n,*eq,V=(x,y)): r=solve(eq,V); P(n,*['%s=%s'%(v,fmt(r[v])) for v in V])
D,L=cr((4*x+y-2,3*x+2*y-9),(x,y)); P(1,'D=%s'%D,'D_x=%s'%L[0],'D_y=%s'%L[1]); p(2,4*x+y-2,3*x+2*y-9); p(3,x+y-7,2*x-y-8); p(4,2*x+5*y-1,x+3*y); p(5,3*x-2*y-4,5*x+2*y-12)
p(6,4*x+3*y+1,2*x-5*y-19); p(7,6*x+4*y-5,2*x-4*y+1); p(8,2*x-3*y+4,x+y-3); z0(P,9,x-3*y-2,2*x-6*y-5); z0(P,10,x-3*y-2,2*x-6*y-4)
p(11,x+y+z-4,x-y+z-2,x+y-z,V=V); p(12,2*x-y+z-3,x+y+z-6,x-y+2*z-5,V=V); p(13,x+y-1,y+z-4,x+z-7,V=V)
# added examples
def g(i,V,*eq):
    D,L=cr(eq,V); A4(i,*['='+fmt(d) for d in [D]+L]); r=solve(eq,V)
    if D!=0: A4(i,*['%s='%v for v in V],*['='+fmt(d/D) for d in L]); assert [r[v] for v in V]==[d/D for d in L]
    else: assert not any(L) and r; A4(i,'infinitelymany')
g(1,(x,y),3*x+y-5,x+2*y-5); g(2,(x,y),2*x+3*y-12,4*x+y-14); g(3,(x,y),x-2*y-3,3*x-6*y-9); g(4,V,x+y-5,y+z-7,x+z-6)
done()
