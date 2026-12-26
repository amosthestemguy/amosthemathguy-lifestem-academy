from math import *
lg=lambda x,b:log(x)/log(b); ok=lambda a,b:abs(a-b)<1e-9
def pts(f,*P):
    for x,y in P: assert ok(f(x),y),(x,y,f(x))
pts(lambda x:lg(x,2),(1,0),(2,1),(4,2),(.5,-1)); pts(lambda x:lg(x+3,2),(-2,0),(-1,1),(1,2),(5,3)); assert round(lg(3,2),2)==1.58
pts(lambda x:lg(x,3)+2,(1,2),(3,3),(1/9,0),(9,4)); pts(lambda x:-log(x),(1,0),(e,-1))
pts(lambda x:lg(x,3)-2,(9,0)); pts(lambda x:2*lg(x+1,3),(0,0))
# asymptote: argument m*x+c is 0 at -c/m; domain is right of it if m>0, left if m<0
A=lambda m,c:(-c/m,'>' if m>0 else '<')
assert [A(1,-2),A(1,-1),A(-1,2)]==[(2,'>'),(1,'>'),(2,'<')]
def inv(f,g):
    for x in(-1,.5,2): assert ok(f(g(x)),x)
inv(lambda x:lg(x-1,2),lambda x:2**x+1); inv(lambda x:lg(x,3)+4,lambda x:3**(x-4)); inv(lambda x:lg(x+5,2),lambda x:2**x-5)
# practice
assert [A(1,0),A(1,7),A(-1,5),A(2,-8)]==[(0,'>'),(-7,'>'),(5,'<'),(4,'>')]
pts(lambda x:lg(x,5),(1,0)); pts(lambda x:lg(x,2)-3,(8,0)); pts(lambda x:lg(x-4,2),(5,0))
pts(lambda x:lg(x-1,2),(2,0),(3,1),(5,2)); pts(lambda x:-lg(x,2),(1,0),(2,-1),(4,-2)); pts(lambda x:lg(x,3)-1,(1,-1),(3,0),(9,1))
inv(lambda x:lg(x+2,5),lambda x:5**x-2)
for x in(.5,2,7): assert ok(3**((lg(x,3)+1)-1),x)
assert ok(lg(3+1,2),2)
# added examples
assert ok(lg(10-2,2),3) and all(ok(lg(5**(t+2),5)-2,t) for t in(-3,0,1.5,4)) and -4.9+5>0>-5.1+5
