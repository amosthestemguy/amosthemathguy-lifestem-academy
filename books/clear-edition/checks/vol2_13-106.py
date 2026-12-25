from vol2_ch11_13_helper import *
E,P,done=load('13-106')
src=norm(open(ROOT+'/13-106.tex').read())
def sq(L): m=mean_(L); return sum((R_(v)-m)**2 for v in L)
def tab(L): # deviation table printed beside the example
    m=mean_(L); t=''.join('%s&%s&%s\\\\'%(v,v-m,(v-m)**2) for v in map(R_,L)); assert t+'\\hline&Sum&%s'%sq(L) in src,t
def v(F,n,L,samp,sym):
    q=sq(L)/(len(L)-samp); a='='+(dec(q) if q.q in(1,2,5,10) else fmt(q)+'\\approx'+rnd(q)); r=sqrt(q); b='='+str(r) if r.is_Integer else '\\approx'+rnd(r); F(n,a,b)
D={1:[2,4,6,8,10],2:[1,3,5,7],3:[5,5,6,8],4:[2,4,6,8,10],5:[10,12,14,14,16,18],6:[3,7,8]}
for n,L in D.items(): v(E,n,L,n>3,''); tab(L)
E(7,'\\sigma=%s'%sq([7]*4)); E(8,'TeamA'); L=[6,14]; st=lambda L:(mean_(L),sqrt(sq(L)/len(L))); assert st(L)==(10,4)
a=st([t+5 for t in L]); E(9,'=%s'%a[0],'\\sigma=%s'%a[1]); a=st([3*t for t in L]); E(10,'=%s'%a[0],'=%s'%a[1],'=%s'%a[1]**2)
for n,L in {1:[4,6,8],2:[1,1,4,10],3:[3,5,5,7,10],4:[20,24,28,32]}.items(): v(P,n,L,0,'')
for n,L in {5:[4,6,8],6:[1,3,5,7],7:[2,5,6,6,11],8:[12,15,9,16]}.items(): v(P,n,L,1,'')
P(9,sqrt(49)); P(10,sq([15]*3)); P(11,'MachineB'); L=[24,36]; assert st(L)==(30,6); a=st([t-10 for t in L]); P(12,'mean%s'%a[0],'\\sigma=%s'%a[1]); a=st([2*t for t in L]); P(13,'mean%s'%a[0],'\\sigma=%s'%a[1],a[1]**2)
a=solve(5*x+20-100,x)[0]; P(14,'a=%s'%a,rnd(sqrt(sq([a+2*i for i in range(5)])/5))); done()
