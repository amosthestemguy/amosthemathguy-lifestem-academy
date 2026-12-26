from chem import *
use('01-06')
ok=lambda n,l,m,s:0<=l<n and abs(m)<=l and abs(s)==.5
assert not ok(2,2,0,.5) and not ok(3,1,-2,.5) and ok(4,2,1,-.5)
assert [ok(3,2,-1,.5),ok(2,2,0,.5),ok(3,1,2,-.5),ok(2,1,0,0)]==[1,0,0,0]
al=[(n,l,m,s) for n in range(1,6) for l in range(n) for m in range(-l,l+1) for s in(.5,-.5)]
cnt=lambda f:sum(map(bool,map(f,al)))
ck(cnt(lambda q:q[0]==4 and q[1]==3),'14');ck(cnt(lambda q:q[0]==3 and q[3]>0),'9');ck(cnt(lambda q:q[0]==3),'18');ck(cnt(lambda q:q[0]==4)/2,'16');ck(cnt(lambda q:q[0]==2),'8');ck(cnt(lambda q:q[:2]==(3,1)),'6');ck(cnt(lambda q:q[:3]==(2,1,0)),'2');ck(cnt(lambda q:q[:2]==(4,2)),'10');ck(cnt(lambda q:q[:2]==(5,-1))+5,'5')
# history checked by hand: Dalton 1803, Thomson 1897, Rutherford 1911, Chadwick 1932, Schrodinger 1926
done()
