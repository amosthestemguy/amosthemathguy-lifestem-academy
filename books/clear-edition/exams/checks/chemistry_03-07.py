from chem import *
use('03-07')
S={0:13,10:21,20:32,30:46,40:64,50:85,60:110}
ck(S[60]-S[20],'78');ck(250*.32,'80');ck(.034*3,'0.10');ck(2*(S[40]-S[20]),'64');ck(.02/2*5,'0.050');ck((11-7.6)*50000/1000,'170');ck(25/50*100,'50')
# ideas by hand: polarity matches, chain length, gas solubility
done()
