from tex_v2c78 import *
radical_topic('08-062',skip=lambda a:'student' in a)
# added examples
q=S.symbols('q',positive=True); r=S.sqrt
assert 2*r(6)-9*r(6)==-7*r(6) and r(9)+r(16)==7!=r(25) and r(28)+r(63)-r(12)==5*r(7)-2*r(3)
assert S.simplify(q*r(45*q)-r(20*q**3)-q*r(5*q))==0
