# note and coin list, Mumbai prices invented
from _ch00_01 import *
c=dict(penny=1,nickel=5,dime=10,quarter=25)
assert 2*c['quarter']+c['dime']+3==63 and divmod(650,100)==(6,50) and 500-150-280==70 and 150-70==80
def few(n):
    o=[]
    for x in(1000,500,200,100,50,20,10,5):
        while n>=x:o.append(x);n-=x
    return o
w=[(a,b) for a in range(3) for b in range(5) if 20*a+10*b==40]; assert len(w)==3
pr('topics/00-09',[40+50,50-35,3*6,100//20,100//25,30+10+4,[20,3*20-50],500,1205,8.75,few(380),[20,20,10,10],1000-2*450,275-180,90//15,'food'])
