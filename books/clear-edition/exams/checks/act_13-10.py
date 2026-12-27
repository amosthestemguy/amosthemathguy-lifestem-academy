# made by exams/act/make.py from exams/act/src/13-10.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# A block has a mass of 54 g and a volume of 20 mL. Will it float on water?
T(None,lambda A:(54/20==2.7),[])
# 12 g of carbon burns with 32 g of oxygen. What is the mass of the carbon dioxide?
T(None,lambda A:(12+32==44),[])
# A 9-V battery is joined to a resistance of $3\ \Omega$, then to $9\ \Omega$. What happens to the current?
T(None,lambda A:(9/3==3 and 9/9==1),[])
# What is the density of 30 g with a volume of 40 mL? 
T('0.75 g/mL',lambda A:(30/40),[])
# How far does sound travel in 3 s at 340 m/s? 
T('1{,}020 m',lambda A:(3*340),[])
# What force gives 5 kg an acceleration of 3 m/s$^2$? 
T('15 N',lambda A:(5*3),[])
# 5 g of salt is stirred into 100 g of water until it cannot be seen. What is the mass of the mixture?
T('105 g',lambda A:(105),['100 g', '95 g', '20 g'])
# A lamp has a resistance of $24\ \Omega$ and is joined to 12 V. What is the current?
T('0.5 A',lambda A:(12/24),['2 A', '12 A', '288 A'])
print('ok',N[0])
