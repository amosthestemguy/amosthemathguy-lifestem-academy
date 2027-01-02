#!/usr/bin/env python3
# python3 ss/chapter0.py : writes ss/topics0/00-NN.tex, the condensed review of Primary 1 to JSS 3 that opens the SS book.
# One page set per chapter of the Primary 1 to JSS 3 book: each lesson's key idea, two short examples, then two practice problems. All text comes from the checked book.
import re,os,glob
src=open('review.py').read().split("book=sys.argv[1]")[0];book='us';exec(src)
CH=['Counting and the First Operations','Whole Numbers','Integers','Expressions and Equations','Fractions','Decimals','Ratio, Proportion and Rates','Percentages and Money','Graphs','Indices, Standard Form, Bases and Logarithms','Algebra','Shapes and Angles','Measuring','Bearings and Trigonometry','Statistics and Probability']
SW=[('GCF','HCF'),('PEMDAS','BODMAS'),('greatest common factor','highest common factor'),('kilometers','kilometres'),('centimeters','centimetres'),('meters','metres'),('meter ','metre '),('liters','litres'),('liter','litre'),('Center','Centre'),('center','centre'),('trapezoid','trapezium'),('Trapezoid','Trapezium'),('color','colour'),('favorite','favourite'),('gas ','petrol '),('Factor $','Factorise $'),('Factor completely','Factorise completely'),('parentheses','brackets'),('Parentheses','Brackets'),('Factoring','Factorising'),('factoring','factorising'),('Factor by','Factorise by'),('meter','metre'),('Slope','Gradient'),('slope','gradient')]
def ng(s):
    for a,b in SW:s=s.replace(a,b)
    s=s.replace('hill gradients','hill slopes').replace('up the gradient. How much higher','up the slope. How much higher');s=re.sub(r'\b([Aa]) metre read',r'\1 meter read',s)
    s=re.sub('(erim|iam|aram|herm[o]m)etre',r'\1eter',s)
    return s.replace('\\colour','\\color').replace('{centre}','{center}').replace('\\centreing','\\centering')
B2=re.compile(BAD.pattern.replace(r'\\\\|','').replace('|table','').replace('tabular|array|','tabular|array|begin|'),BAD.flags)
vis=lambda q:len(re.sub(r'\\[a-zA-Z]+|[{}$&]','',q))
os.makedirs('ss/topics0',exist_ok=True)
for f in glob.glob('ss/topics0/*.tex'):os.remove(f)
tot=[0,0,0]
for ci,(c,fs) in enumerate(files('us')):
    o=[];pr=[]
    if ci==0:o.append('\\chap{0}{Review: Primary 1 to JSS 3}')
    o.append(f'\\topic{{0.{ci+1}}}{{{CH[ci]}}}')
    for f in fs:
        s=re.sub(r'(?m)(?<!\\)%.*$','',open(f).read());m=re.search(r'\\topic\s*(?=\{)',s)
        if not m:continue
        num,title=args(s,m.end(),2);k=re.search(r'\\key\s*(?=\{)',s);key=args(s,k.end(),1)[0] if k else ''
        ex=[];loc=re.findall(r'\\(?:(?:re)?newcommand|def|providecommand)\*?\{?\\([a-zA-Z]+)',s);LOC=re.compile(r'\\(?:'+'|'.join(loc+['zzz'])+r')(?![a-zA-Z])')
        for m in re.finditer(r'\\ex\s*(?=\{)',s):
            a=args(s,m.end(),2)
            if len(a)==2 and not LOC.search(a[0]+a[1]) and a[1].count('\\\\')<=3 and 8<vis(a[0])<95 and vis(a[1])<170 and not BAD.search(a[0]) and not re.search(r'tikz|array|tabular|above|Example|multicolumn',a[1]):ex.append(a)
        if not ex:
            for m in re.finditer(r'\\ex\s*(?=\{)',s):
                a=args(s,m.end(),2)
                if len(a)==2 and not LOC.search(a[0]+a[1]) and not re.search(r'tikz|array|tabular|above|Example|multicolumn',a[0]+a[1]):ex.append(a);break
        pick=ex[len(ex)//2:][:1] if ci not in(3,4,9,10,11,13) else ([ex[0],ex[len(ex)*2//3]] if len(ex)>2 else ex)
        n,P=pool(f);P=[x for x in P if not LOC.search(x[0]+x[1])];P=P[len(P)//4:][:2]
        if not pick and not P:continue
        o.append(f'\\skill{{{title}}}\n'+(f'\\key{{{key.strip()}}}\n' if key and 'tikz' not in key and 'tabular' not in key else '')+''.join(f'\\ex{{{a}}}{{{b}}}\n' for a,b in pick))
        pr+=P;tot[0]+=1;tot[1]+=len(pick);tot[2]+=len(P)
    n=len(pr);st=next(q for q in (7,5,11,3,1) if n%q);pr=[pr[(j*st)%n] for j in range(n)]
    o.append('\\begin{practice}\n'+''.join(f'\\pr{{{q}}}{{{a}}}\n' for q,a in pr)+'\\end{practice}')
    open(f'ss/topics0/{c}.tex','w').write(ng('\n'.join(o)))
print('lessons, examples, practice:',tot)
