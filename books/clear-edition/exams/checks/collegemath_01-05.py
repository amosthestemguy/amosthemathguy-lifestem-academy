from _cm import *
oe=lambda n:'even' if n%2==0 else 'odd'
fac=lambda n:[d for d in range(1,n+1) if n%d==0];pr=lambda n:len(fac(n))==2;D7='Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()
E(1,37+58,oe(95));assert all(oe(a+b)=='even' for a in range(1,20,2) for b in range(1,20,2));E(3,sum(range(1,10,2)),oe(25));E(4,7*9*13,oe(819));E(5,oe(15*22*31));assert all(oe(3*n+4)=='odd' for n in range(1,30,2));E(6,'odd')
assert all(n*(n+1)%2==0 for n in range(-9,9));E(7,'n(n+1)');E(8,f'remainder{47%6}');assert {2*n%5 for n in range(3,99,5)}=={1};E(9,'remainder1');E(10,100%7,D7[(1+100)%7]);assert [p for p in range(2,25) if pr(p) and pr(25-p)]==[2,23];E(11,'2+23');E(12,f'{len(fac(36))}factors');W(len(range(1,60,2)))
P(1,oe(124+79));P(2,oe(13*17*19));P(3,oe(8**5+1));P(4,85%9);P(5,200%7);assert [p for p in range(2,39) if pr(p) and pr(39-p)]==[2,37];P(6,2,37);P(7,len(fac(28)));P(8,len(fac(49)));P(9,72//3+1);yes(10,12*14==168,12,14);P(11,D7[(4+60)%7]);P(12,(5+6)%8)
S=[(a,b) for a in range(-7,9,2) for b in range(-6,8,2)];yes(13,all((a+b)%2 for a,b in S),'a+b');yes(14,all((n*n+1)%2==0 for n in range(1,9,2)),'n^2+1');P(15,'2n+3');P(16,6);yes(17,pr(53) and not any(map(pr,(51,57,91))),53);yes(18,{n%2 for n in range(4,99,6)}=={0},0);P(19,150%12);yes(20,[len(fac(n))%2 for n in(64,60,48,72)]==[1,0,0,0],64);P(21,'x-y');P(22,3**10%10)
done(handE=(2,13))    # algebra with 2a+1; p odd so p+1 even
