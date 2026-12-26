from _c14 import *
t=T('01-04');E,P=t.E,t.P
c=lambda n:f'{n:,}'
def val(n,d,k=0): # value of the k-th digit d from the left
    s=str(n);i=[j for j,x in enumerate(s) if x==str(d)][k];return d*10**(len(s)-1-i)
# pictures: ten sheets of 100; charts drawn by code from the number itself
E(1,10*100);E(2,1000*1000);assert 1000*10**6==10**9;E(3,val(56203,6));E(4,val(3652410,5));E(5,val(4207538169,7));E(6,val(9300000,9))
E(7,'3,000+200+40+5');assert 3000+200+40+5==3245;E(8,'60,000+400+80+2');assert 60000+400+80+2==60482;E(9,200000+4000+60+9)
E(10,val(3300,3)//val(3300,3,1));E(11,val(8426715,4)+val(8426715,7));g=int(''.join(sorted('0356789')[::-1]));E(12,g,val(g,7))
t.W(val(384400,8),val(384400,4),val(384400,4,1))
P(1,val(247105,4));P(2,val(12068,2));P(3,'thousands');P(4,val(58300,8));P(5,val(2150000000,2));P(6,'7,000+300+5');P(7,'40,000+1,000+90');P(8,300000+5000+21);P(9,1000//100);P(10,len(str(10**9))-1)
P(11,val(5500,5)//val(5500,5,1));P(12,val(1602900,6)+val(1602900,2));P(13,85420,val(85420,4));P(14,3*10**7+8*10**5+500);t.done()
