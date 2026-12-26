from _ch09_12 import *
t=T('11-01')
t.ex(1,-3);t.ex(2,-15,20);t.ex(3,-500,500);t.ex(4,-4,2);t.ex(5,-5,3);t.ex(6,'-2>-6');assert -2>-6;t.ex(7,'-4<1');t.ex(8,*sorted([3,-5,0,-1,4]));assert nums(t.e[7][1])==sorted([3,-5,0,-1,4]);t.ex(9,'-8<-3',min(-8,-3));t.ex(10,6-(-3));t.ex(11,5-(-2))
t.world(-15-(-24),'warmer')
t.pr(1,-4);t.pr(2,-5,-2,3);t.pr(3,-12);t.pr(4,-9);t.pr(5,7);t.pr(6,max(-6,-1));t.pr(7,min(-3,1));assert -9<-4;t.pr(8,'<');t.pr(9,*sorted([-2,5,-8,0]));t.pr(10,*sorted([4,-4,-7,1,-1]));t.pr(11,*range(-2,2));t.pr(12,7-(-4));t.pr(13,500-800);t.pr(14,8-(-5));t.done()
# pictures: thermometers -5 to 5 in ones: ex1 -3, pr1 -4; dots listed in ex4 (-4,2), ex5 (5,-5,3,-3), ex6 (-6,-2), ex7 (-4,1), ex8, pr2 (-5,-2,3)
