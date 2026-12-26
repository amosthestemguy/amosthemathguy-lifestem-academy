from _c13 import *
s=src('13-01'); d=r'^\circ'; f=lambda v:'%03d'%(v%360)+d
W=dict(zip('N NE E SE S SW W NW'.split(),range(0,360,45))); assert (W['NE'],W['W'],W['SW'],W['S'])==(45,270,225,180)
assert (180-20,180+40,360-50)==(160,220,310) and (45+135,(50-90)%360)==(180,320)
assert back(70)==250 and back(215)==35 and between(40,130)==90 and between(350,20)==30 and between(back(60),150)==90
assert back(140)==320 and 140/10==14 and 320/10==32
ans('13-01',f(W['E']),f(W['SE']),f(W['NW']),f(75),f(180-35),f(180+10),f(360-70),f(180-55),f(back(120)),f(back(300)),f(back(8)),'%d'%between(75,200)+d,f(back(310)),f(300+90),'%d'%between(340,50)+d)
# pictures: compass (N E S W), ex 2, 3, 9 (040 and 130), 11 (060 then 150), practice 7 (290), 8 (125); all north lines point straight up
assert all(abs(a-b)<.2 for a,b in zip(arrows(s),[0,90,180,270,60,160,40,130,60,150,290,125])),arrows(s)
assert set(arrows(s,'side'))>={0,45,135,225,315}; print('ok')
