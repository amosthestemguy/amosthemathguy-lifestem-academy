#!/usr/bin/env python3
# python3 exams/checks/biology_arith.py [-v] : works out every written calculation of numbers (12\div3=4, \dfrac{8}{2}=4, 0.3^2=0.09 ...) in the
# biology topics, Exam Practice files and tests, and compares both sides of each = or \approx, allowing for the rounding shown.
import re,glob,os,sys,math
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
F=sorted(glob.glob('exams/biology/[01]*.tex')+glob.glob('exams/books/*-biology/*.tex'))
def group(s,i):
    d=0;j=i
    while 1:
        d+=(s[j]=='{')-(s[j]=='}');j+=1
        if d==0:return s[i+1:j-1],j
def conv(s):
    s=re.sub(r'\\text\{[^{}]*\}\^\d','',s)
    s=re.sub(r'\\text\{[^{}]*\}|\\%|\\,|\\;|\\ |\\!|~|\\quad|\\qquad|\\textdegree','',s).replace('{,}','').replace('\\left','').replace('\\right','')
    s=re.sub(r'(?<=\d),(?=\d{3})','',s)
    for a,b in(('\\dfrac','\\frac'),('\\tfrac','\\frac'),('\\times','*'),('\\cdot','*'),('\\div','/'),('−','-'),('\\pi','(3.141592653589793)')):s=s.replace(a,b)
    while '\\frac' in s:
        i=s.rindex('\\frac');j=i+5;A=[]
        for _ in 0,1:
            while s[j]==' ':j+=1
            if s[j]=='{':a,j=group(s,j)
            else:a=s[j];j+=1
            A.append(a)
        s=s[:i]+f'(({A[0]})/({A[1]}))'+s[j:]
    while '\\sqrt' in s:
        i=s.rindex('\\sqrt');j=i+5
        while s[j]==' ':j+=1
        if s[j]=='{':a,j=group(s,j)
        else:a=s[j];j+=1
        s=s[:i]+f'(({a})**.5)'+s[j:]
    s=re.sub(r'\^\{([^{}]*)\}',r'**(\1)',s);s=re.sub(r'\^(\d)',r'**\1',s)
    s=re.sub(r'(?<=[\d)])\s*(?=\()','*',s)
    s=re.sub(r'(\d|\))\s+(?=\d)',r'\1#',s)
    return s.strip()
def val(s):
    s=conv(s)
    if not s or not re.fullmatch(r'[\d.+\-*/() ]+',s) or not re.search(r'\d',s):return None
    try:return float(eval(re.sub(r'(?<![\d.])0+(?=\d)','',s)))
    except Exception:return None
def step(s):                          # half of the last place shown (only for a plain number)
    t=s.replace('{,}','').replace(',','');m=re.fullmatch(r'\s*-?\s*(\d*)(?:\.(\d+))?\s*(?:\\%)?\s*',t)
    if not m:return 0
    if m[2]:return .5*10**-len(m[2])
    n=len(m[1])-len(m[1].rstrip('0'));return .5*10**min(n,max(0,len(m[1])-2))
# looked at by hand: 2^20 is 1.05 million; 2 of 1,500,000 is 0.00013 percent
OK=('2^{20}','1{,}500{,}000')
bad=n=0
for f in F:
    for k,l in enumerate(open(f),1):
        if any(w in l for w in OK):continue
        for m in re.finditer(r'\$([^$]+)\$([^&\\$]{0,3}\\%)?',l):
            P=re.split(r'(\\approx|=)',m[1]+(m[2] or ''))
            for i in range(1,len(P)-1,2):
                a,b=P[i-1],P[i+1];pa='\\%' in a;pb='\\%' in b
                x,y=val(a.split(';')[-1]),val(re.split(r'[;:]',b)[0])
                if x is None or y is None:continue
                if pb and not pa and abs(x-y)>.6:x*=100
                n+=1;tol=step(b)*(1.001)+1e-9+(step(a) if re.fullmatch(r'[\d. ]+',a.strip()) else 0)
                if i==1 or P[i]=='\\approx' or 1:
                    if abs(x-y)>tol or(P[i]=='=' and abs(x-y)>max(1e-9,step(b)*1.001)):bad+=1;print('CHECK',f,k,m[0][:120],x,y)
                if '-v' in sys.argv:print(f,k,m[0])
        # words: 12 $\div$ 3 is rare; plain-text numbers are checked in biology_numbers.py
print(n,'calculations worked out,',bad,'to look at')
sys.exit(bool(bad))
