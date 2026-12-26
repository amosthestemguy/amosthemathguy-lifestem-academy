from vol2_ch01_02_tools import *
ex,pr=items('01-007'); new=[ex.pop(i-1) for i in (15, 11, 10, 5)]; D=lambda x,y,x2:Rational(str(y))/Rational(str(x))*x2; I=lambda x,y,x2:Rational(x*y,x2); Q=lambda x,y,x2:Rational(y,x*x)*x2**2
X=lambda x,y,y2:Rational(str(y2))*Rational(str(x))/Rational(str(y))
got=[D(2,10,7),D(4,28,9),X(2.5,7.5,21),D(12,90,30),I(4,6,8),I(5,12,15),I(4,9,6),I(6,10,4),Q(3,18,5),Q(4,48,10),Q(2,64,5)]
assert got==[35,63,7,225,3,4,6,15,50,300,400]
for (p,s),g in zip(ex,got): assert re.findall(r'\d+',s.split('\\\\')[-1].split('&')[0].replace('^2',''))[-1]==str(g),(p,g)
got=[Rational(18,3),D(8,20,6),X(7,42,54),I(10,3,5),I(6,8,12),I(4,9,2),Q(2,20,6),Q(6,36,9),D(15,6,25),D(8,148,30),I(50,6,60),I(8,9,12)]
for (p,s),g in zip(pr[2:],got): assert re.findall(r'\d+',s)[-1]==str(g),(p,g)
print('01-007 examples',len(ex),'practice',len(pr))
# added examples: 5, 10, 11, 15
assert {6/2,12/4,15/5}=={3} and I(3,10,6)==5 and Rational(75,25)==3 and sqrt(Rational(48,3))==4   # direct or inverse: read by hand
