from math import sqrt,isclose
# T(a,h,k): y=a f(x-h)+k built from the described moves must equal the printed rule
sq=lambda x:x*x
def same(rule,f,a,h,k,X=range(-5,6),r=1): return all(isclose(rule(x),a*f(r*(x-h))+k) for x in X)
rt=lambda x:sqrt(x); P=range(6,12)
assert same(lambda x:x*x+3,sq,1,0,3) and same(lambda x:(x-2)**2,sq,1,2,0) and same(lambda x:(x+4)**2,sq,1,-4,0)
assert same(lambda x:sqrt(x)-3,rt,1,0,-3,P) and same(lambda x:sqrt(x-3),rt,1,3,0,P) and same(lambda x:-x*x,sq,-1,0,0) and same(lambda x:sqrt(-x),rt,1,0,0,range(-9,0),-1)
assert same(lambda x:3*x*x,sq,3,0,0) and same(lambda x:x*x/2,sq,.5,0,0) and same(lambda x:(x-1)**2-3,sq,1,1,-3) and [(x-1)**2-3 for x in (0,2,3)]==[-2,-2,1]
assert same(lambda x:(x+3)**2-4,sq,1,-3,-4) and same(lambda x:-2*sqrt(x)+1,rt,-2,0,1,P) and -2*sqrt(4)+1==-3 and same(lambda x:2*(x+1)**2-3,sq,2,-1,-3)
assert same(lambda x:abs(x+3)+2,abs,1,-3,2) and same(lambda x:-2*x*x+5,sq,-2,0,5)
pt=lambda p,a,h,k:(p[0]+h,a*p[1]+k); assert pt((1,4),1,3,-2)==(4,2)
# practice
assert same(lambda x:x*x+5,sq,1,0,5) and same(lambda x:(x+7)**2,sq,1,-7,0) and same(lambda x:abs(x-6),abs,1,6,0) and same(lambda x:-sqrt(x),rt,-1,0,0,P) and same(lambda x:4*x*x,sq,4,0,0) and same(lambda x:abs(x)/3,abs,1/3,0,0)
assert same(lambda x:(x+4)**2-1,sq,1,-4,-1) and same(lambda x:-(x-2)**2+9,sq,-1,2,9) and same(lambda x:-3*(x-5)**2,sq,-3,5,0) and same(lambda x:2*sqrt(x+1)-6,rt,2,-1,-6,P)
f=lambda x:(x+2)**2-4; g=lambda x:-x*x+3; assert (f(-2),f(-4),f(0),g(0),g(-1),g(1))==(-4,0,0,3,2,2)
assert same(lambda x:sqrt(x-4)-1,rt,1,4,-1,P) and same(lambda x:-abs(x+2),abs,-1,-2,0) and pt((2,7),1,3,4)==(5,11) and pt((-1,3),-2,0,0)==(-1,-6)
# added examples: 9, 14, 18, 19
assert same(lambda x:(x+5)**2,sq,1,-5,0) and same(lambda x:-abs(x-2)+3,abs,-1,2,3) and [-abs(x-2)+3 for x in (2,5,-1)]==[3,0,0]
assert same(lambda x:sqrt(-x)+2,rt,1,0,2,range(-9,0),-1) and pt((3,-2),2,-1,5)==(2,1)
