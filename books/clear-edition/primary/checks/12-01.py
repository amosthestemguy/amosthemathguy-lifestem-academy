from _ch09_12 import *
t=T('12-01')
t.ex(1,'Use cm');t.ex(2,5-1);t.ex(3,F(35,10),35);t.ex(4,'mm','km');t.ex(5,3*100);t.ex(6,2*100+35);t.ex(7,4*1000,2*1000+350);t.ex(8,F(700,100));t.ex(9,F(35,10));t.ex(10,F(1500,1000));t.ex(11,45-4*10,'nail');t.ex(12,128-15)
t.world(F(15*400,1000))
t.pr(1,6-2);t.pr(2,F('2.7')*10);t.pr(3,'m');t.pr(4,60);t.pr(5,900);t.pr(6,7000);t.pr(7,F(500,100));t.pr(8,F(80,10));t.pr(9,F(2500,1000));t.pr(10,4*100+8);t.pr(11,9-2);t.pr(12,3,3*100-280);t.pr(13,F(200,25));t.pr(14,F(2*850*5,1000));t.done()
# rulers in real cm: touch 0 to 5, ex2 1 to 5, ex3 0 to 3.5, pr1 2 to 6, pr2 0 to 2.7; ex1 6 x 0.8 = 4 x 1.2 = 4.8 cm; ex11 real size 4.5 and 4 cm
