from sympy import *
x=symbols('x',positive=True);R=Rational
def best(e,k,hi=None):  # stationary point of the right kind
    r=[s for s in solve(diff(e,x),x) if (diff(e,x,2).subs(x,s)<0)==(k=='max')];assert len(r)==1;return r[0],e.subs(x,r[0])
M=lambda e:best(e,'max');m=lambda e:best(e,'min')
assert M(x*(20-x))==(10,100) and m(x+36/x)==(6,12) and M(x*(80-2*x))==(20,800) and M(x*(24-x))==(12,144) and m(2*x+200/x)==(10,40)
V=x*(12-2*x)**2;assert expand(V)==144*x-48*x**2+4*x**3 and M(V)==(2,128) and diff(V,x,2).subs(x,2)==-48 and m(x**2+4*x*32/x**2)==(4,48)
assert m(2*pi*x**2+2*pi*x*54/x**2)[0]==3 and 54/9==6 and M(600*x-10*x**2-5000)==(30,4000) and M((500-10*x)*(100+5*x))[0]==15 and expand((500-10*x)*(100+5*x))==50000+1500*x-50*x**2
assert M(x*(20-x))[1]==100 and M((20+x)*(60-2*x))==(5,1250)
assert M(x*(14-x))[1]==49 and m(x+25/x)[1]==10 and m(x**2+(12-x)**2)[1]==72 and M(x*(18-x))[1]==81 and M(x*(60-2*x))[1]==450 and m(2*x+98/x)[1]==28 and m(2*x+128/x)[1]==32
assert M(x*(18-2*x)**2)==(3,432) and m(x**2+432/x)[1]==108 and m(2*x**2+500/x)[1]==150 and m(2*pi*x**2+32*pi/x)[0]==2 and 16/4==4 and M(900*x-15*x**2)[1]==13500
assert m(2*x+7200/x)[0]==60 and M(2+12*x-3*x**2)[1]==14 and 200-10*M((200-10*x)*(40+4*x))[0]==150 and M(x*(30-2*x))==(R(15,2),R(225,2)) and M(x*(10-x))[1]==25
assert M((12-x)*x**2)[0]==8
print('ok')
