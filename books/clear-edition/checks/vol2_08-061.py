from tex_v2c78 import *
no=lambda a:'sqrt[4]{-' in a or 'student' in a
radical_topic('08-061',skip=no)
assert all('ot a real number' in b for k,a,b in items('08-061') if 'sqrt[4]{-' in a)
assert [n**3 for n in range(1,11)][6]==343 and [n**4 for n in range(1,11)][4:9]==[625,1296,2401,4096,6561] and [n**5 for n in range(1,11)][3:9]==[1024,3125,7776,16807,32768,59049]
# added examples
p,q=S.symbols('p q',positive=True); R=S.Rational
assert (-2)**5==-32 and 32*3==96 and S.simplify(96**R(1,5)-2*3**R(1,5))==0 and 4**3==64 and 16**R(1,3)==2*2**R(1,3)!=4
assert S.simplify((2*p*q)**3*5*p-40*p**4*q**3)==0
