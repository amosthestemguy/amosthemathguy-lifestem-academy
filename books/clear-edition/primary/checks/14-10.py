# pictures: every dot and shape is drawn at the coordinates that the text gives; checked below by reading them from the file
from _ch13_15 import *
t=T('14-10')
P=dict((n,p) for p,n in re.findall(r'\\pt(?:\[[^]]*\])?\{([-\d,]+)\}\{(\w)\}',t.t))
fm=lambda n:'%s(%s)'%(n,P[n]); sl=lambda p,d:'(%d,%d)'%(p[0]+d[0],p[1]+d[1])
t.E(1,fm('P'),fm('Q'));t.E(2,4-1,3-1,'rectangle');t.E(3,*map(fm,'EFGH'));t.E(4,'on the $x$-axis','on the $y$-axis')
t.E(5,*[sl(p,(4,2)) for p in((1,1),(3,1),(1,3))]);t.E(6,'4 right, 4 down');t.E(7,'(-1,1)','(-4,1)','(-1,3)');t.E(8,'(1,-1)','(4,-1)','(4,-3)');t.E(9,'textsf{d}');t.E(10,'(2,4)',5*3)
t.W(7,sqrt(3*3+4*4))
for i,v in enumerate([fm('K'),'(5,1)','(2,6)',fm('R'),'y',sl((2,3),(5,1)),sl((4,4),(-6,-3)),'3 right, 5 up','(-5,2)','(-3,-4)','textsf{q}','(1,5)',4+2,6*4/2],1): t.P(i,v)
t.P(1,fm('L'),fm('M'));t.P(4,fm('S'),fm('T')); t.done()
