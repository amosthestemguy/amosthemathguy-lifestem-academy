from _c12 import *
t=T('12-07');E,P=t.E,t.P;arc=lambda r,a,p=p7:F(a,360)*2*p*r;sec=lambda r,a,p=p7:F(a,360)*p*r*r
E(1,arc(21,120));E(2,arc(28,45));E(3,arc(9,60,1));E(4,sec(7,72));E(5,sec(10,36,p3));E(6,arc(14,45)+28);E(7,77/sec(14,360)*360);E(8,22/arc(21,360)*360);E(9,sec(10,90,p3)-50);E(10,round(F(40000*30,360)))
t.W(sec(21,360),sec(21,120))
P(1,arc(7,90));P(2,arc(12,30,1));P(3,sec(21,30));P(4,sec(10,72,p3));P(5,sec(14,90));P(6,arc(21,60)+42);P(7,sec(6,120,1));P(8,231/sec(21,360)*360);P(9,22/arc(14,360)*360);P(10,sec(20,90,p3)-F(20*20,2));P(11,arc(7,15*6));P(12,sec(14,180))
a=(50-28)/arc(14,360)*360;P(13,a,sec(14,int(a)))
t.end()
# pictures seen: sector angles drawn true; Earth picture has A at 10 and B at 40 degrees above the equator
