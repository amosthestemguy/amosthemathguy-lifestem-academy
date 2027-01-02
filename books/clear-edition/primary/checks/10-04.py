from _ch09_12 import *
t=T('10-04')
for k,v in enumerate([4*3+5,2*7-3,3*5,10//2+6,5*(4+2),3*4+2*1,3*4-2*2,5*2*3,3**2+2,5**2+2*5,2*(6+4),60*3],1):t.ex(k,v)
t.world(90-5*6)
for k,v in enumerate([6*3+2,2*4+3,15,8+9,6*3-4,F(20,4)+1,3*2+7,4*5-3*2,2*(3+5),6*7,3**2+4**2,2*(9+5),F(6000*5*2,100),300+150*8],1):t.pr(k,v)
t.done()
# touch: 4 bags of 3 and 5; ex9 3x3 array and 2; ex11 rectangle 3 cm by 2 cm = 6:4
