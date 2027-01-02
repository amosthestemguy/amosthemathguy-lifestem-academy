"""python3 kdp/cover.py NAME [premium]   -> out/kdp-cover-NAME.pdf: back, spine and front on one sheet, sized from the interior's page count."""
import sys, os, subprocess, math
from pypdf import PdfReader
sys.path.insert(0,'kdp'); from books import B, NSM, problems, WBBACK, WBPTS, WBWHO, WBSTRIP
CMYK = {k:(v,w) for k,v,w in [('A8431A', '.18,.96,.80,.24', '.30,1,.85,.55'), ('14623B', '.88,.28,.88,.28', '.92,.42,.92,.55'), ('1B2A6B', '1,.90,.18,.12', '1,.95,.30,.42'), ('14335C', '1,.78,.28,.30', '1,.82,.40,.58'), ('0F5560', '.95,.38,.42,.30', '1,.50,.52,.58'), ('4A2A5E', '.78,.95,.22,.18', '.85,1,.35,.48')]}  # (background, band), mixed for print
n = sys.argv[1]; b = dict(B[n]); WB = 'wb' in sys.argv; doc = ('kdp-wb-' if WB else 'kdp-')+n; pages = len(PdfReader(f'out/{doc}.pdf').pages)
S = pages*(0.002347 if 'premium' in sys.argv else 0.002252); W = 17.25+S; H = 11.25; F = 8.625+S; cx = F+4.25
def theme():
    sc=1; a(rf'\begin{{scope}}[shift={{({cx-3.4},{2.0 if L3 else 2.2})}},scale={.92 if L3 else 1}]'); o.extend(b['art']); a(r'\end{scope}')
WBN = int(open(f'out/{doc}.count').read()) if WB else 0
o = []; a = o.append
def cards():
    for i,l in enumerate(['Touch it','See it','Write it']):
        x = cx-3.72+i*2.52; a(rf'\fill[white,rounded corners=10pt] ({x},3.0) rectangle ({x+2.4},6.1);\node[navyish,font=\sffamily\bfseries\Large] at ({x+1.2},5.68) {{{l}}};')
        for r in range(3):
            for c in range(4):
                X, Y = x+.36+c*.56, 3.55+r*.72
                if i==0: a(rf'\node at ({X},{Y}) {{\includegraphics[width=.5in]{{foundations/icons/red-apple.pdf}}}};')
                if i==1: a(rf'\fill[base] ({X},{Y}) circle (.19);')
        if i==2: a(rf'\node[navyish,font=\sffamily\bfseries\fontsize{{30}}{{34}}\selectfont,align=center] at ({x+1.2},4.3) {{$\mathsf{{3\times4}}$\\[6pt]$\mathsf{{=12}}$}};')
def pythagoras():
    u=.46; ox,oy = cx-2*u, 2.45+4*u
    P=lambda x,y: f'({ox+x*u:.3f},{oy+y*u:.3f})'
    for col,p,e,f,k in (('gold',(0,-4),(1,0),(0,1),4),('white',(-3,0),(1,0),(0,1),3),('soft',(4,0),(.6,.8),(-.8,.6),5)):
        for i in range(k):
            for j in range(k):
                q=[(p[0]+(i+s)*e[0]+(j+t)*f[0], p[1]+(i+s)*e[1]+(j+t)*f[1]) for s,t in ((.05,.05),(.95,.05),(.95,.95),(.05,.95))]
                a(rf'\fill[{col}] '+'--'.join(P(*z) for z in q)+'--cycle;')
    a(rf'\draw[white,line width=2.5pt,line join=round] {P(0,0)}--{P(4,0)}--{P(0,3)}--cycle;\draw[white,line width=1.2pt] {P(.45,0)}--{P(.45,.45)}--{P(0,.45)};')
def sieve():
    s=.5; x0,y0=cx-5*s,6.95
    for k in range(1,101):
        r,c=divmod(k-1,10); x,y=x0+c*s,y0-r*s; pr=k>1 and all(k%d for d in range(2,int(k**.5)+1))
        a(rf'\fill[{"gold" if pr else "tile"},rounded corners=3pt] ({x+.03},{y-.03}) rectangle ({x+s-.03},{y-s+.03});\node[font=\sffamily{chr(92)+"bfseries" if pr else ""}\normalsize,{"dark" if pr else "soft"}] at ({x+s/2},{y-s/2}) {{{k}}};')
def envelope():
    x0,y0,L=F+.85,2.55,6.8; h=4.4; N=26
    for i in range(N+1): a(rf'\draw[{"gold" if i%2==0 else "soft"},line width=.9pt] ({x0+L*i/N:.3f},{y0})--({x0},{y0+h*(1-i/N):.3f});\draw[{"gold" if i%2==0 else "soft"},line width=.9pt] ({x0+L*(1-i/N):.3f},{y0+h})--({x0+L},{y0+h*i/N:.3f});')
    a(rf'\draw[white,line width=2pt] ({x0},{y0}) rectangle ({x0+L},{y0+h});')
