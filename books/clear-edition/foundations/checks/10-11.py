from _c10 import *
ex,pr=load('10-11'); assert (len(ex),len(pr))==(10,13); a,b=symbols('a b')
def s(e,f,want): assert solve([e,f],[a,b])=={a:want[0],b:want[1]},want
def lines(i,**v): # every printed line of example i is true for the answer
    for w in rowseq(ex[i-1][1]):
        l,r=w.split('='); assert simplify((L(l)-L(r)).subs({Symbol(k):z for k,z in v.items()}))==0,(i,w)
s(a+b-20,a-b-4,(12,8)); lines(1,x=12,y=8)
s(3*a+2*b-1300,2*a+5*b-2150,(200,350)); lines(2,p=200,b=350)
s(a+b-200,5*a+3*b-840,(120,80)); lines(3,a=120,c=80)
s(a+b-30,2*a+4*b-80,(20,10)); lines(4,h=20,g=10)
s(2*a+2*b-40,a-b-4,(12,8)); lines(5,l=12,w=8)
s(a-3*b,a+10-2*(b+10),(30,10)); lines(6,f=30,s=10)
assert [n for n in range(10,100) if n//10+n%10==9 and n%10*10+n//10==n+27]==[36]; lines(7,t=3,u=6)
s(a+b-Rational(24,2),a-b-Rational(24,3),(10,2)); lines(8,b=10,r=2)
s(a+b-2000,4*a+6*b-9600,(1200,800)); lines(9,x=1200,y=800)
assert solve(900*a-20000-500*a)==[50]; lines(10,n=50,c=45000,m=45000)
s(a+b-40,4*a+2*b-124,(22,18))
# story puzzle: 100 birds for 100 coins can be done
assert [(c,h,100-c-h) for c in range(21) for h in range(34) if (100-c-h)%3==0 and 15*c+9*h+100-c-h==300]
s(a+b-15,a-b-3,(9,6)); s(a+b-444,b-2*a,(148,296)); s(2*a+3*b-700,a+b-300,(200,100)); s(5*a+2*b-270,3*a+2*b-210,(30,60))
s(a+b-180,b-a-30,(75,105)); s(a+b-12,b-2*a,(4,8)); s(2*a+2*b-44,a-2*b+5,(13,9)); s(a+b-32,a-4-2*(b-4),(20,12))
s(a+b-18,2*a+3*b-41,(13,5)); assert [n for n in range(10,100) if n//10+n%10==11 and n%10*10+n//10==n+45]==[38]
s(a+b-750,a-b-500,(625,125)); s(a+b-3000,5*a+7*b-18000,(1500,1500)); assert solve(50*a-600-20*a)==[20]; print('ok')
