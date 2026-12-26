from vol2_ch11_13_helper import *
E,P,done=load('11-096')
new=[4, 8, 15, 22]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def am(A): c=A.cols-1; return '\\amx{'+'c'*c+'|c}'+fmt(A)[3:]
def aug(eq,V): A,B=linear_eq_to_matrix(eq,V); return A.row_join(B)
def ro(A,i,f): A=A.copy(); A[i,:]=f(A); return A
V2,V3=(x,y),(x,y,z)
E(1,am(aug((x+2*y-5,3*x-y-1),V2))); E(2,am(aug((x+2*y+z-8,2*x-y+z-3,3*x+y-z-2),V3))); E(3,am(aug((x-z-4,2*y+z-1,x+3*y),V3)))
A=M([1,2,5],[3,-1,1]); B=ro(A,1,lambda A:A[1,:]-3*A[0,:]); E(4,am(B)); E(5,am(ro(B,1,lambda A:-A[1,:]/7))); E(6,am(M([1,3,0],[2,5,1])))
def sol(F,n,A,V): r=solve([sum(A[i,j]*V[j] for j in range(len(V)))-A[i,-1] for i in range(A.rows)],V); F(n,*['%s=%s'%(v,fmt(r[v])) for v in V])
sol(E,7,M([1,3,11],[0,1,3]),V2); sol(E,8,M([2,-1,4],[0,5,-10]),V2); sol(E,9,M([1,2,-1,3],[0,1,4,9],[0,0,3,6]),V3)
sol(E,10,A,V2); E(10,am(A),am(B)); A=M([1,3,0],[2,5,1]); sol(E,11,A,V2); E(11,am(A),am(ro(A,1,lambda A:A[1,:]-2*A[0,:])))
A=M([2,4,2],[3,1,13]); sol(E,12,A,V2); A=ro(A,0,lambda A:A[0,:]/2); E(12,am(A),am(ro(A,1,lambda A:A[1,:]-3*A[0,:])))
def two(A,a,b): A=ro(A,1,lambda A:A[1,:]-a*A[0,:]); return ro(A,2,lambda A:A[2,:]-b*A[0,:])
A=aug((x+y+z-6,2*x-y+z-3,x+2*y-z-2),V3); sol(E,13,A,V3); B=two(A,2,1); C=B.copy(); C.row_swap(1,2); E(13,am(A),am(B),am(C),am(ro(C,2,lambda A:A[2,:]+3*A[1,:])))
def t(n,eq,a,b):
    A=aug(eq,V3); B=two(A,a,b); C=ro(B,2,lambda A:A[2,:]-A[1,:]); E(n,am(B),am(C)); return A
sol(E,14,t(14,(x+2*y+z-3,2*x-y+z-9,3*x+y-z-6),2,3),V3); sol(E,15,t(15,(x+y-z-1,x+2*y+z-7,2*x+3*y+2*z-10),1,2),V3)
A=M([1,2,3],[2,4,7]); assert not solve((x+2*y-3,2*x+4*y-7),V2); E(16,am(A),am(ro(A,1,lambda A:A[1,:]-2*A[0,:])),'Nosolution')
A=M([1,-3,2],[-2,6,-4]); E(17,am(A),am(ro(A,1,lambda A:A[1,:]+2*A[0,:])),'Infinitelymany')
A=t(18,(x+y+z-2,x+2*y+3*z-5,2*x+3*y+4*z-7),1,2); assert A.rank()==A[:,:3].rank()==2; E(18,'infinitelymany')
P(1,am(aug((4*x-y-3,x+6*y+2),V2))); P(2,am(aug((x+z-5,y-2*z,3*x+y-7),V3)))
P(3,am(ro(M([1,3,2],[4,7,3]),1,lambda A:A[1,:]-4*A[0,:]))); P(4,am(ro(M([3,-6,12],[1,5,-3]),0,lambda A:A[0,:]/3)))
sol(P,5,M([1,4,6],[0,1,2]),V2); sol(P,6,M([1,1,2,9],[0,1,-1,-1],[0,0,2,6]),V3)
for n,eq in {7:(x+y-6,2*x-y-3),8:(x-2*y-7,3*x+y),9:(3*x+4*y-2,x+2*y),10:(2*x+6*y-8,5*x+3*y-8)}.items(): sol(P,n,aug(eq,V2),V2)
assert solve((x+4*y-1,2*x+8*y-5),V2)==[]; P(11,'nosolution'); assert M([1,4,1],[3,12,3]).rank()==1; P(12,'infinitelymany')
sol(P,13,aug((x+y+z-2,x+2*y+3*z-1,2*x+y+z-5),V3),V3); sol(P,14,aug((x-y+z-4,2*x+y-z+1,x+y+z-2),V3),V3)
# added examples
A4(1,am(aug((2*x+y-4,3*x-y-1),V2))); A4(2,am(ro(M([1,4,3],[2,5,1]),1,lambda A:A[1,:]-2*A[0,:])))
A=aug((x+y-10,5*x+2*y-32),V2); A4(3,am(A),am(ro(A,1,lambda A:A[1,:]-5*A[0,:])),'x=4','y=6'); assert solve((x+y-10,5*x+2*y-32),V2)=={x:4,y:6}
q=(x+y+z-1,x+2*y+z-3,2*x+3*y+2*z-5); B=two(aug(q,V3),1,2); A4(4,am(B),am(ro(B,2,lambda A:A[2,:]-A[1,:])),'nosolution'); assert solve(q,V3)==[]
done()