def parabolas():
    x0,y0,L,h=F+.85,2.5,6.8,4.9
    a(rf'\begin{{scope}}\clip ({x0},{y0}) rectangle ({x0+L},{y0+h});')
    for i in range(18): a(rf'\draw[tile,line width=.8pt] ({x0+i*.4},{y0})--++(0,{h});\draw[tile,line width=.8pt] ({x0},{y0+i*.4})--++({L},0);')
    ox,oy=x0+3.6,y0+.8
    a(rf'\draw[soft,line width=1.6pt] ({x0},{oy})--({x0+L},{oy}) ({ox},{y0})--({ox},{y0+h});')
    for c,col,w in ((.12,'soft',2),(.3,'soft',2),(3,'soft',2),(.75,'gold',5)): a(rf'\draw[{col},line width={w}pt,samples=80,domain=-3.6:3.3] plot ({{{ox}+\x}},{{{oy}+{c}*\x*\x}});')
    # line y = .6x + 1.35 meets y = .75x^2 where .75x^2-.6x-1.35=0: x = 1.8 and x = -1
    a(rf'\draw[white,line width=3pt] ({ox-3.6},{oy+.6*-3.6+1.35})--({ox+3.3},{oy+.6*3.3+1.35});')
    for x in (1.8,-1): a(rf'\fill[white] ({ox+x},{oy+.75*x*x}) circle (.11);\fill[base] ({ox+x},{oy+.75*x*x}) circle (.055);')
    a(r'\end{scope}')
def circle():
    R=1.42; ox,oy=F+2.35,4.9; X=ox+R+.35; L=F+8.5-.75-X
    for k in range(16): t=math.radians(k*22.5); a(rf'\draw[tile2,line width=1pt] ({ox},{oy})--({ox+R*math.cos(t):.3f},{oy+R*math.sin(t):.3f});')
    a(rf'\draw[soft,line width=1.4pt] ({ox-R-.25},{oy})--({X+L},{oy}) ({ox},{oy-R-.25})--({ox},{oy+R+.25});\draw[white,line width=3.5pt] ({ox},{oy}) circle ({R});')
    a(rf'\draw[gold,line width=5pt,samples=120,domain=0:360] plot ({{{X}+\x*{L/360:.6f}}},{{{oy}+{R}*sin(\x)}});')
    t=45; px,py=ox+R*math.cos(math.radians(t)),oy+R*math.sin(math.radians(t)); q=X+L*t/360
    a(rf'\draw[gold,line width=3pt] ({ox},{oy})--({px},{py});\draw[gold,line width=1.6pt,dash pattern=on 5pt off 4pt] ({px},{py})--({q},{py});\draw[white,line width=2pt] ({ox+.42},{oy}) arc (0:45:.42);\fill[white] ({px},{py}) circle (.1) ({q},{py}) circle (.1);')
    for k in range(1,5): a(rf'\draw[soft,line width=1.4pt] ({X+L*k/4},{oy-.08})--++(0,.16);')
a(rf'\fill[base] (0,0) rectangle ({W},{H});\fill[dark] (0,0) rectangle ({W},1.55);\fill[gold] (0,1.55) rectangle ({W},1.61);')
L3 = b['big'].count(r'\\')>1
if WB:   # the workbook: same family and colour, but the lower front is light, like a page waiting to be written on
    hi = 6.42 if L3 else 6.85; lo = 1.61; mid = (hi+lo)/2; old = {'array':4.55,'pythagoras':4.98,'sieve':4.45,'envelope':4.75,'parabolas':4.95,'circle':4.9}[b['motif']]
    sc = {'array':.98,'pythagoras':.80,'sieve':.86,'envelope':.86,'parabolas':.84,'circle':1}[b['motif']]
    a(rf'\fill[paper] ({F},{lo}) rectangle ({W},{hi});\begin{{scope}}[shift={{({cx},{mid})}},scale={sc},shift={{({-cx},{-old})}}]'); k0 = len(o)
{'array':cards,'pythagoras':pythagoras,'sieve':sieve,'envelope':envelope,'parabolas':parabolas,'circle':circle,'theme':theme}[b['motif']]()
if WB:
    if b['motif']!='array': o[k0:] = [q.replace('[white','[ink').replace('white,line','ink,line').replace('{white}','{ink}').replace('tile2','ptile2').replace('tile','ptile').replace('pptile','ptile').replace('soft','psoft').replace('base','paper') for q in o[k0:]]
    a(r'\end{scope}')
