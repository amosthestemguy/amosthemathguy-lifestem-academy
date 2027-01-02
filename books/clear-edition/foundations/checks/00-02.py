# pictures: place-value chart 586; number lines 0-100 (35 between 30 and 40; arrow at 25)
from itertools import permutations
from _ch00_01 import *
assert 586==500+80+6 and words(742)=='seven hundred forty-two' and words(605)=='six hundred five'
v=[100*a+10*b+c for a,b,c in permutations((4,9,1))]; t=load('topics/00-02'); assert str(max(v)) in t and str(min(v)) in t and (max(v),min(v))==(941,149)
assert list(range(350,751,100))==[350,450,550,650,750] and F(1,4)*100==25
pr('topics/00-02',[words(263),914,[500,80],70,400,[160,170,180],list(range(820,319,-100)),65,17,246,330,805,608,F(3,4)*1000,368,[n for n in range(500,600) if n//10%10==2*(n%10) and sum(map(int,str(n)))==11]])
assert words(914)=='nine hundred fourteen'
