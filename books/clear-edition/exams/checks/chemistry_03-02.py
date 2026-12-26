from chem import *
use('03-02')
f=lambda T:760*math.exp(4320*(1/353.15-1/(T+273.15)))
assert abs(f(80)-760)<1 and abs(f(62)-400)<20
# data: water triple 0.01 C 0.0060 atm, critical 374 C 218 atm; CO2 triple -56.6 C 5.11 atm, critical 31.0 C 73 atm, sublimes -78.5 C; water at 2 atm boils at 120 C; CO2 vapor pressure at 0 C 34 atm (<60)
done()
