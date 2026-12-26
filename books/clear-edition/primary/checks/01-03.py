from _c14 import *
from itertools import permutations
t=T('01-03');E,P=t.E,t.P
# pictures: blocks 325, 216, 304; chart 4,0,7; lines drawn by code with dots at 35, 25, 480, 520, 270
E(1,3*100+2*10+5,'300+20+5');assert 300+20+5==325;E(2,'400+7','four hundred seven');E(3,650);E(4,438//10%10*10,329//100*100)
v=[100*a+10*b+c for a,b,c in permutations((4,9,1))];E(5,max(v),min(v));E(6,*range(350,751,100));E(7,*range(395,406,5))
assert (30+40)/2==35;E(8,'halfway');E(9,50//2);assert 100//4==25;E(10,500-480,520-500);assert 480<520;E(11,482+10,482-10);E(12,482+100,482-100);E(13,395+10);t.W(385+10,385+10+100)
P(1,216);P(2,304);P(3,'two hundred sixty-three');P(4,914);P(5,'500+80');P(6,372//10%10*10);P(7,'160, 170, 180');P(8,'410, 415, 420');P(9,270);P(10,746,726);P(11,608,408);P(12,794+10);P(13,1000//2);P(14,615+10-100)
S=[n for n in range(500,600) if n//10%10==2*(n%10) and sum(map(int,str(n)))==11];assert len(S)==1;P(15,S[0]);t.done()
