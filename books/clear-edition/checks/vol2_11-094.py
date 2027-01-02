from vol2_ch11_13_helper import *
E,P,done=load('11-094')
new=[4, 8, 14, 15]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def sysm(F,n,*eq): A,B=linear_eq_to_matrix(eq,[x,y]); F(n,fmt(A)+'\\mx{x\\\\y}='+fmt(B))
sysm(E,1,2*x+y-5,x+y-3); sysm(E,2,4*x-3*y-7,-x+2*y); sysm(E,3,x-7+2*y,3*x+5*y-1)
E(4,M([1,-1],[-1,2])*M([5],[3])); E(5,M([1,-2],[-1,3])*M([7],[3])); E(6,M([3,-1],[-4,2])*M([8],[10])/2)
def s(F,n,*eq): r=solve(eq,[x,y]); F(n,'x='+fmt(r[x]),'y='+fmt(r[y]))
s(E,7,4*x+3*y-10,x+y-3); 
import vol2_ch11_13_helper as h
def ex(n,A,B): X=M(*A).inv()*Matrix(B); E(n,M(*A).inv() if M(*A).det()==1 else M(*A).adjugate(), fmt(X).replace('\\\\','\\\\[3pt]') if n==10 else X)
ex(8,([2,3],[1,2]),[1,-1]); ex(9,([3,2],[1,4]),[4,-2]); ex(10,([4,2],[2,6]),[3,4]); assert M([1,2],[2,4]).det()==0; E(11,'No')
sysm(P,1,3*x+5*y-2,x-4*y-6); sysm(P,2,2*x-y-9,x+y)
P(3,M([5,-2],[-2,1])*M([4],[9])); P(4,M([2,-1],[-3,2])*M([8],[13])); P(5,M([1,2],[-1,1])*M([6],[-3])/3)
s(P,6,2*x+y-7,x+y-5); s(P,7,5*x+2*y-11,2*x+y-5); s(P,8,3*x+4*y-1,2*x+3*y); s(P,9,x-2*y-8,-x+3*y+11); s(P,10,2*x+3*y-13,4*x+y-11)
s(P,11,3*x-2*y+1,5*x+y-20); s(P,12,6*x+5*y+8,2*x-3*y-16); s(P,13,2*x+4*y-3,6*x-4*y-1); assert M([3,-1],[6,-2]).det()==0; P(14,'No')
# added examples
sysm(lambda n,*v:A4(1,*v),1,3*x-12,x-2*y-5); A4(2,M([2,-1],[-1,1])*M([3],[2]))
A4(3,M([1,3],[2,4]).adjugate(),M([1,3],[2,4]).inv()*M([2],[6])); A4(4,M([2,1],[1,1]).inv(),M([2,1],[1,1]).inv()*M([25],[16]))
done()
