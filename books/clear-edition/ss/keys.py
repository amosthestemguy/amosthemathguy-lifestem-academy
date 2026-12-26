# python3 ss/keys.py : writes ss/front/keys.tex, every lesson's key idea in one place, for quick revision
import glob,re
exec(open('review.py').read().split("BAD=")[0])
o=['\\backpart{All the Key Ideas}The rule from every lesson, in one place. Read one chapter a day in the last weeks before an examination.\\par{\\small']
for f in sorted(glob.glob('ss/topics/*.tex')):
    s=re.sub(r'(?m)(?<!\\)%.*$','',open(f).read())
    c=re.search(r'\\chap\s*(?=\{)',s)
    if c:a=args(s,c.end(),2);o.append(f'\\par\\vspace{{9pt}}{{\\sffamily\\bfseries\\large\\color{{orange}}{a[0]}.\\enspace {a[1]}\\par}}')
    m=re.search(r'\\topic\s*(?=\{)',s);k=re.search(r'\\key\s*(?=\{)',s)
    if not(m and k):continue
    n,t=args(s,m.end(),2);k=args(s,k.end(),1)[0]
    if n and 'tikz' not in k:o.append(f'\\par\\vspace{{4pt}}\\noindent\\begin{{minipage}}{{\\linewidth}}\\hangindent=2.6em\\hangafter=0{{\\sffamily\\bfseries\\footnotesize\\color{{navy}}{n}\\enspace {t}.}}{chr(92)+'par ' if 'tabular' in k or 'array' in k else chr(92)+'enspace '}{k.strip()}\\end{{minipage}}')
open('ss/front/keys.tex','w').write('\n'.join(o)+'}\n')
