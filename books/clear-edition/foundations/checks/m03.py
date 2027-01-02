from fractions import Fraction as F; from readpr import check
P=lambda n:15*n-(6+2)*n-28; Q=lambda n:12*n-8*n-10
assert all(P(n)==7*n-28 for n in range(9)) and [3*w+2 for w in (1,2,3,4)]==[5,8,11,14]
n0=next(n for n in range(99) if P(n)>=100); same=[n for n in range(99) if P(n)==Q(n)]; assert P(12)>Q(12) and P((63+28)//7)==63
you=(23-5)//2; assert you+you+5==23
check('missions/03',['15n','8n+28','$P=7n-28$; \\$%d'%P(10),next(n for n in range(9) if P(n)==0),'%d pairs'%n0,r'\dfrac{P+28}{7}$; %d pairs'%((63+28)//7),'$3w+2$; %d pairs'%(3*12+2),(you,you+5),'%d pairs; the first'%same[0]])
