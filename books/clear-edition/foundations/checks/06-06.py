from fractions import Fraction as F; from readpr import check
def sh(t,*r): return [F(t)*F(x)/sum(map(F,r)) for x in r]
inc=lambda v,a,b:F(v)*max(a,b)/min(a,b); dec=lambda v,a,b:F(v)*min(a,b)/max(a,b)
assert sh(45,2,3)==[18,27] and sh(120,1,2,3)==[20,40,60] and sh(28,1,2,4)[1]==8 and 12000/3*8==32000 and 210/7*12==360 and 80/2*8==320
assert sh(7200,F(1,2),F(1,3),F(1,6))==[3600,2400,1200] and F(8,12)==F(2,3) and F(12,15)==F(4,5)
assert inc(45,5,7)==63 and dec(900,3,2)==600 and inc(60,5,8)==96 and F(12,20)==F(3,5) and F(20,28)==F(5,7) and sh('10.2',50,1)[1]==F('0.2')
assert sh(18+63,2,7)==[18,63] and 63-18==45 and F(3,4)*F(2,5)==F(3,10) and dec(75,5,3)==45 and F(10,15)==F(2,3) and F(15,20)==F(3,4)
check('topics/06-06',[sh(60,1,4),sh(8000,3,5),sh(90,2,3,4),200/4*7,14//2*9,[18,63],sh(350,F(1,3),F(1,4)),'3:4:10',inc(40,4,5),dec(72,9,7),'4:5',45/F(3,5),[10,15],sh(20,2,3)[1],sh(4500,300,500,700),inc(12,3,8)])
