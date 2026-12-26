# Helper for the checks of chapters 7 to 9: reads the topic file, so a computed value is compared with what is printed.
import re, os
from fractions import Fraction as F
from math import isclose
class Topic:
    def __init__(s, name, sub='topics'):
        t = open(os.path.join(os.path.dirname(__file__), '..', sub, name + '.tex')).read()
        def group(i):
            d = 0
            for j in range(i, len(t)):
                if t[j] in '{}' and t[j-1] != '\\':
                    d += 1 if t[j] == '{' else -1
                    if d == 0: return t[i+1:j], j + 1
        def grab(rx, k):
            out = []
            for m in re.finditer(rx, t):
                i, g = m.end() - 1, []
                for _ in range(k):
                    while t[i] in ' \n%': i += 1
                    a, i = group(i); g.append(a)
                out.append(g)
            return out
        s.ex = [g[0] + ' ' + g[1] for g in grab(r'\\ex(?:fig)?\{', 2)]
        s.pr = [g[1] for g in grab(r'\\pr\{', 2)]
        s.wo = [g[3] for g in grab(r'\\world\{', 4)]
        s.seen = set(); s.name = name
    def _has(s, text, vals, tag):
        n = re.sub(r'\{,\}|(?<=\d),(?=\d{3})', '', text)
        nums = [float(x) for x in re.findall(r'(?<![\d.])-?\d+(?:\.\d+)?', n)]
        flat = re.sub(r'\s|\\[,;]|\\text|\\d?(?=frac)', '', n)
        for v in vals:
            if isinstance(v, F) and v.denominator > 1: ok = 'frac{%d}{%d}' % (abs(v.numerator), v.denominator) in flat
            elif isinstance(v, str): ok = re.sub(r'\s', '', v) in flat
            else: ok = any(isclose(float(v), x, rel_tol=1e-9, abs_tol=1e-12) for x in nums)
            assert ok, (s.name, tag, v, text)
        s.seen.add(tag)
    def E(s, n, *v): s._has(s.ex[n-1], v, ('E', n))
    def P(s, n, *v): s._has(s.pr[n-1], v, ('P', n))
    def W(s, *v): s._has(s.wo[0], v, ('W', 1))
    def done(s, ex=(), pr=()):          # ex, pr: picture or word items checked by eye
        want = {('E', i+1) for i in range(len(s.ex))} | {('P', i+1) for i in range(len(s.pr))} | {('W', i+1) for i in range(len(s.wo))}
        left = want - s.seen - {('E', i) for i in ex} - {('P', i) for i in pr}
        assert not left, (s.name, 'not checked', sorted(left)); print(s.name, 'ok', len(s.ex), 'examples', len(s.pr), 'practice')
def close(a, b): assert isclose(a, b, rel_tol=1e-9), (a, b)
def inbase(n, b):
    d = ''
    while n: d = '0123456789ABCDEF'[n % b] + d; n //= b
    return d or '0'
