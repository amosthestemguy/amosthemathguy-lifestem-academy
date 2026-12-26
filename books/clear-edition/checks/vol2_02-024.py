from fractions import Fraction as F
def fit(P):
    n=len(P);X=F(sum(p[0] for p in P),n);Y=F(sum(p[1] for p in P),n);m=sum((a-X)*(b-Y) for a,b in P)/sum((a-X)**2 for a,b in P);return m,Y-m*X
f=lambda a,b:(F(a),F(b))
assert F('6.5')*4+52==78 and -4*2+15==7 and F('5.5')*6+58==91 and 20-18==2 and 9-(F('2.3')*3+F('1.5'))==F('0.6') and 7-(-2*6+20)==-1
assert fit([(1,3),(2,5),(3,6),(4,9),(5,10)])==f('1.8','1.2') and fit([(2,20),(4,16),(6,11),(8,7)])==f('-2.2','24.5') and fit([(1,4),(2,5),(3,9),(4,10)])==f('2.2','1.5')
assert F('2.5')*6+3==18 and F('-1.9')*4+F('23.4')==F('15.8') and 41-45==-4 and 9-(F('1.8')*4+F('1.2'))==F('0.6') and 12-(3*5-2)==-1
assert fit([(1,2),(2,4),(3,5),(4,9)])==f('2.2','-0.5') and fit([(0,10),(1,8),(2,7),(3,3)])==f('-2.2','10.3')
def r2(P):
    m,b=fit(P);Y=F(sum(p[1] for p in P),len(P));return float(1-sum((y-m*x-b)**2 for x,y in P)/sum((y-Y)**2 for x,y in P)),m>0
q=lambda *v:[(F(str(v[i])),F(str(v[i+1]))) for i in range(0,len(v),2)]
assert r2(q(1,1.2,1.7,1.9,2.4,2.2,3,3.3,3.8,3.6,4.5,4.7,5.2,4.9,6,6.1))[0]>.95 and r2(q(1,6,1.7,5.6,2.4,4.6,3,4.3,3.8,3.1,4.5,2.9,5.2,1.8,6,1.2))[0]>.95 and r2(q(1,3,1.6,5.6,2.2,1.4,3,4.1,3.6,2,4.3,5.7,5.1,3.6,5.8,1.6,6,5))[0]<.05
# added examples: 4, 8, 12, 16
assert -8*5+96==56 and 12-15==-3 and fit([(1,8),(2,7),(3,4),(4,1)])==f('-2.4','11')
