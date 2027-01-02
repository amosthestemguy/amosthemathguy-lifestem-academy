# python3 exams/careers/split.py < source : writes each part that starts with "%%% CC-TT" to exams/careers/CC-TT.tex
import sys,re,os
d=os.path.dirname(os.path.abspath(__file__))
p=re.split(r'(?m)^%%% (\d\d-\d\d)\n',sys.stdin.read())
def fix(l):
    a=l.split('&')[0]
    return '\\fs '+l if '&' in l and '\\frac' in a and not l.startswith(('\\fs','\\pr','\\cell','\\ex')) else l   # room for tall fractions
for k,v in zip(p[1::2],p[2::2]):open(f'{d}/{k}.tex','w').write('\n'.join(map(fix,v.strip().split('\n')))+'\n')
