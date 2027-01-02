from chem import *
use('02-03')
V=dict(H=1,B=3,C=4,N=5,O=6,F=7,P=5,S=6,Cl=7,Xe=8)
def ve(f):a,q=atoms(f);return sum(V[e]*n for e,n in a.items())-q
for f,n in [('H2O',8),('CO2',16),('NH3',8),('N2',10),('HCN',10),('OH-',8),('NH4+',8),('NO',11),('NO3-',24),('CH4',8),('SO4^2-',32),('O3',18),('H2O2',14),('CCl4',32),('CO',10),('CN-',10)]:assert ve(f)==n,f
assert (32-8)//2==12                      # lone pairs of CCl4
fc=lambda v,dots,bonds:v-dots-bonds
assert [fc(6,4,2),fc(6,2,3),fc(6,6,1)]==[0,1,-1] and fc(5,0,4)==1 and fc(4,2,3)==-1 and fc(6,2,3)==1 and fc(4,0,4)==0
# by hand: PCl5 10, XeF4 (36-24-8=4 -> 2 lone pairs) 12, SF4 10; CO3 3 forms, SO2 2 forms; bond orders CO 3, CO2 2, CO3 4/3, CH3OH 1
done()
