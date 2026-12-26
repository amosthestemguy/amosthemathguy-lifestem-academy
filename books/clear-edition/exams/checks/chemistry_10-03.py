from chem import *
use('10-03')
Z=dict(Fe=26,Cu=29,Co=27,Mn=25,Zn=30,Ni=28)
d=lambda m,q:Z[m]-18-q
assert [d('Fe',2),d('Fe',3),d('Cu',2),d('Co',2),d('Mn',2),d('Zn',2)]==[6,5,9,7,5,10]
ck(E0['Cu'],'0.34');assert 8-2==3*2
done()
