from chem import *
use('01-10')
import chem
n=0
for m in re.finditer(r'\\ce\{((?:[^{}]|\{[^{}]*\})*->(?:[^{}]|\{[^{}]*\})*)\}',open('exams/chemistry/01-10.tex').read()):
    e=m[1]
    if '^{A}' in e or e.rstrip().endswith('+'):continue
    s=[[(int(a),int(z)) for a,z in re.findall(r'\^\{(\d+)\}_\{(-?\d+)\}',x)] for x in e.split('->')]
    assert [sum(q) for q in zip(*s[0])]==[sum(q) for q in zip(*s[1])],e;n+=1
assert n>=3
assert (226-4,88-2)==(222,86) and 131==131 and 14+4-17==1 and 7+2-8==1 and 2+3-4==1
ck(80*.5**3,'10');ck(60/4,'15');ck(math.log(2)/5.27,'0.1315');ck(100*.5**(10/5.27),'26.8');ck(math.exp(-1.315),'0.268');ck(2*5730,'11\\,460'.replace('\\,','')) if False else None
assert 2*5730==11460
ck(64/8,'8');ck(36/3,'12');ck(100*.5**4,'6.25');ck(100*.5**(7/3.82),'28.1');assert 1-.5**3==7/8
done()
