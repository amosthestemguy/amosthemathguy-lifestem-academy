from _c12 import *
t=T('12-02');P=t.P
def has(i,s): # printed in the working of example i
    b=t.ex[i-1][1].replace('{:}',':');assert s in b,(i,s,b);t.seenE.add(i)
def ans(i,s): t.S(i,s) if ':' not in s else None; assert s in t.pr[i-1][1].replace('{:}',':'),(i,s,t.pr[i-1][1]);t.seenP.add(i)
def hh(a,b): m=hm(a,b);return f'{m//60} h {m%60} min'
def dur(i,a,b): m=hm(a,b);assert re.search(rf'{m//60}\\text\{{ ?h\}}\\ {m%60}\\text\{{ ?min\}}',t.ex[i-1][1]),(i,m);t.seenE.add(i)
has(1,'15:45');has(2,'07:30');assert clk('21:20',-720)=='09:20';has(3,'9:20');has(4,'00:15');has(4,'12:30')
dur(5,'09:40','13:15');dur(6,'19:25','21:10');has(7,clk('07:50',145));has(8,clk('22:40',395));dur(9,'06:55','09:10')
assert hm('14:20','16:15')==115;has(10,'20');assert hm('06:55','09:10')-115==20
Z=dict(Denver=5,NewYork=7,London=12,Lagos=13,Zurich=13,Dubai=16,Delhi=17.5,Beijing=20);go=lambda c,a,b:clk(c,int((Z[b]-Z[a])*60))
has(11,go('09:00','Lagos','NewYork'));has(12,go('15:30','Lagos','Beijing'));has(13,'8:10');has(14,'3:00');has(15,'10:12')
assert clk('08:20',-10)=='08:10' and clk('02:45',15)=='03:00' and clk('10:00',4*3)=='10:12'
assert clk('14:30',465)=='22:15' and clk('22:15',180)=='01:15';w=t.w[3].replace('{:}',':');assert '22:15' in w and '01:15' in w
ans(1,'18:15');ans(2,'09:05');assert clk('23:05',-720)=='11:05';ans(3,'11:05 p.m.');ans(4,'12:20 a.m.');ans(5,hh('08:15','11:45'));ans(6,clk('14:40',50));ans(7,hh('21:50','01:20'))
ans(8,hh('08:05','09:10'));ans(9,go('18:00','Lagos','Dubai'));ans(10,go('10:00','NewYork','Zurich'));ans(11,clk('11:50',20));assert clk('01:00',10)=='01:10';ans(12,'1:10')
assert clk('14:00',-6*2)=='13:48';ans(13,'1:48 p.m.');assert hm('07:55','08:10')==15;ans(14,'Slow, by 15 minutes');ans(15,go('15:00','London','Delhi'));ans(16,clk('07:45',4*40+25+3*40))
t.end()
# pictures seen: clock face at 3:45; timeline 09:40, 10:00, 13:00, 13:15
