from chem import *
use('02-04')
V=dict(H=1,Be=2,B=3,C=4,N=5,O=6,F=7,P=5,S=6,Cl=7,Br=7,Xe=8)
SH={(2,0):'linear',(3,0):'trigonal planar',(2,1):'bent',(4,0):'tetrahedral',(3,1):'trigonal pyramidal',(2,2):'bent',(5,0):'tbp',(4,1):'seesaw',(3,2):'T',(2,3):'linear',(6,0):'octahedral',(5,1):'square pyramidal',(4,2):'square planar'}
def shape(f,cen):
    a,q=atoms(f);v=sum(V[e]*n for e,n in a.items())-q;a=dict(a);a[cen]-=1;n=sum(a.values())
    left=v-sum((2 if e=='H' else 8)*k for e,k in a.items())        # electrons left for the centre after octets outside
    return SH[(n,left//2)]
T=[('BeCl2','Be','linear'),('BF3','B','trigonal planar'),('PCl3','P','trigonal pyramidal'),('H2S','S','bent'),('NO3-','N','trigonal planar'),('NO2-','N','bent'),('SO4^2-','S','tetrahedral'),('H3O+','O','trigonal pyramidal'),('BrF5','Br','square pyramidal'),('XeF2','Xe','linear'),('SF6','S','octahedral'),('SO3','S','trigonal planar'),('SO2','S','bent'),('CO2','C','linear'),('XeF4','Xe','square planar'),('ClF3','Cl','T'),('SF4','S','seesaw'),('PF5','P','tbp'),('NF3','N','trigonal pyramidal'),('NH3','N','trigonal pyramidal'),('H2O','O','bent'),('CH4','C','tetrahedral'),('NH4+','N','tetrahedral'),('CO3^2-','C','trigonal planar'),('OF2','O','bent')]
for f,c0,s in T:assert shape(f,c0)==s,(f,shape(f,c0))
done()
