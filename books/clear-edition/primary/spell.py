#!/usr/bin/env python3
# python3 primary/spell.py : writes primary/gen/ = the lessons, reviews and papers in British-Nigerian spelling (LaTeX commands and options are left alone)
import re,glob,os,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
W=[(r'(kilo|centi|milli)?(m)eter(s?)',lambda m:(m[1]or'')+m[2]+'etre'+m[3]),(r'(milli|centi)?(l)iter(s?)',lambda m:(m[1]or'')+m[2]+'itre'+m[3]),(r'(c)enter(s?)(?=[ .,?;:\'}$)]|$)(?!\)?[\]}])(?<! at center)(?<!, center)',lambda m:m[1]+'entre'+m[2]),(r'(c)olor(s|ed|ing|ful)?',lambda m:m[1]+'olour'+(m[2]or'')),(r'(t)rapezoid(s?)',lambda m:m[1]+'rapezium'+m[2]),(r'(f)avorite',lambda m:m[1]+'avourite'),(r'(n)eighbor(s?)',lambda m:m[1]+'eighbour'+m[2]),(r'(i)nstallment(s?)',lambda m:m[1]+'nstalment'+m[2]),(r'(g)ray',lambda m:m[1]+'rey')]
def ng(s):
    for p,r in W:s=re.sub(r'(?<![\\A-Za-z=_.-])(?<!\{)'+p+r'(?![A-Za-z=_}\]!:-])',r,s,flags=re.I)
    return re.sub(r'\b([Aa]) metre read',r'\1 meter read',s)
def words(s):   # {meter} and similar inside text braces
    return re.sub(r'(\\(?:textbf|emph|text|defn)\{)(kilo|centi|milli)?(met|lit|cent)er(s?)\}',lambda m:m[1]+(m[2]or'')+m[3]+'re'+m[4]+'}',s)
shutil.rmtree('primary/gen',ignore_errors=True);os.makedirs('primary/gen/r')
for f in glob.glob('primary/topics/*.tex')+['primary/exams/papers.tex']:open('primary/gen/'+os.path.basename(f),'w').write(words(ng(open(f).read())))
for f in glob.glob('review/primary/*.tex'):open('primary/gen/r/'+os.path.basename(f),'w').write(words(ng(open(f).read())))
