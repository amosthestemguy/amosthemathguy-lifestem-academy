from chem import *
use('01-05')
Z='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr'.split()
def conf(n):
    o=[]
    for s,m in zip('1s 2s 2p 3s 3p 4s 3d 4p 5s'.split(),[2,2,6,2,6,2,10,6,2]):
        k=min(n,m)
        if k:o.append((s,k))
        n-=k
    return ''.join(f'{s}^{k}' if k<10 else f'{s}^{{{k}}}' for s,k in o)
import chem
for e in 'C Mg S O Ca Fe'.split():assert conf(Z.index(e)+1) in chem._txt,e
sh=lambda e:conf(Z.index(e)+1).replace('1s^22s^22p^63s^23p^6','[Ar]')
assert sh('Ni')=='[Ar]4s^23d^8' and sh('Br')=='[Ar]4s^23d^{10}4p^5' and sh('V')=='[Ar]4s^23d^3' and conf(5)=='1s^22s^22p^1'
assert Z[16]=='Cl' and Z[37]=='Sr' and Z.index('Ca')+1-2==18
# by hand: unpaired N 3, O 2, Si 2, Fe 4; isoelectronic counts 10,10,10,11,10; valence P 5, Si 4; Al core 10; shell 3 holds 2+6+10=18
done()
