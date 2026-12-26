from chem import *
use('02-01')
en=dict(H=2.2,Na=.9,C=2.6,N=3.0,O=3.4,F=4.0,Cl=3.2)
ck(en['Cl']-en['Na'],'2.3');ck(en['Cl']-en['H'],'1.0');ck(en['C']-en['H'],'0.4');ck(en['O']-en['H'],'1.2');ck(en['N']-en['H'],'0.8');ck(en['F']-en['H'],'1.8')
ck(BE['HH'],'436');ck(BE['CC'],'348');ck(BE['C=C'],'614');ck(BE['C#C'],'839');ck(BE['N#N'],'941')
assert max(['N#N','O=O','FF','HH'],key=BE.get)=='N#N'
# lattice energies NaCl 787, KBr 671; lengths F2 142 Cl2 199 Br2 228, CC 154 134 120 pm (standard tables)
done()
