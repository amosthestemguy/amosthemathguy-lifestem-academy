from tex_v2c78 import *
no=lambda a:'sqrt[4]{-' in a
radical_topic('08-061',skip=no)
assert all('ot a real number' in b for k,a,b in items('08-061') if no(a))
assert [n**3 for n in range(1,11)][6]==343 and [n**4 for n in range(1,11)][4:9]==[625,1296,2401,4096,6561] and [n**5 for n in range(1,11)][3:9]==[1024,3125,7776,16807,32768,59049]
