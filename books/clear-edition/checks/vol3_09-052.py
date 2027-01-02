# Statements solved by hand; every truth value below is tested on cases.
imp=lambda p,q:(not p) or q
def forms(p,q,D):  # conditional, converse, inverse, contrapositive over the domain D
    return tuple(all(f(p(d),q(d)) for d in D) for f in (imp,lambda a,b:imp(b,a),lambda a,b:imp(not a,not b),lambda a,b:imp(not b,not a)))
TF=(True,False,False,True)
quad=[(4,1,1),(4,2,5),(3,1,1)]                       # (sides, a, b)
assert forms(lambda f:f[0]==4 and f[1]==f[2],lambda f:f[0]==4,quad)==TF        # Ex 4
ang=[(True,60,60),(False,35,35),(False,20,50)]       # (vertical?, measures)
assert forms(lambda f:f[0],lambda f:f[1]==f[2],ang)==TF                        # Ex 5
R=range(-60,61)
assert forms(lambda x:x==3,lambda x:x*x==9,R)==TF                              # Ex 6
pairs=[(True,100,80),(False,100,80),(False,30,40)]   # (linear pair?, measures)
assert forms(lambda f:f[0],lambda f:f[1]+f[2]==180,pairs)==TF                  # Ex 10: biconditional false
assert forms(lambda a:a==42,lambda a:0<a<90,range(1,180))==TF                  # Pr 7-8
assert forms(lambda n:n%6==0,lambda n:n%2==0,R)==TF and forms(lambda n:n%6==0,lambda n:n%2==0,[8])[1:3]==(False,False)  # Pr 9, 11
assert forms(lambda x:x+2==7,lambda x:x==5,R)==(True,)*4                       # Pr 14
# added examples
assert all((n%10==0)==(str(n)[-1]=='0') for n in range(1000))
