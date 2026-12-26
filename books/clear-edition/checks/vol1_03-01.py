from vol1_ch3_ch4_tools import *
a,b,c,d,h,k,m,n,p,q,r,t,w,x,y=symbols('a b c d h k m n p q r t w x y')
want={1:x+9,2:k-12,3:7*t,4:m/3,5:n/2,6:2*y-5,7:x**2+3,8:x/5+9,9:4*a+6,10:4*(a+6),18:25*q+10*d}
L=lambda k,n:last('03-01',k,n)
ex={i:same(L('ex',i),v) for i,v in want.items()}
# 11-14 are words, read by hand: x-8, y/4, 3n+1, 2(m-5)
ex.update({11:1,12:1,13:1,14:1,15:same(L('ex',15),(4*t+6).subs(t,5)),16:same(L('ex',16),(2*m+3).subs(m,12)),17:same(L('ex',17),(15*n+25).subs(n,12))})
pr={i:same(L('pr',i),v) for i,v in {1:n+6,2:w-10,3:9*c,4:p/8,5:2*n-7,6:y**2+4,7:x/6-1,8:3*(b+2),13:2*x+30,14:2*b+4,15:60*h+m}.items()}
# 9-12 are words, read by hand: x+12, 5k-2, a^2-10, 4(r+3); 16: n+1, n+2
pr.update({9:1,10:1,11:1,12:1,16:1})
assert (2*x+30).subs(x,7)==44 and (2*b+4).subs(b,6)==16
run('03-01',ex,pr)
