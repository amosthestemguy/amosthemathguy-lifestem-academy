# Solves every generated placement question again from its words. Usage: python3 place_check.py questions.json
import json,re,sys
from fractions import Fraction as Fr
from math import sqrt,atan,degrees
Q=json.load(open(sys.argv[1]))
num=lambda s:[Fr(x) for x in re.findall(r'(?<![\d.])-?\d+(?:\.\d+)?',s.replace(',',''))]
fr=lambda s:[Fr(int(a),int(b)) for a,b in re.findall(r'\[(\d+)/(\d+)\]',s)]
def val(s):
    s=s.replace(',','');return Fr(*map(int,s.split('/'))) if '/' in s else Fr(s)
def ev(s,**v):  # arithmetic with the usual order
    s=s.replace(',','').replace('×','*').replace('÷','/').replace('^','**');s=re.sub(r'(\d|\))\s*\(',r'\1*(',s);s=re.sub(r'(\d)\s*([a-z])',r'\1*\2',s)
    s=re.sub(r'\d+(\.\d+)?',lambda m:f'Fr("{m[0]}")',s);return eval(s,{'Fr':Fr},v)
def lin(eq,**kw):  # linear in x
    l,r=eq.split('=');f=lambda x:ev(l,x=Fr(x),**kw)-ev(r,x=Fr(x),**kw);return -f(0)/(f(1)-f(0))
pt=lambda s:tuple(int(x) for x in re.findall(r'-?\d+',s))
def solve(q):
    l,t=q['l'],q['q'];N=num(t)
    if l in('0.5','1.3','1.5','2.3','2.5','2.4','5.3','5.4'):return ev(t.split('=')[0])
    if l=='0.2':return N[1]-N[0]
    if l=='0.7':return N[0]/4
    if l in('1.6','3.5'):return lin(re.search(r'Solve (.*?)\. What',t)[1])
    if l=='3.2':m=re.search(r'is (.*?) when a = (-?\d+) and b = (-?\d+)',t);return ev(m[1],a=Fr(m[2]),b=Fr(m[3]))
    if l=='4.4':return sum(fr(t))
    if l=='4.3':a,b=fr(t);return a/b
    if l=='4.8':return N[-1]/fr(t)[0]
    if l=='5.8':return Fr(int(round(sqrt(N[0]**2+N[1]**2)*1e6)),10**6)
    if l=='6.2':d=int(re.search(r'\[x/(\d+)\]',t)[1]);return d*fr(t)[0]
    if l=='6.6':T,a,b=N;return T*max(a,b)/(a+b)
    if l=='6.8':v,h,m=N;return v*(h+m/60)
    if l=='7.2':return N[0]*N[1]/100
    if l=='7.4':return (N[1]-N[0])/N[0]*100
    if l=='7.7':return N[0]/(1-N[1]/100)
    if l=='9.1':b,p,_,s=N[:4];return p+s
    if l=='9.2':m=re.match(r'(\d+)\^-(\d+)',t);return Fr(1,int(m[1])**int(m[2]))
    if l=='9.3':m=re.search(r'([\d.]+) × 10\^(\d)',t);return Fr(m[1])*10**int(m[2])
    if l=='10.9':m=re.match(r'(\d+)x \+ y = (\d+) and x - y = (-?\d+)',t);a,p,d=map(Fr,m.groups());return (p+d)/(a+1)
    if l=='10.7':m=re.search(r'- (\d+)x \+ (\d+)',t);b,c=int(m[1]),int(m[2]);return max(x for x in range(-60,60) if x*x-b*x+c==0)
    if l=='11.4':return 180-N[0]-N[1]
    if l=='11.12':a,b=N[0],N[1];return b*N[3]/a
    if l=='11.6':n=int(re.search(r'\((\d+) sides',t)[1]);return n*(180-Fr(360,n))
    if l=='12.5':return Fr(1,2)*N[0]*N[1]
    if l=='12.10':return N[0]*N[1]*N[2]
    if l=='12.6':return 2*Fr(22,7)*N[0]
    if l=='13.2':return N[0]*Fr(1,2)
    if l=='13.1':return (N[0]+180)%360
    if l=='13.3':return Fr(round(degrees(atan(N[0]/N[1])),6)).limit_denominator(1000)
    if l=='14.3':a=[Fr(x) for x in re.findall(r'\d+',t)];return a[0]*a[1]+a[2]*a[3]+a[4]*a[5]
    if l=='14.6':r,b,g=[Fr(x) for x in re.findall(r'\d+',t)];return b/(r+b+g)
    if l=='14.7':n,r=[Fr(x) for x in re.findall(r'\d+',t)];return (r/n)**2
def choice(q): # the choices that are right
    l,t=q['l'],q['q']
    if l=='3.4':
        e=re.search(r'Simplify (.*)\.',t)[1];P=[(2,3),(5,7),(11,4)]
        f=lambda s,x,y:ev(re.sub(r'(\d)xy',r'\1*x*y',s),x=Fr(x),y=Fr(y));return[o for o in q['o'] if all(f(o,*p)==f(e,*p) for p in P)]
    if l=='10.4':
        e=re.search(r'Factor (.*)\.',t)[1];return[o for o in q['o'] if all(ev(o,x=Fr(x))==ev(e,x=Fr(x)) for x in(2,3,11))]
    if l=='8.1':
        a,h,b,v=re.search(r'plane, (\d+) (\w+) and (\d+) (\w+)',q['sv']).groups();c=re.search(r'<circle cx="(\d+)" cy="(\d+)"',q['raw']);w=(int(a)*(1 if h=='right' else -1),int(b)*(1 if v=='up' else -1))
        assert w==((int(c[1])-132)//22,(132-int(c[2]))//22);return[o for o in q['o'] if pt(o)==w]
    if l=='8.2':m,b=map(int,re.search(r'y = (\d+)x - (\d+)',t).groups());return[o for o in q['o'] if pt(o)[1]==m*pt(o)[0]-b]
    if l=='8.5':m,b=map(int,re.search(r'y > (\d+)x \+ (\d+)',t).groups());return[o for o in q['o'] if pt(o)[1]>m*pt(o)[0]+b]
bad=0;n={}
for q in Q:
    n[q['l']]=n.get(q['l'],0)+1
    if q.get('o'): ok=choice(q)==[q['a']] and len(q['o'])==4
    else: ok=solve(q)==val(q['a'])
    if re.search(r'\+ 0\b|\+ -|- -|undefined|NaN|\.\d{4}',q['q']):ok=False
    if not ok:
        bad+=1
        if bad<9:print('CHECK',q['l'],q['q'],'=>',q['a'],q.get('o'))
print(len(Q),'questions,',len(n),'kinds,',bad,'problems');sys.exit(bool(bad))
