from _cm import *
def reg(N,a,b,c,ab,ac,bc,t):
    x=dict(ab=ab-t,ac=ac-t,bc=bc-t,t=t);x['a']=a-x['ab']-x['ac']-t;x['b']=b-x['ab']-x['bc']-t;x['c']=c-x['ac']-x['bc']-t;x['u']=sum(x.values());x['none']=N-x['u'];assert x['u']==a+b+c-ab-ac-bc+t;return x
d=lambda n,*k:sum(any(x%j==0 for j in k) for x in range(1,n+1))
R=reg(100,45,50,40,20,15,18,8);E(1,R['ab'],R['ac'],R['bc']);E(2,R['a'],R['b'],R['c'],R['u'],R['none']);two=R['ab']+R['ac']+R['bc'];E(3,two);E(4,R['a']+R['b']+R['c']);E(5,two+8);E(6,R['a']+R['b']+R['ab']);E(7,R['a']+R['ac']+R['c']+R['none']);E(8,135,82,90);E(9,48-(20+25+18-18));E(10,62,42,d(60,2,3,5));E(11,60-43);E(12,5)
M=reg(70,35,30,28,14,12,10,5);W(M['a'],M['u'],M['none'])
R=reg(120,50,45,38,16,14,11,6);P(1,R['ab']);P(2,R['ac']);P(3,R['bc']);P(4,R['a']);P(5,R['b']);P(6,R['c']);P(7,R['none']);P(8,R['ab']+R['ac']+R['bc']);P(9,R['u']);P(10,84-27+4);P(11,70-(105-41));P(12,d(30,2,3,5))
P(13,8);P(14,'all three');P(15,8);P(16,80-65);P(17,22-12);P(18,'exactly two or all three');P(19,37);P(20,'AcapBcapC');P(21,47)
done()
