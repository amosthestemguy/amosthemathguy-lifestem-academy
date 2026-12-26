from _ch09_12 import *
t=T('10-09');u=lambda unit,n:unit[(n-1)%len(unit)]
def ap(s,k=2):d=s[1]-s[0];assert all(b-a==d for a,b in zip(s,s[1:]));return [s[-1]+d*(i+1) for i in range(k)]
def gp(s,k=2):r=F(s[1],s[0]);assert all(F(b,a)==r for a,b in zip(s,s[1:]));return [s[-1]*r**(i+1) for i in range(k)]
t.ex(1,'Next: '+u(['blue','blue','yellow'],10));t.ex(2,u(['red','green','green'],10),1);t.ex(3,u([1,2,3,4],30))
t.ex(4,*ap([5,8,11,14]));t.ex(5,*ap([50,44,38,32]));t.ex(6,*gp([2,6,18,54]));t.ex(7,25);T_=lambda n:n*(n+1)//2;t.ex(8,T_(5),T_(6));t.ex(9,5+8,8+13);t.ex(10,3,8,13,48);assert [5*n-2 for n in(1,2,3,10)]==[3,8,13,48]
assert [3*n+2 for n in range(1,5)]==[5,8,11,14];t.ex(11,3*20+2)
t.world(u(['gold','green','red','green'],22))
t.pr(1,T_(6));t.pr(2,36);t.pr(3,*ap([4,9,14,19]));t.pr(4,*ap([40,37,34,31]));t.pr(5,*gp([1,2,4,8]));t.pr(6,12+5,12+5+6);t.pr(7,'clap, clap, stamp');t.pr(8,u(['red','red','yellow'],20));t.pr(9,*[2*n+1 for n in(1,2,3,4)])
assert [4*n for n in(1,2,3,4)]==[4,8,12,16] and [3*n+4 for n in(1,2,3,4)]==[7,10,13,16];t.pr(10,'$4n$');t.pr(11,'$3n+4$');t.pr(12,'the %dth term'%F(83-3,4));t.pr(13,500*8);t.done()
# ex1 shows 9 beads, 3 whole units of blue blue yellow, so the next is bead 10: blue. ex2 beads 1,4,7,10 are red. Squares 1,2,3,4; triangles 1 to 4 (pr1: 2 to 5)
