from vol2_ch11_13_helper import *
E,P,done=load('13-111')
new=[6, 10, 15, 19]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def r(L):
    xs,ys=zip(*L); a,b=mean_(xs),mean_(ys); return float(sum((u-a)*(v-b) for u,v in L)/sqrt(sum((u-a)**2 for u in xs)*sum((v-b)**2 for v in ys)))
# r of every plotted cloud (the three small pictures, then the examples and practice)
assert r([(1,1.2),(2,2.4),(2.8,2.5),(3.6,4),(4.7,4.3),(5.5,5.8),(6.8,6.5)])>.95 and r([(1,6.6),(2,5.9),(2.8,4.7),(3.6,4.6),(4.7,3),(5.5,2.6),(6.8,1.1)])<-.95 and abs(r([(1,5),(1.8,1.6),(2.8,6.3),(3.7,3),(4.6,6),(5.5,1.5),(6.7,4.6)]))<.1
assert r([(1,3),(2,5),(3,6),(4,9),(5,10)])>.9; E(1,'positive'); assert r([(1,9),(2,8),(3,5),(4,4),(5,2)])<-.9; E(2,'negative')
E(3,'strongnegative'); E(4,'almostno'); E(5,'r=-0.9') # by definition of r
E(6,'='+dec(2.4*6+5)); E(7,'x=%s'%solve(24*x/10+5-29,x)[0]); E(8,'2.4moreponits'.replace('ponits','points'))
def ln(p,q): m=Rational(q[1]-p[1],q[0]-p[0]); return m,p[1]-m*p[0]
m,b=ln((1,4),(5,14)); E(9,'y=%sx+%s'%(dec(m),dec(b)),'='+dec(3*m+b)); E(10,'='+dec(8*m+b)); m,b=ln((2,20),(6,12)); E(11,'y=%sx+%s'%(m,b),'=%s'%(5*m+b)); m,b=ln((1,10),(9,50)); E(12,'y=%sx+%s'%(m,b),'=%s'%(4*m+b))
E(13,rnd(Rational(400,92))+'\\%'); assert Rational(96-90,92-90)==3; E(14,rnd(Rational(500,45))+'\\%'); assert Rational(50-40,45-40)==2; E(15,'No')
assert r([(1,2),(2,3),(3,5),(4,5),(5,8)])>.9; P(1,'positive'); assert r([(1,10),(2,7),(3,6),(4,3),(5,1)])<-.9; P(2,'negative'); P(3,'strongpositive'); P(4,'almostno'); P(5,'r=-0.8'); P(6,'No')
P(7,3*7+12); P(8,40-15); P(9,Rational(45-12,3)); P(10,'1.8cm'); P(11,'y=%sx+%s'%ln((2,7),(6,19))); m,b=ln((1,30),(5,10)); P(12,'y=%sx+%s'%(m,b),3*m+b); P(13,'extrapolation'); P(14,'%s\\%%'%Rational(1000,200)); P(15,'No')
# added examples
A4(1,'strongnegative'); A4(2,'x=%s'%solve(-12*x+60,x)[0]); m,b=ln((2,3),(6,11)); assert (m,b)==(2,-1); A4(3,'y=2x-1','=%s'%(4*m+b)); A4(4,'%s\\%%'%Rational(2600,520))
done()
