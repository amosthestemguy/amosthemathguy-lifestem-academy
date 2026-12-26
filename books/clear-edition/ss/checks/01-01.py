from _c0104 import *
t=T('01-01'); P,E=t.P,t.E
def V(d,b): return sum(int(c)*b**i for i,c in enumerate(reversed(d)))
def D(n,b):
    s=''
    while n: s=str(n%b)+s;n//=b
    return s
def base(f,d): r=[b for b in range(2,400) if f(b)]; return [b for b in r if b>max(map(int,d))]
one=lambda f,d:(lambda r:(r[0] if len(r)==1 else r))(base(f,d))
E(1,one(lambda b:V('34',b)==22,'34'));E(2,one(lambda b:V('142',b)==47,'142'));E(3,one(lambda b:V('205',b)==77,'205'))
assert base(lambda b:V('26',b)==14,'26')==[]; E(4,4)
E(5,one(lambda b:V('35',b)+V('24',b)==V('62',b),'6'));E(6,one(lambda b:V('13',b)*4==V('55',b),'5'));E(7,one(lambda b:V('13',b)*V('12',b)==V('200',b),'3'))
b=one(lambda b:V('33',b)+V('25',b)==V('61',b),'6');E(8,b,V('61',b))
dig=lambda f,b:[y for y in range(b) if f(str(y))]
E(9,*dig(lambda y:V('3'+y+'2',5)==87,5));E(10,*dig(lambda y:V('1'+y+'0',2)==6,2));r=dig(lambda y:V('4'+y,9)==V('1'+y+'3',5),5);assert r==[2] and V('42',9)==38==V('123',5);E(11,2)
for n,d,b,c in((12,'321',4,6),(13,'1101',2,5),(14,'2012',3,8)): E(n,V(d,b),D(V(d,b),c)+r'_{\text')
assert D(V('101110',2),8)=='56' and V('56',8)==46;E(15,56)
assert V('00',16)+12*16+8==200 and D(200,2)=='11001000';t.W(200,'11001000')
for n,f,d in((1,lambda b:V('25',b)==19,'5'),(2,lambda b:V('43',b)==35,'4'),(3,lambda b:V('102',b)==38,'2'),(4,lambda b:V('123',b)==66,'3'),(5,lambda b:V('214',b)==59,'4'),
 (6,lambda b:V('26',b)+V('15',b)==V('43',b),'6'),(7,lambda b:V('23',b)*3==V('102',b),'3'),(8,lambda b:V('14',b)*V('12',b)==V('201',b),'4'),
 (17,lambda b:V('24',b)+V('32',b)==V('100',b),'4'),(19,lambda b:V('52',b)==2*V('25',b),'5'),(20,lambda b:V('37',b)==V('41',b-1),'7')): P(n,one(f,d))
assert base(lambda b:V('35',b)==17,'5')==[];P(9,'No')
for n,f,b in((10,lambda y:V('2'+y+'4',5)==69,5),(11,lambda y:V('1'+y+'01',2)==13,2),(12,lambda y:V(y+'5',8)==61,8),(18,lambda y:V('5'+y,7)==V('1'+y+'2',5),5)): r=dig(f,b);assert len(r)==1;P(n,*r)
for n,d,b,c in((13,'44',5,7),(14,'10110',2,6),(15,'1202',3,4),(16,'11010111',2,8)): P(n,D(V(d,b),c)+r'_{\text',q=d)
t.done()
