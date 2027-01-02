# every real solution is found by scanning the original equation and bisecting; answers compared with that
from math import *
lg=lambda v,b=10:log(v)/log(b)
def roots(f,lo=-10,hi=120,n=13007):
    R=[];p=None
    for i in range(n+1):
        x=lo+(hi-lo)*i/n
        try:v=f(x)
        except (ValueError,OverflowError):p=None;continue
        if p and p[1]*v<0:
            a,b=p[0],x
            for _ in range(80):
                m=(a+b)/2
                if f(a)*f(m)<=0:b=m
                else:a=m
            R.append(a)
        p=(x,v)
    return R
def ck(f,*A,hi=120):
    r=roots(f,hi=hi); assert len(r)==len(A) and all(abs(a-b)<1e-6 for a,b in zip(r,sorted(A))),(r,A)
ck(lambda x:3**(2*x-1)-27,2,hi=20);ck(lambda x:2**x-16,4,hi=20);ck(lambda x:5**(x+1)-25,1,hi=20);ck(lambda x:3**x-1/9,-2,hi=20);ck(lambda x:4**x-8,1.5,hi=20)
ck(lambda x:5**x-40,log(40)/log(5),hi=20);ck(lambda x:5*exp(.2*x)-60,5*log(12),hi=40);ck(lambda x:4*exp(.3*x)-20,log(5)/.3,hi=40);ck(lambda x:exp(2*x)+3-10,log(7)/2,hi=20);ck(lambda x:3**(x+1)-20,log(20)/log(3)-1,hi=20)
ck(lambda x:3+2*log(x)-7,exp(2));ck(lambda x:lg(x)-2,100);ck(lambda x:lg(x,2)-5,32);ck(lambda x:log(x),1)
ck(lambda x:lg(x,2)+lg(x-2,2)-3,4);ck(lambda x:lg(x,3)+lg(x-6,3)-3,9);ck(lambda x:lg(x+3)-lg(x)-1,1/3);ck(lambda x:log(x+2)-log(3*x-4),3)
ck(lambda x:2**(2*x)-5*2**x+4,0,2,hi=20);ck(lambda x:2**(2*x)-6*2**x+8,1,2,hi=20);ck(lambda x:exp(2*x)-exp(x)-6,log(3),hi=20)
assert [round(v,3) for v in(log(40)/log(5),5*log(12),log(5)/.3,log(7)/2,log(20)/log(3)-1,exp(2),log(3))]==[2.292,12.425,5.365,.973,1.727,7.389,1.099]
# practice
P=[(lambda x:2**x-64,6),(lambda x:3**(x+1)-81,3),(lambda x:2**(3*x-1)-32,2),(lambda x:9**x-27,1.5),(lambda x:5**x-1/125,-3),(lambda x:2**x-9,log(9)/log(2)),(lambda x:4*exp(.5*x)-36,2*log(9)),(lambda x:exp(x)-5-7,log(12)),(lambda x:7**(x-2)-50,2+log(50)/log(7))]
for f,a in P: ck(f,a,hi=20)
for f,a in [(lambda x:lg(x,3)-4,81),(lambda x:5*lg(x)-1-9,100),(lambda x:lg(3*x+1,2)-4,5),(lambda x:lg(x,4)+lg(x-6,4)-2,8),(lambda x:lg(x)+lg(x+3)-1,2),(lambda x:lg(x+6,2)-lg(x,2)-2,2)]: ck(f,a)
ck(lambda x:3**(2*x)-10*3**x+9,0,2,hi=20)
assert [round(v,3) for v in(log(9)/log(2),2*log(9),log(12),2+log(50)/log(7))]==[3.17,4.394,2.485,4.01]
# added examples
assert abs(log(27)/log(3)-3)<1e-9 and 2*3**3==54 and abs(lg(2*5-1,3)-2)<1e-9 and [25**x-6*5**x+5 for x in(0,1)]==[0,0]
