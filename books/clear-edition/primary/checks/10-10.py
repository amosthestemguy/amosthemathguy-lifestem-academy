from _ch09_12 import *
t=T('10-10')
def r(f,ex,*q):# the rule must fit every given example, then it gives the answer
    for a,b in ex:assert f(*(a if isinstance(a,tuple) else (a,)))==b,(a,b)
    return f(*q)
t.ex(1,r(lambda n:3*n,[(3,9),(5,15),(8,24)],11));t.ex(2,r(lambda n:2*n+3,[(2,7),(4,11),(6,15)],9));t.ex(3,r(lambda n:F(n,2)-1,[(10,4),(16,7),(20,9)],30));t.ex(4,r(lambda n:n*n+1,[(2,5),(3,10),(4,17)],6))
t.ex(5,r(lambda a,b:a*b,[((3,4),12),((5,2),10)],6,7));t.ex(6,r(lambda a,b:2*(a+b),[((3,4),14),((5,2),14)],7,5));t.ex(7,r(lambda a,b:a-b,[((8,2),6),((12,5),7)],20,4));t.ex(8,r(lambda a,b:a*a+b,[((3,2),11),((4,5),21)],5,6))
M=[[2,7,6],[9,5,1],[4,3,8]];assert all(sum(x)==15 for x in M+list(zip(*M))+[(2,5,8),(6,5,4)]);t.ex(9,7,3);t.ex(10,r(lambda a,b:2*a+b,[((3,4),10)],6,5));t.ex(11,(4+6)*4)
t.world(r(lambda n:3*n+1,[(1,4),(3,10),(5,16)],8))
t.pr(1,17);t.pr(2,r(lambda n:n+7,[(4,11),(6,13),(9,16)],20));t.pr(3,r(lambda n:4*n,[(2,8),(5,20),(7,28)],9));t.pr(4,r(lambda n:2*n+1,[(4,9),(6,13),(10,21)],7));t.pr(5,r(lambda n:n*n,[(2,4),(3,9),(5,25)],9));t.pr(6,r(lambda n:n*n+2,[(1,3),(2,6),(3,11),(4,18)],5))
t.pr(7,r(lambda a,b:a*b,[((2,3),6),((4,5),20)],6,7));t.pr(8,r(lambda a,b,c:a*b+c,[((2,3,4),10),((5,1,2),7)],4,2,5));t.pr(9,3*7-4);M=[[9,2,7],[4,6,8],[5,10,3]];assert all(sum(x)==18 for x in M+list(zip(*M)));t.pr(10,10)
t.pr(11,r(lambda a,b:a*a+b*b,[((3,2),13),((4,5),41)],5,6));t.pr(12,r(lambda n:n*n+3,[(2,7),(3,12),(4,19),(5,28)],10));t.done()
# machines: touch 2,4,7 -> 5,9,15 (double, add 1); pr1 8 -> 17
