from vol2_ch11_13_helper import *
E,P,done=load('13-107')
new=[5, 10, 11, 17]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
zz=lambda v,m,s:'='+dec(Rational(v-m,s))
E(1,zz(85,75,5)); E(2,zz(68,80,6)); E(3,zz(640,500,100)); E(4,zz(47,50,4)); E(5,'=%s'%(40+4*1.5).__int__()); E(6,'=%d'%(70-10)); E(7,'=33'); E(8,zz(88,80,5),zz(75,65,8),'Ana')
W={1:68,2:95,3:Rational('99.7')}
def below(k): return 50+(W[abs(k)]/S(2) if k>0 else -W[abs(k)]/S(2)) if k else S(50)
# the rounded rule agrees with the true normal curve to within half a percent
for q,w in W.items(): assert abs(float(erf(q/sqrt(2)))*100-float(w))<.5
sd=lambda v,m,s:(v-m)//s
E(9,'68\\%'); assert (sd(162,170,8),sd(178,170,8))==(-1,1); E(10,170-16,170+16); E(11,'=%s\\%%'%(100-below(1))); E(12,'=%s\\%%'%dec(below(-2))); E(13,'=%s\\%%'%dec(below(1)-below(-2)))
z1=lambda v,m,s:dec(Rational(v-m,s))
P(1,z1(90,78,6)); P(2,z1(52,60,8)); P(3,z1(430,500,100)); P(4,z1(33,24,6)); P(5,20+12); P(6,100-15); P(7,'Test1','z='+z1(84,78,4),'z='+z1(91,85,5)); P(8,'95\\%'); P(9,'50\\%')
P(10,'%s\\%%'%(below(1)-below(-1))); P(11,'30and90'); P(12,dec(100-below(2))+'\\%'); P(13,'%s\\%%'%below(-1)); P(14,dec(below(2)-below(-1))+'\\%')
# added examples
A4(1,zz(50,62,4)); A4(2,zz(72,60,8),zz(90,82,10),'QuizA'); A4(3,zz(54,60,4),zz(48,52,2),'RaceB'); A4(4,'=%s\\%%'%dec(below(2)))
done()
