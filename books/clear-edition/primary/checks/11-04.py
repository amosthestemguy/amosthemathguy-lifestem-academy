from _ch09_12 import *
t=T('11-04');d=lambda s:int(s,2);b=lambda n:int(format(n,'b'))
t.ex(1,d('1101'));t.ex(2,d('1010'));t.ex(3,d('10011'));t.ex(4,d('101110'));t.ex(5,b(6));t.ex(6,b(21));t.ex(7,b(13));t.ex(8,b(26));t.ex(9,b(2));t.ex(10,b(d('101')+d('11')));t.ex(11,*[b(n) for n in range(1,9)])
t.world(d('1100100'))
for k,v in enumerate([d('0111'),d('11001'),d('11'),d('1110'),d('110110'),b(3),b(9),b(12),b(20),b(31),b(45),b(d('10')+1),b(3+3),b(d('1101')+d('1011'))],1):t.pr(k,v)
t.pr(15,11011,d('11011')-26);t.done()
# pictures: place boxes and lamps hold the digits of the same numbers
