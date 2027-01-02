from _c0104 import *
t=T('01-02'); P,E=t.P,t.E
for n,a,m in((1,38,5),(2,100,9),(3,42,6),(4,-7,5),(5,15,9),(6,-5,6),(7,42,8),(8,125,7)): E(n,a%m)
row=lambda r:'&'.join(str(r*c%5) for c in range(1,5))
assert all(row(r) in t.s for r in range(1,5)); t.hand([9])   # table printed cell by cell
sol=lambda f,m:[x for x in range(m) if f(x)%m==0]
E(10,*sol(lambda x:x+3,7));E(11,*sol(lambda x:3*x-1,5));assert sol(lambda x:2*x-3,6)==[];E(12,'No solution')
E(13,(9+50-1)%12+1); D='Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(); day=lambda d,n:D[(D.index(d)+n)%7]
E(14,day('Tuesday',100));E(15,pow(3,50,10)); M=['Eke','Orie','Afo','Nkwo'];assert M[30%4]=='Afo' and M[31%4]=='Nkwo';t.W('Afo')
for n,a,m in((1,29,6),(2,50,7),(3,63,9),(4,-4,7),(5,-17,5),(6,15,11),(7,-7,10),(8,56,5),(9,64,9),(10,13*21+8,6)): P(n,a%m)
P(11,*sol(lambda x:x+3,6));P(12,*sol(lambda x:5*x-1,7));assert sol(lambda x:4*x-2,8)==[];P(13,'No')
P(14,*[' '.join(str((r+c)%4) for c in range(4)) for r in range(4)])
P(15,f'{(7+45-1)%12+1} o');P(16,day('Friday',60));P(17,day('Wednesday',45));r=[n for n in range(41,50) if n%8==3];assert len(r)==1;P(18,*r)
P(19,f'{(6+7*5-1)%12+1} o');P(20,pow(7,35,10)); t.done()
