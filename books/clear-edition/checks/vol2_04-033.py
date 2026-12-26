# The inequality is recovered from the picture itself: endpoints of the line, dashed or solid, and the shaded side.
from vol2_04_common import *
ex,pr=load('04-033'); new=[ex.pop(i) for i in (13, 11, 10, 7)][::-1]; assert (len(ex)-1,len(pr)-1)==(9,14)
def last(s): return [r for r in rels('$'+'$ $'.join(l.split('&')[0] for l in s.split(r'\\'))+'$') if r[1]!='=' and r[0].free_symbols][-1]
for p,s,g in ex[1:]: picture([last(s)],g)
for p,a in pr[1:13]: picture(rels(a),p)
def through(p,q,sh,solid,r): assert all(r[0].subs({x:t[0],y:t[1]})==0 for t in(p,q)) and ok(r,sh) and (r[1] in('<=','>='))==solid
through((2,1),(6,4),(0,0),True,last(ex[9][1])); through((0,6),(3,0),(0,0),False,rels(pr[13][1])[0]); through((-2,-1),(2,5),(0,0),True,rels(pr[14][1])[0])
print('ok')
# added examples: 7, 10, 11, 13
for p,s,g in new: picture([last(s)],g)
through((0,2),(2,0),(0,0),True,last(new[0][1])); through((1,1),(4,-1),(0,0),False,last(new[3][1]))
