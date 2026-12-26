from _c14 import *
t=T('01-07');E,P=t.E,t.P
def R(n):
    o=''
    for v,s in zip((1000,900,500,400,100,90,50,40,10,9,5,4,1),'M CM D CD C XC L XL X IX V IV I'.split()):
        while n>=v:o+=s;n-=v
    return o
V={R(n):n for n in range(1,3000)}
# pictures: sticks X I I and X V I; clocks: hour hand at IX (180 degrees) and at IIII/IV (-30 degrees), minute hand at XII; blocks 37
assert V['XII']==12;E(1,V['VI']);E(2,V['XXVII']);E(3,V['CLXVI']);E(4,V['IV']);E(5,V['IX']);E(6,V['XLIX']);E(7,*[V[x] for x in 'IV IX XL XC CD CM'.split()]);E(8,R(37));E(9,R(94));E(10,R(1960));E(11,V['XIV']+V['XXII'],R(36));t.W(V['MDCCXC'])
P(1,V['XVI']);P(2,4);P(3,V['VIII']);P(4,V['XXIII']);P(5,V['XIV']);P(6,V['CXC']);P(7,R(19));P(8,R(45));P(9,R(300));P(10,R(78));P(11,V['MCMXCIX']);P(12,R(2026));P(13,'LX',V['LX']-V['XL']);P(14,R(V['XLVIII']+V['XXVII']));t.done()
