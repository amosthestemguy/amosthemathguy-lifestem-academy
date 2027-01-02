from _c567 import *
exec(open(sys.argv[0].replace('05-10','05-08')).read().split('_n=norm')[0].split('\n',1)[1])
S1=lambda q:solve_univariate_inequality(q,r,relational=False)
def Ab(e,a_,s): e=sympify(e); I=(S1(e>-a_)&S1(e<a_)) if s=='<' else (S1(e>=-a_)&S1(e<=a_)) if s=='<=' else (S1(e<-a_)|S1(e>a_)) if s=='>' else (S1(e<=-a_)|S1(e>=a_)); return I
sh=lambda I:(lambda z:z if isinstance(z,list) else [z])(show(I))
E(1,*sh(Ab(r,3,'<')));E(2,*sh(Ab(r-2,5,'<=')));E(3,*sh(Ab(2*r+1,7,'<')));E(4,','.join(str(i) for i in range(-9,9) if abs(i-1)<3));E(5,*sh(Ab(r,2,'>=')));E(6,*sh(Ab(r-2,5,'>')));E(7,*sh(Ab(5-2*r,3,'>=')))
E(8,*sh(S1((r-1)/(r+2)>0)));E(9,*sh(S1((r-3)/(r+1)<0)));E(10,*sh(S1((r-5)/(r+1)>=0)));E(11,*sh(S1((2*r-1)/(r-3)<0)));E(12,*sh(S1(3/(r-2)>1)))
W(r'9.8\le d\le10.2');assert abs(9.75-10)>.2>abs(10.15-10)
P(1,*sh(Ab(r,5,'<=')));P(2,*sh(Ab(r,7,'>')));P(3,*sh(Ab(r-4,2,'<=')));P(4,*sh(Ab(r+1,4,'>')));P(5,*sh(Ab(3*r-6,9,'<')));P(6,*sh(Ab(2*r+3,5,'>=')));P(7,*sh(Ab(4-r,1,'<')));P(8,','.join(str(i) for i in range(-9,9) if abs(i+2)<=2));P(9,'No')
P(10,*sh(S1((r-4)/(r+3)>0)));P(11,*sh(S1((r-2)/(r-6)<0)));P(12,*sh(S1((r+5)/(r-1)<=0)));P(13,*sh(S1((3*r-2)/(r+4)>=0)));P(14,*sh(S1(4/(r-1)>2)));P(15,*sh(Ab(2*r-5,1,'<=')));P(16,*sh(S1((r+4)/(r-1)>=2)));P(17,r'492\le w\le508')
done()
