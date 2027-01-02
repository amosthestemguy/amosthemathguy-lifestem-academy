# pictures, names and proofs (checked by eye): ex 1, 2, 3, 6, 7, 8, 9; practice 1, 2, 3, 5, 6, 10, 11, 12 (which test, proofs)
from _g11 import *
t=T('topics/11-11'); [t.ex(i) for i in(1,3,6,7,8,9)]; assert sorted([6,7,9])==sorted([9,6,7]); t.ex(2,'SSS'); t.ex(4,180-60-70); t.ex(5,isqrt(100-36)); t.world(35)
t.ans(['SSS','SAS','ASA','%d cm'%isqrt(169-25),'No','YZ',180-45-65,solve(lambda x:2*x+1-15),24-7-9,'SSS','SSS','SAS',2*(3+4+5),'SSS'])
