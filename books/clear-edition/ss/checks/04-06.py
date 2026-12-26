from _c0104 import *
t=T('04-06'); P,E=t.P,t.E; x,y,k=symbols('x y k')
S=lambda f,g:sorted({(a,b) for a,b in solve([f,g],[x,y])})
def ex(n,f,g):
    rows=t.ex[n-1][1].replace(r'\tfrac32','3/2');got=set()
    for m in re.finditer(r'([xy])=(-?[\d/]+),\\(?:quad ?|;) ?([xy])=(-?[\d/]+)',rows): d={m[1]:Rational(m[2]),m[3]:Rational(m[4])};got.add((d['x'],d['y']))
    assert got==set(S(f,g)),(n,got,S(f,g));t.seenx.add(n)
ex(1,y-x-1,y-x**2+2*x+3);ex(2,y-x-1,x**2+y**2-25);ex(3,x+y-7,x*y-12);ex(4,3*x+y-10,x**2+y**2-20);ex(5,x+2*y-7,x*y-6);ex(6,x-y-3,x**2-y**2-21);E(7,Rational(27,9))
f=x**2-2*x-k;v=solve(discriminant(f,x))[0];E(8,v,*solve(f.subs(k,v)));assert v==-1;E(9,discriminant(x**2-x+3,x))
def pp(z,f,g):
    got={(int(a),int(b)) for a,b in re.findall(r'\((-?\d+),(-?\d+)\)',z)};assert got==set(S(f,g)),(z,S(f,g))
assert S(x+y-9,x**2+y**2-45)==[(3,6),(6,3)];E(10,'3 and 6');assert S(x+y-14,x**2+y**2-100)==[(6,8),(8,6)];E(11,'6 cm and 8 cm');ex(12,x+y-5,x*y-6);assert 2**5==32
pp(t.w[0][3].split('crosses')[-1],y-x-2,x**2+y**2-100)
for n,f,g in((1,y-2*x,y-x**2+3),(2,y-x-3,y-x**2-1),(3,x+y-10,x*y-21),(4,y-x+1,x**2+y**2-13),(5,x-y-2,x*y-15),(6,x-y-4,x**2-y**2-40),(7,2*x+y-8,x*y-6),(8,x+3*y-5,x**2+y**2-5),(9,x+y-3,x**2+x*y+y**2-7),(10,x+y-4,x*y-3)): pp(t.pr[n-1][1],f,g);t.seen.add(n)
assert 3**4==81;P(11,Rational(65,5));P(12,*solve(discriminant(x**2-4*x-k,x)));P(13,'No',discriminant(x**2-x+3,x))
for n,f,g in((14,x+y-11,x**2+y**2-65),(15,x+y-17,x**2+y**2-169),(16,x+y-20,x*y-96)): P(n,*S(f,g)[0])
t.done()