# front
WK = r'\\\textcolor{gold}{Workbook}' if WB else ''
if WB: b.update(sub='Two Pages of Practice for Every Lesson', strip=WBSTRIP[n], spine=b['spine']+' Workbook', head='You learn mathematics by doing it.', back=WBBACK, pts=WBPTS, who=WBWHO[n])
top = b['brand'].upper()+(r'\quad '+b['tag'] if b['tag'] else ''); fs = 42 if L3 else 52
a(rf'\node[anchor=north west,align=left,text width=7.3in,inner sep=0] at ({F+.7},{H-.8}) {{\raggedright{{\sffamily\bfseries\Large\color{{gold}}{top}\par}}\vspace{{14pt}}{{\sffamily\bfseries\fontsize{{{fs}}}{{{round(fs*1.13)}}}\selectfont\spaceskip=.3em\color{{white}}{b["big"]}{WK}\par}}\vspace{{14pt}}{{\sffamily\LARGE\color{{white}}{b["sub"]}\par}}}};')
TEAM = r'\,\ {\LARGE\& the Counting to Calculus Team}' if n in ('primary1-6','primary1-jss3','ss1-ss3','ctc-volume-1','vol2','vol3') else ''
a(rf'\node[anchor=west,inner sep=0,white,font=\sffamily\bfseries\huge] at ({F+.7},1.02) {{Amos Tarfa{TEAM}}};\node[anchor=west,inner sep=0,soft,font=\sffamily\large] at ({F+.7},.56) {{{b["strip"]}}};')
# spine
m = 8.625+S/2
a(rf'\node[rotate=-90,anchor=west,inner sep=0,white,font=\sffamily\bfseries\Large] at ({m},{H-.6}) {{\textcolor{{gold}}{{{b["brand"]}}}\quad {b["spine"]}}};\node[rotate=-90,anchor=east,inner sep=0,white,font=\sffamily\bfseries\Large] at ({m},.4) {{Tarfa}};')
# back; the lower right corner stays empty for the barcode KDP prints
pr = f"{problems(n)//100*100:,}" if not WB else f'{WBN//100*100:,}'
items = ''.join(r'\item '+p.replace('{pr}',pr) for p in b['pts'])
note = r'\par\vspace{6pt}{\normalsize\color{soft}'+b['note']+r'\par}' if b.get('note') else ''
a(rf'\node[anchor=north west,align=left,text width=6.9in,inner sep=0,white] at (.875,{H-.95}) {{\raggedright\sffamily{{\bfseries\fontsize{{29}}{{36}}\selectfont\spaceskip=.3em\color{{gold}}{b["head"]}\par}}\vspace{{20pt}}{{\fontsize{{15}}{{20.5}}\selectfont{{}} {b["back"]}\par}}\vspace{{20pt}}{{\fontsize{{15}}{{20.5}}\selectfont{{}} \bfseries\color{{gold}}Inside\par}}\vspace{{4pt}}{{\fontsize{{15}}{{20.5}}\selectfont{{}} \begin{{itemize}}[leftmargin=1.2em,itemsep=6pt,topsep=2pt]{items}\end{{itemize}}}}\vspace{{10pt}}{{\fontsize{{15}}{{20.5}}\selectfont{{}} \bfseries\color{{gold}}Who it is for\par}}\vspace{{5pt}}{{\fontsize{{15}}{{20.5}}\selectfont{{}}  {b["who"]}\par}}{note}}};')
a(rf'\node[anchor=west,align=left,text width=4.8in,inner sep=0,white,font=\sffamily] at (.875,.82) {{{{\bfseries\large Amos Tarfa}} teaches mathematics and leads Counting to Calculus and the Nigerian School of Mathematics.\\[4pt]\textcolor{{gold}}{{CountingToCalculus.org}}}};')
tex = r'''\documentclass{article}\usepackage[T1]{fontenc}\usepackage[scaled=.95]{helvet}\usepackage[cmyk]{xcolor}\usepackage{tikz,enumitem,amsmath}
\usepackage[paperwidth=%fin,paperheight=%fin,margin=0in]{geometry}\pagestyle{empty}\parindent=0pt
\definecolor{base}{cmyk}{%s}\definecolor{dark}{cmyk}{%s}\definecolor{gold}{cmyk}{0,.22,.90,0}\definecolor{navyish}{cmyk}{1,.78,.28,.30}
\colorlet{ink}{base}\colorlet{paper}{base!7!white}\colorlet{psoft}{base!55!white}\colorlet{ptile}{base!20!white}\colorlet{ptile2}{base!35!white}\colorlet{soft}{base!28!white}\colorlet{tile}{base!82!white}\colorlet{tile2}{base!60!white}
\begin{document}\begin{tikzpicture}[remember picture,overlay,x=1in,y=1in,shift={(current page.south west)}]
%s
\end{tikzpicture}\end{document}''' % (W,H,*CMYK[b['base']],'\n'.join(o))
f = f'out/kdp-cover-{"wb-" if WB else ""}{n}'; open(f+'.tex','w').write(tex)
for _ in 1,2: r = subprocess.run(['pdflatex','-interaction=nonstopmode','-output-directory=out',f+'.tex'],capture_output=True,text=True,errors='replace')
print(n,pages,'pages, spine %.3f in, cover %.3f x %.3f in'%(S,W,H),[l for l in r.stdout.split('\n') if l.startswith('!') or 'Overfull' in l][:4])
