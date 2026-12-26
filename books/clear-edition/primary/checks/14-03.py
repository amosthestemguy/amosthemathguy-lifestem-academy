# by hand from the pictures: ex 3 (a) both lines turned 20 degrees, (b) slopes .45/1.8 and -.4/1.8; ex 6 (a) lines at 30 and 120 degrees, (b) 0 and 60; practice 3 (a) -15,-15 (b) 20,110 (c) slopes differ, not 90 apart; letters H (two uprights) and Z (two bars)
from _ch13_15 import *
t=T('14-03')
assert .45/1.8!=-.4/1.8 and (.9/1.4)*(-.4/1.4)!=-1 and .9/1.4!=-.4/1.4
for i,v in enumerate([['horizontal','vertical'],['horizontal','vertical'],['Parallel','Not parallel'],[6/2],[1.4],['(a) yes','(b) no'],['AB\\parallel DC','AB\\perp BC'],['both','perpendicular','neither'],['not every'],['2 pairs','1 pair']],1): t.E(i,*v)
t.W('parallel','perpendicular')
for i,v in enumerate(['vertical','horizontal','(a) parallel (b) perpendicular (c) neither','parallel','perpendicular',4,2,'QR is parallel to PS','Yes','No',1,'H and Z','Many','perpendicular'],1): t.P(i,v)
t.done()
