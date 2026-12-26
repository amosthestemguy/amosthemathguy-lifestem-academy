from vol2_ch11_13_helper import *
from collections import Counter
E,P,done=load('13-104')
new=[7, 13, 14, 18]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
def mode(L): c=Counter(L); m=max(c.values()); return sorted(v for v in c if c[v]==m) if m>1 else []
rg=lambda L:max(L)-min(L)
E(1,'=%s'%mean_([4,6,8,10,12])); E(2,'=%s'%mean_([10,10,10,14])); E(3,'='+dec(mean_([-3,5,0,7,-4,4]))); E(4,'median}=%s'%med([9,3,20,7,11])); E(5,'='+dec(med([2,5,8,11]))); E(6,'='+dec(med([14,6,6,21,9,10])))
L=[2,4,4,7,9]; E(7,'mode}=%d'%mode(L)[0],'=%d'%rg(L)); L=[5,1,5,8,1,12]; E(8,'=%d\\text{and}%d'%tuple(mode(L)),'=%d'%rg(L)); L=[-6,3,10,4]; assert mode(L)==[]; E(9,'nomode','=%d'%rg(L))
L=[78,85,85,92,95]; E(10,'=%s'%mean_(L),'median}=%s'%med(L),'mode}=%s'%mode(L)[0],'=%d'%rg(L)); L=[14,15,15,16,60]; E(11,'=%s'%mean_(L),'median}=%s'%med(L))
E(12,'=%d'%(85*4-82-91-76)); E(13,'=%d'%(72-55)); E(14,'=%s'%(S(78*20+83*30)/50))
P(1,mean_([5,9,7,3])); P(2,mean_([12,15,9,20,14])); P(3,mean_([-2,6,-5,9])); P(4,med([8,1,6,15,4])); P(5,dec(med([30,12,25,18]))); P(6,med([7,7,2,9,13,4])); P(7,mode([3,8,8,5,3,8])[0]); P(8,'%dand%d'%tuple(mode([1,6,9,6,1,4])))
P(9,rg([5,8,12,20])); P(10,rg([-9,2,0,-4,7])); L=[10,4,6,10,5]; P(11,'mean%s'%mean_(L),'median%s'%med(L),'mode%s'%mode(L)[0],'range%s'%rg(L)); L=[20,22,21,97]; P(12,'mean%s'%mean_(L),'median'+dec(med(L)))
P(13,'x=%d'%(86*4-70-88-94)); P(14,20*5-18*4); P(15,S(600+1200)/25)
# added examples
A4(1,'median}=%s'%med([8,2,9,5,4])); L=[3,12,7,3,10]; A4(2,'=%s'%mean_(L),'median}=%s'%med(L),'mode}=%s'%mode(L)[0],'=%d'%rg(L))
L=[32,35,35,38,110]; A4(3,'=%s'%mean_(L),'%s000'%med(L)); A4(4,'=%d'%(82*5-80*4))
done()
