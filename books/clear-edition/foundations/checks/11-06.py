from _g11 import *
S=lambda n:(n-2)*180
t=T('topics/11-06'); t.ex(1,360-80-95-110); t.ex(2,*[36*k for k in(1,2,3,4)]); assert S(4)==360==36*10; t.ex(3,S(5)); t.ex(4,S(12)); n=1260//180+2; assert S(n)==1260; t.ex(5,n)
t.ex(6,solve(lambda x:x+2*x+110+130+2*x-10-S(5))); t.ex(7,F(S(6),6)); t.ex(8,F(360,8),F(S(8),8)); assert F(S(9),9)==140; t.ex(9,9); t.ex(10,6*5,F(314,100)*10,F(314,100)*10-30)
t.world(120,3*120,F(S(5),5),3*108,360-324); n=[k for k in range(3,60) if F(S(k),k)==5*F(360,k)]; assert all(F(S(k),k)!=130 for k in range(3,999)); assert F(S(15),15)==156
t.ans([360-70-85-120,S(6),F(S(5),5),F(360,12),360//24,15,S(5)-425,900//180+2,solve(lambda x:9*x-S(5)),n[0],'No',F(S(8),8),F(360,5)])
