from _c14 import *
t=T('01-05');E,P=t.E,t.P
O='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();N='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def w3(n):
    r=[]
    if n>=100:r.append(O[n//100]+' hundred');n%=100
    if n>=20:r.append(N[n//10]+('-'+O[n%10] if n%10 else ''))
    elif n:r.append(O[n])
    return ' '.join(r)
def words(n):
    r=[]
    for k,nm in((10**9,' billion'),(10**6,' million'),(1000,' thousand'),(1,'')):
        if n//k:r.append(w3(n//k)+nm);n%=k
    return ', '.join(r)
def num(s):
    tot=0
    for g in s.split(', '):
        k=1
        for nm,v in(('billion',10**9),('million',10**6),('thousand',1000)):
            if g.endswith(' '+nm):k=v;g=g[:-len(nm)-1]
        tot+=k*next(i for i in range(1,1000) if w3(i)==g)
    return tot
assert words(45208016)=='forty-five million, two hundred eight thousand, sixteen'
# examples 2 and 3 are read group by group
assert words(52300)=='fifty-two thousand, three hundred';E(1,'fifty-two thousand,','three hundred');assert words(3406075)=='three million, four hundred six thousand, seventy-five';E(2,'three million','four hundred six','thousand','seventy-five');E(3,words(1008400).capitalize())
E(4,num('three hundred six thousand, two hundred fifteen'));E(5,num('twelve million, fifty thousand, nine'));E(6,num('two billion, five hundred million'));assert 1000001>899999;E(7,1000001);E(8,max(4605812,4650182));E(9,';\\ '.join(f'{x:,}' for x in sorted([3256541,987650,3265000])))
E(10,9999+1);E(11,10**6-1);E(12,230000+4*5000);t.W(num('two million, seventy thousand, five hundred'))
P(1,words(24600));P(2,words(5030200));P(3,words(7000012));P(4,num('seven million, forty thousand'));P(5,max(7089999,7098000));assert 99999<100000;P(6,'<')
P(7,'; '.join(f'{x:,}' for x in sorted([45210,54120,45120])));P(8,'; '.join(f'{x:,}' for x in sorted([6080500,6800050,6008500])[::-1]));P(9,9999999+1,words(10**7));P(10,200000-1);P(11,num('three million, eighty thousand, five'));P(12,230*10**6+4*5*10**6);t.done()
