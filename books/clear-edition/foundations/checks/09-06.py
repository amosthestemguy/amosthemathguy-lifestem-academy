from kit_789 import *
import re
T = Topic('09-06'); E, P, W = T.E, T.P, T.W
NAME = dict(two=2, three=3, four=4, five=5, six=6)
def show(n, b): return inbase(n, b)+r'\inb{%s}' % [k for k, v in NAME.items() if v == b][0]
src = T_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'topics', '09-06.tex')).read()
def work(q):                       # evaluate the printed problem in base ten
    b = {NAME[k] for k in re.findall(r'\\inb\{(\w+)\}', q)}; assert len(b) == 1; b = b.pop()
    e = re.sub(r'(\d+)\\inb\{\w+\}', lambda m: str(int(m[1], b)), q).replace(r'\times', '*').replace(r'\div', '//')
    return eval(e), eval(e.replace('//', '%')) if '//' in e else 0, b
qs = re.findall(r'\\exfig\{\w+ \$(.*?)\$\.\}', src); assert len(qs) == 11
for i, q in enumerate(qs, 1): v, r, b = work(q); E(i, show(v, b)); assert r == (1 if i == 11 else 0)
E(12, 6); assert (2*6+3)+(6+4) == 4*6+1; W(r'423\inb{six}', int('245', 6), int('134', 6), int('423', 6)); assert int('245', 6)+int('134', 6) == int('423', 6)
ps = re.findall(r'\\pr\{\$(.*?)\$', src)
for i, q in enumerate(ps[:14], 1): v, r, b = work(q); P(i, show(v, b)); assert r == (1 if i == 14 else 0)
assert [b for b in range(5, 40) if 2*b+3+3*b+4 == b*b+b+2] == [5]; P(15, 'five'); P(16, show(100//10, 2), 10); T.done()
# column pictures were made by a program from the same numbers and checked by eye
