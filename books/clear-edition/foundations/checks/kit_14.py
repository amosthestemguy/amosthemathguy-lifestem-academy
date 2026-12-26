# Helper for the checks of chapter 14 and the Volume 1 world problems: reads a file and compares computed values with what is printed.
import re, os
from fractions import Fraction as F
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def groups(t, name, k):
    out = []
    for m in re.finditer(r'\\' + name + r'\{', t):
        i, g = m.end() - 1, []
        for _ in range(k):
            while t[i] in ' \n%': i += 1
            d, j = 0, i
            while True:
                if t[j] in '{}' and t[j-1] != '\\': d += 1 if t[j] == '{' else -1
                if d == 0: break
                j += 1
            g.append(t[i+1:j]); i = j + 1
        out.append(g)
    return out
def shows(text, *vals):
    n = re.sub(r'\{,\}|(?<=\d),(?=\d{3}(?!\d))', '', text); flat = re.sub(r'\s|\\[,;]|d(?=frac)|t(?=frac)', '', n)
    fr = [F(int(a), int(b)) for a, b in re.findall(r'frac\{?(\d+)\}?\{?(\d+)\}?', flat) if len(a+b) < 9 and int(b)] + [F(int(s[0]), int(s[1])) for s in re.findall(r'frac(\d)([1-9])(?!\d)', flat)]
    nums = [F(x) for x in re.findall(r'(?<![\d.])-?\d+(?:\.\d+)?', n)]
    for v in vals:
        if isinstance(v, str): ok = re.sub(r'\s|[dt](?=frac)', '', v) in flat
        else:
            v = F(v).limit_denominator(10**7); ok = v in nums or v in fr
        assert ok, (v, text)
class T:
    def __init__(s, path):
        t = open(os.path.join(B, path)).read(); s.path = path
        s.ex = [' '.join(groups(t[m.start():], m[1], 3 if m[1] == 'exfig' else 2)[0]) for m in re.finditer(r'\\(ex|exfig)\{', t)]; s.pr = [g[1] for g in groups(t, 'pr', 2)]; s.wo = [g[3] for g in groups(t, 'world', 4)]; s.n = set()
    def E(s, i, *v): shows(s.ex[i-1], *v); s.n.add(('E', i))
    def P(s, i, *v): shows(s.pr[i-1], *v); s.n.add(('P', i))
    def W(s, *v): shows(s.wo[0], *v)
    def done(s, ex=(), pr=()):   # ex, pr: word items checked by reading
        s.n |= {('E', i) for i in ex} | {('P', i) for i in pr}
        left = ({('E', i+1) for i in range(len(s.ex))} | {('P', i+1) for i in range(len(s.pr))}) - s.n
        assert not left, (s.path, sorted(left)); print(s.path, 'ok')
def mean(tab): return F(sum(F(str(x))*f for x, f in tab.items()), sum(tab.values()))
def spread(tab): return sorted(x for x, f in tab.items() for _ in range(f))
def median(l): l = sorted(l); n = len(l); return F(F(str(l[(n-1)//2])) + F(str(l[n//2])), 2)
def mode(tab): m = max(tab.values()); r = [x for x in tab if tab[x] == m]; assert len(r) == 1; return r[0]
def prob(space, ok): space = list(space); return F(sum(map(bool, map(ok, space))), len(space))
