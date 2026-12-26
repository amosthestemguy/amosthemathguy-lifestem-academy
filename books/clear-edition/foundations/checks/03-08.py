# Pictures: beads and triangle dots (1,3,6,10) checked by eye.
from readpr import check
rep=lambda u,n:u[(n-1)%len(u)]
assert rep('RRY',20)=='R' and rep('WBB',10)=='W' and rep([1,2,3,4],28)==4 and rep('SM',5)=='S'
lin=lambda d,c,m:[d*n+c for n in range(1,m+1)]
assert lin(3,2,6)==[5,8,11,14,17,20] and lin(-6,56,6)==[50,44,38,32,26,20] and 54*3==162 and 162*3==486 and lin(2,1,4)==[3,5,7,9] and lin(3,2,20)[-1]==62 and lin(4,3,20)[-1]==83 and lin(4,16,15)[:3]+lin(4,16,15)[-1:]==[20,24,28,76]
tri=[n*(n+1)//2 for n in range(1,8)]; assert tri==[1,3,6,10,15,21,28]
f=[1,1]
while len(f)<8:f.append(f[-1]+f[-2])
assert f==[1,1,2,3,5,8,13,21]
assert lin(4,0,4)==[4,8,12,16] and lin(3,4,4)==[7,10,13,16] and lin(5,3,40)[:4]==[8,13,18,23] and lin(5,3,40)[-1]==203
t=lin(-7,102,15); assert t[:4]==[95,88,81,74] and t[13]>=0>t[14]==-3
check('topics/03-08',['A, A, B',rep(['moon','star','star'],7),rep(['green','gold','gold','black'],30),rep('Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),40),lin(5,-1,6)[4:],lin(-9,109,6)[4:],[25,36],[75*5,75*25],[12+5,12+5+6],5*10-2,'$4n$','$3n+4$','$5n+3$; the 40th','$102-7n$; the 15th term, $-3$',500*12,50*2**5])
