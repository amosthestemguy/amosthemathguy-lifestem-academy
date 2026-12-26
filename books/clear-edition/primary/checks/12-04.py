from _ch09_12 import *
t=T('12-04');M=lambda s:int(s.split(':')[0])*60+int(s.split(':')[1]);H=lambda m:'%02d:%02d'%(m//60%24,m%60);dur=lambda a,b:divmod((M(b)-M(a))%1440,60)
P=lambda m:'%d:%02d %s'%((m//60-1)%12+1,m%60,'a.m.' if m%1440<720 else 'p.m.')
t.ex(1,H(M('7:25')+720));t.ex(2,P(M('16:40')));t.ex(3,'08:05','00:30','12:30');assert P(30)=='12:30 a.m.' and P(M('12:30'))=='12:30 p.m.'
f=lambda x:'%d h %d min'%x
t.ex(4,f(dur('9:35','11:10')));t.ex(5,f(dur('22:15','05:40')));t.ex(6,H(M('14:50')+105));t.ex(7,H(M('7:30')-45).lstrip('0'));t.ex(8,'%d min'%dur('09:15','10:05')[1]);t.ex(9,'Bus C',f(dur('9:20','11:30')));t.ex(10,H(M('3:25')-10).lstrip('0'));t.ex(11,P(M('14:00')-6*2))
t.world(H(M('22:45')+450))
t.pr(1,17,10);t.pr(2,*dur('13:20','14:40'));t.pr(3,21,45);t.pr(4,6,30);t.pr(5,P(M('13:05')));t.pr(6,P(20));t.pr(7,*dur('10:25','12:15'));t.pr(8,*dur('21:30','06:10'));t.pr(9,H(M('15:45')+110));t.pr(10,P(M('16:00')-85));t.pr(11,dur('08:20','08:45')[1]);t.pr(12,7,3);assert M('6:55')+8==M('7:03');t.pr(13,H(480+160+30));t.pr(14,P(M('17:00')+8*3));t.done()
# clocks: touch 3:00, ex2 4:40, ex10 3:25, pr1 5:10; every bus in ex8 takes 25 + 25 minutes; time lines carry the numbers of the steps
