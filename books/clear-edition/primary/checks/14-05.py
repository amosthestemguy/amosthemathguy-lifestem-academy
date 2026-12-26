# pictures: \ang, \angat and \prot draw the angle from its own number: 50, 130, 250, 30 (clock), 65, 140, 35; practice 40, 110, 90; 50; 120
from _ch13_15 import *
t=T('14-05'); kind=lambda d:'acute' if d<90 else 'right' if d==90 else 'obtuse' if d<180 else 'reflex' if d>180 else 'straight'
t.E(1,kind(50));t.E(2,kind(130));t.E(3,kind(250));t.E(4,180,270);t.E(5,360/12);t.E(6,3*30);t.E(7,65);t.E(8,140);t.E(9,35);t.E(10,360-300)
t.W(180-120,kind(120))
for i,v in enumerate([', '.join(map(kind,(40,110,90))),kind(125),kind(200),kind(89),4,'$12^\\circ$, $45^\\circ$, $95^\\circ$, $180^\\circ$',50,120,'Check',kind(155),180,360/6,4*30,4*30],1): t.P(i,v)
assert re.findall(r'\\prot\{(\d+)\}',t.t)==['65','140','50','120']; t.done()
