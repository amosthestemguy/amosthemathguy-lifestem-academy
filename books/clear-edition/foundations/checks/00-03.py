# pictures: 6 in pairs, 7 in pairs with 1 over
from _ch00_01 import *
oe=lambda n:'odd' if n%2 else 'even'
assert [oe(n) for n in(6,7,14,83,570,6421,437)]==['even','odd','even','odd','even','odd','odd']
assert [n for n in range(12,20) if n%2]==[13,15,17,19] and [n for n in range(31,40,2) if n//10+n%10==10]==[37]
pr('topics/00-03',[oe(n) for n in(8,19,36,50,245,1998)]+[[2,4,6,8,10],[n for n in range(20,31) if n%2],99+2,[n for n in(4,9,12,17,20,31) if n%2],[12//2],[15//2,15%2],24//2,[n for n in range(16,20) if n%2==0 and n>17],[n for n in range(47,49) if n%2==0]])
