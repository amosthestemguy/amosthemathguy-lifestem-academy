from chem import *
use('03-01')
Z=dict(H=1,C=6,O=8,F=9,Cl=17,Br=35,I=53)
el=lambda f:sum(Z[e]*n for e,n in atoms(f)[0].items())
for f,s in [('F2','18'),('Cl2','34'),('Br2','70'),('I2','106'),('CCl4','74'),('CHCl3','58')]:ck(el(f),s)
ck(mm('C3H8'),'44');ck(mm('C2H5OH'),'46')
# boiling points (C): propane -42, DME -24, ethanol 78, pentane 36, neopentane 9.5, H2S -60, H2Se -41, H2Te -2, CCl4 77, CHCl3 61; vapor pressures 25 C: water 23.8, ethanol 59, ether 537 torr
done()
