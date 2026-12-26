from chem import *
use('01-03')
ck(pct('H','H2O'),'11.2');ck(pct('O','H2O'),'88.8');ck(mm('NH4NO3'),'80.05');ck(pct('N','NH4NO3'),'35.0');ck(mm('Fe2O3'),'159.70');ck(pct('Fe','Fe2O3')/100,'0.6994');ck(pct('Fe','Fe2O3')/2,'35.0')
def emp(**g):
    n={e:x/M[e] for e,x in g.items()};s=min(n.values())
    for k in range(1,7):
        r={e:k*v/s for e,v in n.items()}
        if all(abs(v-round(v))<.06 for v in r.values()):return {e:round(v) for e,v in r.items()}
def isf(f,**g):assert emp(**g)==atoms(f)[0],(f,emp(**g))
isf('CH2O',C=40,H=6.7,O=53.3);isf('Fe2O3',Fe=69.9,O=30.1);isf('MgO',Mg=2.43,O=1.6);isf('CH2',C=85.6,H=14.4);isf('Al2O3',Al=52.9,O=47.1);isf('CH4',C=75,H=25);isf('P2O5',P=43.6,O=56.4);isf('CuO',Cu=3.18,O=.8)
ck(40/12.01,'3.33');ck(6.7/1.008,'6.6');ck(69.9/55.85,'1.25');ck(30.1/16,'1.88');ck(2.43/24.31,'0.100');ck(mm('CH2O'),'30.03');ck(180.2/30.03,'6');ck(85.6/12.01,'7.13');ck(14.4/1.008,'14.3');ck(mm('CH2'),'14.03');ck(56.1/14.03,'4')
ck(pct('Na','NaCl'),'39.3');ck(1.18*58.44/22.99,'3.00');ck(3/5*100,'60.0');ck(1.37/44.01,'0.0311');ck(2*1.12/18.02,'0.124');assert abs(.124/.0311-4)<.02;ck(mm('CO(NH2)2'),'60.06');ck(28.02/60.06,'0.4665');ck(28.02/60.06*50,'23.3')
ck(pct('C','CO2'),'27.3');ck(pct('Ca','CaCO3'),'40.0');ck(mm('SO2'),'64.06');ck(pct('O','SO2'),'50.0');ck(mm('CuO'),'79.55');ck(20*63.55/79.55,'16.0');ck(283.9/mm('P2O5'),'2');assert round(78.1/mm('CH'))==6;ck(.59*58.44/22.99/2*100,'75.0')
assert abs(2*.54/18.02/(.88/44.01)-3)<.02;ck(pct('N','NH3'),'82.2');assert max(['NH3','NO2','N2O','HNO3'],key=lambda f:pct('N',f))=='NH3'
ck(mm('CuSO4*5H2O'),'249.69');ck(mm('CuSO4'),'159.61');ck(2.5*159.61/249.69,'1.60')
done()
