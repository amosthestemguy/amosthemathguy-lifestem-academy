from _ch09_12 import *
t=T('11-02')
for k,v in enumerate([-4+9,-6+2,3+(-8),4+(-6),-2+(-3),2-6,-3-4,5-(-3),-6-(-2),4-(-1),6-(-3),-700+1000],1):t.ex(k,v)
t.world(-9+4,-9+4-7)
t.pr(1,f'$3+(-5)={3-5}$');t.pr(2,f'$-5+7={-5+7}$')
for k,v in enumerate([-7+3,-5+8,4+(-9),-6+(-2),3-10,-3-5,2-(-5),-2-(-7),-8-(-3),-4+4,-4+11-9,-2000+5500-1200],3):t.pr(k,v)
t.done()
# chips (+,-): touch 5,3; ex4 4,6; ex5 0,5; pr1 3,5. Lines: each dot pair is start and end of the sum.
