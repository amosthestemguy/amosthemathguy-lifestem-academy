from chem import *
use('05-04')
from collections import Counter as C
def add(steps):
    n=C()
    for r,p in steps:
        n.subtract(C(r));n.update(C(p))
    return {k:v for k,v in n.items() if v}
assert add([(['NO2','NO2'],['NO3','NO']),(['NO3','CO'],['NO2','CO2'])])=={'NO2':-1,'CO':-1,'NO':1,'CO2':1}
assert add([(['Cl','O3'],['ClO','O2']),(['ClO','O'],['Cl','O2'])])=={'O3':-1,'O':-1,'O2':2}
assert add([(['H2','ICl'],['HI','HCl']),(['HI','ICl'],['HCl','I2'])])=={'H2':-1,'ICl':-2,'HCl':2,'I2':1}
assert add([(['H2O2','I-'],['H2O','IO-']),(['H2O2','IO-'],['H2O','O2','I-'])])=={'H2O2':-2,'H2O':2,'O2':1}
done()
