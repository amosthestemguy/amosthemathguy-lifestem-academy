# Shared by checks/13-*.py and m13.py: the printed table of ratios, bearings, and a reader for the drawn arrows.
import os,sys,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _c10 import load,H
from math import sin,cos,tan,radians as R,degrees as D,atan2,hypot,atan,asin,acos,sqrt
A=[20,30,35,40,45,50,60,70]
S=dict(zip(A,[.3420,.5,.5736,.6428,.7071,.7660,.8660,.9397])); C={a:S.get(90-a,.8192) for a in A}
T=dict(zip(A,[.3640,.5774,.7002,.8391,1,1.1918,1.7321,2.7475]))
for a in A: assert abs(S[a]-sin(R(a)))<6e-5 and abs(C[a]-cos(R(a)))<6e-5 and abs(T[a]-tan(R(a)))<6e-5
def src(n,d='topics'): return open(os.path.join(H,'..',d,n+'.tex')).read()
def table(s):
    for k,t in(('sin',S),('cos',C),('tan',T)): assert [float(v) for v in re.search(r'\n'+k+r'&([\d.&]+)\\\\',s)[1].split('&')]==[t[a] for a in A]
def near(v,w,d=2): "w is v rounded to d decimal places"; assert abs(v-w)<=.5000001*10**-d,(v,w)
def go(*legs):
    "end point of legs (distance, bearing); gives distance, bearing from the start, east, north"
    x=sum(d*sin(R(b)) for d,b in legs); y=sum(d*cos(R(b)) for d,b in legs); return hypot(x,y),D(atan2(x,y))%360,x,y
back=lambda b:(b+180)%360
def between(a,b): d=abs(a-b)%360; return min(d,360-d)
def ans(n,*want,d='topics'):
    pr=load(n,d)[1]; assert len(pr)==len(want),(len(pr),len(want))
    for (q,a),w in zip(pr,want): assert a.replace('$','')==w,(q,a,w)
def arrows(s,style='navy,very thick'):
    "bearing of every drawn arrow"
    return [round(D(atan2(float(c)-float(a),float(d)-float(b)))%360,1) for a,b,c,d in re.findall(r'\\draw\['+style+r',-Stealth\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\)',s)]
