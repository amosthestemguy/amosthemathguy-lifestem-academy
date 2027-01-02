from chem import *
use('10-02')
ck(E0['Li'],'-3.04');ck(M['Li'],'6.94');ck(BE['N#N'],'941')
bp={'F2':-188,'Cl2':-34,'Br2':59,'I2':184};assert list(bp.values())==sorted(bp.values())
done()
