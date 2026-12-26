# pictures, names and proofs (checked by eye): all symmetry, mirror, turn and tangram items (ex 1 to 9, world, practice 1 to 8)
from _g11 import *
t=T('topics/11-07'); [t.ex(i) for i in range(1,10)]; t.ex(10,2*2+1); t.ex(11,3+2+1)
V=set('AHIMOTUVWXY'); Hh=set('BCDEHIKOX')             # letters with an up-and-down line / a line across
assert [c for c in 'MATHS' if c in V|Hh]==list('MATH') and [c for c in 'AMBULANCE' if c in V]==list('AMUA') and [c for c in 'AFTZ' if c in V|Hh]==list('AT') and [c for c in 'HOUSE' if c in V|Hh]==list('HOUE')
t.ans(['hexagon',4,3,'A and T','H, O, U and E','q','up','N','No',3*2+2,3*2+1*2,14])
