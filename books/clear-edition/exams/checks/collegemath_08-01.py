from _cm import *
tv=lambda b:'true' if b else 'false'
p,q=6%2==0,False;E(3,'pwedge qis '+tv(p and q),'pvee qis '+tv(p or q));E(4,'pwedge qis '+tv(3<5 and 10%5==0));p,q=True,False;E(5,'='+tv(not p or q));E(6,'='+tv(not(p and q)));E(10,'xle8');W('it is off','it is on')
P(3,tv(True and not True));P(4,tv(not False and True));P(5,tv(not(False or False)));P(6,tv(not True or not False));P(7,tv(8%2==0 and 8 in{1,4,9}));P(8,tv(False or 15%2==1));P(9,'x>3');P(10,'Some squares are not rectangles');P(11,'No cats are white');P(12,'The bus is late')
P(13,'5 is greater than 9');P(14,'Some doors are not open');P(15,'Some dogs bark.');P(16,'both true');P(17,'both are false');P(18,'qwedgesim p');p,q=True,False;yes(19,[p or q,p and q,not p,not p and q]==[True,False,False,False],'pvee q');P(20,'xge10');P(21,'at least one')
done(hand=(1,2),handE=(1,2,7,8,9,11))   # sentences and quantifier negations read by hand
