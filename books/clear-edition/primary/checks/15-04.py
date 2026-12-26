# pictures: \pieq draws each slice with the angle in its list; every list must add up to 360 (checked)
from _ch13_15 import *
t=T('15-04')
for a in re.findall(r'\\pieq\[[\d.]+\]\{((?:[^{}]|\{[^{}]*\})*)\}',t.t):
    assert sum(int(x) for x in re.findall(r'(?:^|,)(\d+)/',a))==360,a
g=lambda part,whole:F(part*360,whole)
t.E(1,20,10);t.E(2,72*120/360);t.E(3,72*150/360);t.E(4,50);t.E(5,g(12,30),g(9,30),g(6,30),g(3,30));t.E(6,g(25,60));t.E(7,15*6);t.E(8,140/(80/20));t.E(9,90,144,126);t.E(10,72/360*100)
t.W(720*150/360)
for i,v in enumerate([40,F(1,6),360-90-130-75,10,g(6,24),g(20,90),g(10,20),7*8,180,54,30,60*150/360,400/120*90],1): t.P(i,v)
t.P(1,20);t.P(7,g(6,20),g(4,20));t.P(12,150);t.done()
