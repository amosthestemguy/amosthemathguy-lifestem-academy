from _cm import *
N={0:0,1:34,2:47.5,3:49.85};pct=lambda lo,hi:(N[hi] if hi>=0 else -N[-hi])-(N[lo] if lo>=0 else -N[-lo])   # percent between lo and hi sigma, by the 68-95-99.7 rule
up=lambda k:50-N[k] if k>=0 else 50+N[-k]
f=lambda v:f'{v:g}%'
E(1,165,'50%');E(2,'A');E(3,'mean>median');E(4,f(pct(-1,1)));E(5,f(up(2)));E(6,f(pct(0,1)));E(7,f(100-up(1)));E(8,round(2000*up(2)/100));E(9,1.5);E(10,1.5,.8,'math');E(11,'sigma=4');W(round(10000*up(2)/100))
P(1,40);P(2,'99.7%');P(3,f(pct(-1,1)));P(4,50,70);P(5,f(up(1)));P(6,f(up(2)));P(7,f(pct(0,2)));P(8,(52-60)/5);P(9,60+int(2.4*5));P(10,'Test 1',2,1.5);P(11,15);P(12,round(800*up(1)/100))
P(13,'the mean');P(14,'the mean');P(15,f(2*up(1)));P(16,'mean>median');P(17,'lower and wider');P(18,1);P(19,30-12);P(20,f(pct(-1,2)));P(21,'heights of 500 women')
done()
