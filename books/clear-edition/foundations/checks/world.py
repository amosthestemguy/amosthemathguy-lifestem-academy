# The 48 "Out in the World" problems of Volume 1: every answer is computed from the problem and must appear in the printed solution.
from kit_14 import *
from math import lcm, isqrt
R = {}
def w(k, *v): R[k] = v
w('01-01', 'Three hundred eighty-four thousand, four hundred', 80000, round(384400, -4)); w('01-02', 828-679, 11000-828); w('01-03', 16*365, 24*60//16); w('01-04', lcm(8, 12), '9:24'); w('01-05', 7*3+5*2+4*1); w('01-06', 5895-4700)
w('01-07', 18*4); f = [34,41,38,52,35]; w('01-08', '=%d$cm' % (sum(f)//5), 'medianis%dcm' % median(f))
w('02-01', ','.join(map(str, sorted([-18,-25,-12,-21])))); w('02-02', '=%d$' % (-6+15-4)); w('02-03', 8849+10935); w('02-04', '=%d$' % (7*-4), '=%d$' % (-45//9)); w('02-05', '=%d$' % ((-14-9+2)//3)); w('02-06', 'x=%d$' % ((-90+40)//5))
w('03-01', '3h+4', 3*6+4); w('03-02', 343*6); w('03-03', '150+5x', 5*(30+8)); w('03-04', '6x+10', 2*(2*8+5)+2*8); assert 20+6*4 == 8+9*4 == 44; w('03-05', 'h=4', 44)
assert F(12, 16) < F(15, 18); w('04-01', F(3, 4), F(5, 6), 'second'); w('04-02', F(180, 6), F(3, 5)*30); w('04-03', 9/F(3, 4)); w('04-04', F(1,2)+F(1,3), 1-F(5, 6)); assert 3*F(9, 4) == 6+F(3, 4); w('04-05', '6\\frac34', 9/F(9, 4))
assert F(25, 4)-F(11, 4) == 3+F(1, 2); w('04-06', '3\\frac12'); w('04-07', F(3,4)-3*F(1,8)); w('04-08', 1200/F(3, 5))
w('05-01', '9.89, 9.98, 10.08, 10.10', 9.9); assert sorted([10.08,9.98,10.1,9.89]) == [9.89,9.98,10.08,10.1]; s = F('27.35')+F('28.1')+F('26.9')+F('25.48'); w('05-02', s, s-F('106.5')); w('05-03', F('36.5')*F('1.8')); w('05-04', F('7.5')/F('.25'))
assert F(3, 8) < F('.4') < F(7, 16); w('05-05', F(3, 8), .4375); w('05-06', (F('42.5')-F('6.5'))/4); w('05-07', isqrt(64), isqrt(196)); assert 15**2+8**2 == 17**2; w('05-08', 17)
w('06-01', 900//3, 200//2, '3:1'); w('06-02', F(22, 330)*96); w('06-03', 2*8, F(16, 16)); w('06-04', 5000-450); w('06-05', F('2.2')*23, 'Yes'); assert 48 < 50.6
w('07-01', 75, 72, 'third'); w('07-02', F(35, 100)*240, F(6000, 240)); w('07-03', 90, F(120)*F(3, 4)*F(11, 10)); w('07-04', F(1200, 40)); w('07-05', 80000*5*3//100, 92000); a = [360*x//40 for x in (18,10,6,6)]; assert sum(a) == 360; w('07-06', *a)
w('08-01', 'QuadrantII', 6+4, 'left'); w('08-02', 'slopeis2', 'x=%d' % ((100-10)//2))
d = os.path.join(B, 'world', 'vol1'); assert sorted(R) == sorted(f[:-4] for f in os.listdir(d)) and len(R) == 48
icons, places = set(), set()
for k, v in R.items():
    p, i, q, s = groups(open(os.path.join(d, k + '.tex')).read(), 'world', 4)[0]; shows(s, *v); icons.add(i); places.add(p); assert os.path.exists(os.path.join(B, 'icons', i + '.pdf'))
assert len(icons) == len(places) == 48; print('48 world problems ok')
