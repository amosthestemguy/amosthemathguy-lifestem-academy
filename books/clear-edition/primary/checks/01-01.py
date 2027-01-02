from _c14 import *
t=T('01-01');E,P=t.E,t.P
# pictures: 3+5 counters; 4 eggs; 18 counters in rows of 10; blocks 4 tens 7 ones; grid 31-50 with 37-42 colored; blocks 52, 47; line 60-70; 5 cars, arrow at the 3rd
E(1,3+5);E(2,4-4);E(3,10+8);E(4,4*10+7,'forty-seven');E(5,83//10,83%10,'eighty-three');E(6,6*10+4)
E(7,*range(37,43));E(8,*range(63,57,-1));E(9,'52>47');assert 52>47;E(10,'63<68');assert 63<68
E(11,', '.join(map(str,sorted([35,53,29,41]))).replace(', ',',\\ '));E(12,'3rd');t.W(5*10+3,'53>49')
P(1,3*10+6);P(2,14);P(3,'ninety');P(4,46);P(5,56//10,56%10);P(6,0);P(7,'29, 30, 31');P(8,'49, 48, 47')
assert 45<54 and 91>19;P(9,'<');P(10,'>');P(11,', '.join(map(str,sorted([62,26,60,20]))));P(12,'4th');P(13,100-1,'ninety-nine')
L=sorted(10*a+b for a in(3,8) for b in(3,8));P(14,', '.join(map(str,L)),max(L))
S=[n for n in range(61,70) if n%10==n//10+3];assert len(S)==1;P(15,S[0]);t.done()
