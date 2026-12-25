from vol2_ch11_13_helper import *
E,P,done=load('11-999')
E(1,M([2,3],[4,1])*M([5],[2])); E(2,M([3,2],[2,3]).inv()*M([64],[61]))
r=solve((2*x+y+z-8,x+3*y+2*z-11,3*x+2*y+z-11),(x,y,z)); E(3,'a=%s'%r[x],'b=%s'%r[y],'c=%s'%r[z])
P(1,M([12,9],[5,7])+M([8,11],[6,4])); P(2,M([20,30],[50,40])*Rational(11,10)); P(3,M([3,2])*M([15],[8]))
P(4,abs(M([4,1],[2,5]).det())/2); A=M([3,4],[2,3]).inv(); P(5,A,A*M([18],[13]))
r=solve((2*x+3*y-17,x+2*y-10),(x,y)); P(6,r[x],r[y]); assert (r[x],r[y])==(4,3)
r=solve((x+y-18,x-y-12),(x,y)); P(7,'boat%s'%r[x],'current%s'%r[y]); r=solve((x+y-50,30*x+60*y-42*50),(x,y)); P(8,'%sLofthe30'%r[x],'%sLofthe60'%r[y])
r=solve((x+y+z-12,x-y-3,y-z-3),(x,y,z)); P(9,r[x],r[y],r[z]); r=solve((x+y+z-20,5*x+10*y+25*z-235,y-z-2),(x,y,z)); P(10,'%snickels'%r[x],'%sdimes'%r[y],'%squarters'%r[z]); done()
