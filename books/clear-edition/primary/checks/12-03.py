from _ch09_12 import *
from datetime import date as D,timedelta as TD
import calendar
t=T('12-03');wd=lambda d:d.strftime('%A')
hm=lambda h,m,a:divmod(h*60+m+a,60)
t.ex(1,'7:00');t.ex(2,'4:15',3*5);t.ex(3,'8:30',6*5);t.ex(4,'5:45',9*5);assert hm(2,40,35)==(3,15);t.ex(5,'3:15');t.ex(6,3*60+20);t.ex(7,35,2,6)
assert wd(D(2026,5,1))=='Friday' and [d for d in range(1,32) if D(2026,5,d).weekday()==0][2]==18;t.ex(8,'1 May is a Friday','Third Monday: 18 May')
ml=lambda y,m:calendar.monthrange(y,m)[1]
t.ex(9,sum(ml(2026,m) for m in(4,5,6)));t.ex(10,(D(2026,10,1)-D(2026,6,12)).days);assert wd(D(2026,10,1))=='Thursday';t.ex(11,wd(D(2026,10,25)));assert calendar.isleap(2028) and not calendar.isleap(2026);t.ex(12,507,506)
d=D(2026,3,20);assert wd(d)=='Friday' and d-TD(42)==D(2026,2,6);t.world(42,22,6,'Friday 6 February')
t.pr(1,10,0,1,30);t.pr(2,6,20,11,45);t.pr(3,8*5);t.pr(4,9,15);t.pr(5,*hm(7,50,25));t.pr(6,*hm(4,10,-30));t.pr(7,4*60+15);t.pr(8,72);t.pr(9,ml(2026,7)+ml(2026,8));t.pr(10,wd(D(2026,5,23)));assert calendar.isleap(2032);t.pr(11,'yes');t.pr(12,'1 October')
assert wd(D(2026,12,25))=='Friday';t.pr(13,wd(D(2027,1,1)));t.pr(14,(D(2026,12,11)-D(2026,9,14)).days+1);t.done()
# clocks: touch 3:00 3:30; ex1-4 7:00 4:15 8:30 5:45; pr1 10:00 1:30; pr2 6:20 11:45. Calendar May 2026 starts in column 5 (Friday), 31 days.
