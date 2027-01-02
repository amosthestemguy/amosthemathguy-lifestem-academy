from _c14 import *
t=T('02-01');E,P=t.E,t.P
# pictures: rows 8+2 and 3; lines with the jumps in the text; 9 and 7 counters; bars 12 and 9+3; blocks 42, 35; 4 rods 7 ones with 2 rods 3 ones crossed; bars 8, 8+4; practice 7 and 6 counters, jump 17 to 10
E(1,8+5);E(2,9+7);E(3,6+8);E(4,15-7);E(5,12-9);E(6,42+35);E(7,'5&7');assert 51+6==57;E(8,47-23,'2&4');E(9,68-25)
S=[(a,20-a) for a in range(11) if 20-a-a==4];assert S==[(8,12)];E(10,8,12);t.W(32+46,32+46-55)
for i,v in enumerate((7+6,17-7,9+8,7+5,17-9,13-6,23+45,61+8,79-34,86-50,14+15,18-11,47-15+6),1):P(i,v)
S=[(a,18-a) for a in range(10) if 18-a-a==6];assert S==[(6,12)];P(14,6,12);t.done()
