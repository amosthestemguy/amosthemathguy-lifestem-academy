from chem import *
use('04-02')
sol=lambda c,a:c in('Na','K','NH4','Li') or a in('NO3','CH3COO','ClO4') or (a in('Cl','Br','I') and c not in('Ag','Pb')) or (a=='SO4' and c not in('Ba','Sr','Pb','Ca')) or (a in('OH','S') and c in('Ba',))
assert [sol(*p) for p in [('K','CO3'),('Ca','CO3'),('Pb','SO4'),('Fe','OH'),('Ag','Cl'),('Na','NO3'),('K','SO4'),('Ba','SO4')]]==[1,0,0,0,0,1,1,0]
mix=lambda c1,a1,c2,a2:not(sol(c1,a2) and sol(c2,a1))
assert [mix('Pb','NO3','Na','Br'),mix('K','NO3','Na','Br'),mix('NH4','Cl','Na','SO4'),mix('Cu','NO3','K','Cl')]==[1,0,0,0]
assert not sol('Ag','Br') and sol('Na','S') and sol('NH4','CO3') and sol('Ca','Cl') and not sol('Pb','I') and sol('Mg','I') and not sol('Mg','CO3') and not sol('Mg','OH') and not sol('Ba','PO4')
done()
