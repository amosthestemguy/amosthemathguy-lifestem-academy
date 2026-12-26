from vol1_ch5_ch6_helper import *
f=F
def share(T,*p): return tuple(Fr(T,sum(p))*x for x in p)
buy=lambda a,pa,b,pb:(0,f(pa)/a) if f(pa)/a<f(pb)/b else (1,f(pb)/b)
assert buy(18,'4.32',24,'5.52')==(1,f('.23')) and buy(2,'3.1',3,'4.8')==(0,f('1.55')) and buy(12,3,20,'4.6')==(1,f('.23')) and buy(6,'4.5',10,'7.2')==(1,f('.72'))
E=[rat(12,18),rat(5,20),rat(45,60),rat(45,45+60),rat('2.5',10),Fr(348,12),Fr(30,2),Fr(120,3),Fr(84,7),Fr(3,6),f('3.6')/12,(f('4.32')/18,f('5.52')/24,'24 oz for'),(f('3.1')/2,f('4.8')/3,'2 L for'),share(28,3,4)[0],share(200,2,3,5),share(24,3,5)[0]]
P=[rat(16,40),rat(36,27),rat('1.5',6),rat(8,12),rat(8,20),Fr(450,5),Fr(260,8),Fr(117,9),Fr(10,4),f('5.37')/3,('20 oz',f('4.6')/20,Fr(3,12)),('10 for',f('7.2')/10,f('4.5')/6),share(60,1,4),share(35,2,3)[1],Fr(15,5)*2,(Fr(20,7-3)*7,Fr(20,7-3)*3)]
check('06-01',E,P)
