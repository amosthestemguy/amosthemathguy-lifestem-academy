from sympy import symbols,solve
x=symbols('x')
def match(s,t,p): m=dict(zip(s,t)); return ''.join(m[c] for c in p)
def eq(a,b): v=solve(a-b,x)[0]; return v,a.subs(x,v)
assert match('PQR','XYZ','QR')=='YZ' and match('PQR','XYZ','R')=='Z' and match('ABC','FDE','ABC')=='FDE'
assert [match('JKL','STU',p) for p in('JK','KL','JL')]==['ST','TU','SU']
assert 180-48-62==70 and eq(2*x-3,x+8)==(11,19) and 180-55-65==60 and eq(3*x+5,5*x-21)==(13,44) and 180-40-75==65
assert match('RST','MNP','ST')=='NP' and match('RST','MNP','R')=='M' and [match('GHK','VWX',p) for p in('GH','HK','GK')]==['VW','WX','VX']
assert match('ABC','TRS','ABC')=='TRS' and [dict(DE=7,EF=10,DF=12)[match('ABC','DEF',p)] for p in('AB','BC','AC')]==[7,10,12]
assert 180-37-81==62 and eq(3*x-2,x+8)[0]==5 and eq(5*x-4,3*x+12)==(8,36) and eq(4*x+6,6*x-22)==(14,62) and 180-90-33==57 and 31-9-12==10
assert match('ABC','DEF','AB')=='DE'
# By hand: proofs Ex 10, 11.
# Added examples (numbers above are from before they were added):
assert match('ABC','DEF','BCA')=='EFD' and dict(PQ=6,QR=8,PR=9)[match('ABC','PQR','AC')]==9 and 180-50-70==60 and eq(4*x,60*x**0)[0]==15
