from _c13 import *
g=lambda *l:go(*l)[:2]
assert round(hypot(12,5),9)==13
for l,d,b in((((8,0),(6,90)),10,37),(((6,0),(6,270)),8.49,315),(((16,270),(12,180)),20,233),(((10,60),(10,150)),14.14,105)): near(g(*l)[0],d); near(g(*l)[1],b,0)
near(20*C[60],10); near(20*S[60],17.32); near(100*C[30],86.6); near(100*S[30],50); assert between(back(60),150)==90
near(8*C[30],6.93); near(8*S[30],4); r=go((5,90),(8,150)); near(r[0]**2,129,6); near(9**2+6.93**2,129,0); near(r[0],11.36)
near(30*C[60],15); near(30*S[60],25.98)
k=lambda l,ns,ew:'%s km %s, %s km %s'%(('%.2f'%abs(go(l)[3])).replace('.00',''),ns,('%.2f'%abs(go(l)[2])).replace('.00',''),ew)
b=lambda *l:'%03d'%round(g(*l)[1])+r'^\circ'; d=lambda *l:('%.2f km'%g(*l)[0]).replace('.00','')
h=((30,0),(30,270))
ans('13-05',d((3,90),(4,0)),d((5,180),(12,270)),d((9,0),(12,90)),b((7,0),(7,90)),b((5,180),(5,90)),k((10,30),'north','east'),k((50,45),'north','east'),k((40,160),'south','east'),k((20,240),'south','west'),
 d((6,0),(8,270))+', '+b((6,0),(8,270)),d((5,20),(12,110)),d(*h)+', %03d'%round(back(g(*h)[1]))+r'^\circ')
near(50*S[45],35.36); near(40*C[20],37.59); near(40*S[20],13.68) # the printed table gives the same answers
a=arrows(src('13-05')) # pictures: ex 1 (AB, BC), 2, 3, 4, 5, 6, 7, 8
assert all(min(abs(x-y),360-abs(x-y))<.2 for x,y in zip(a,[0,90,0,90,0,270,270,180,60,150,60,150,90,150])) and len(a)==14,a; print('ok')
