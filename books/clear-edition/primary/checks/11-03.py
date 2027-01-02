from _ch09_12 import *
t=T('11-03')
for k,v in {1:4*-3,2:5*-200,3:-6*4,4:-2*-3,5:-6*-4,7:F(-12,4),8:F(-45,-9),9:F(36,-9),11:F(-20,4)+(-3)*(-2),12:2*-3+7,13:(-2)**2-4*-2}.items():t.ex(k,v)
t.ex(6,-7*-5,-7*5);t.ex(10,(-3)**2,(-2)**3);t.world(3*-6)
t.pr(1,f'$4\\times(-2)={4*-2}$');t.pr(2,f'$2\\times(-5)={2*-5}$')
for k,v in enumerate([-5*6,-7*-3,8*-2,F(-42,7),F(-56,-8),F(63,-7),(-4)**2,-2*-3*-4,3+(-4)*5,F(-12+2,-5),5*-3+7,-1-(-5)],3):t.pr(k,v)
assert [(a,b) for a in range(-24,25) for b in range(-24,a) if a*b==-24 and a+b==2]==[(6,-4)];t.pr(15,6,-4);t.done()
# red tops: touch 3 groups of 2, ex7 4 groups of 3, pr1 4 groups of 2; lines: ex1 four jumps of 3, pr2 two jumps of 5
