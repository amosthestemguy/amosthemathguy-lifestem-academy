#!/usr/bin/env python3
# python3 exams/checks/_apstat_make.py SOURCE.t OUT.tex : fills the computed numbers into a topic and writes its check file.
# In the source:  @@ python code @@   <<expression|format>>   ?? question / = right / - wrong x3 / ! reason   >> problem || answer
import re,sys,random,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import _apstat as A
def cut(s):return re.sub(r'\\[a-zA-Z]+|[{}$~]','',s)
def make(src,out,check=None):
    s=open(src).read();ns={k:getattr(A,k) for k in dir(A) if not k.startswith('__')};log=[];rnd=random.Random(os.path.basename(out)+'5');bag=[];n=[0]
    def letter():
        if not bag:bag.extend(rnd.sample('ABCD',4))
        return bag.pop()
    def ev(m):
        e,_,f=m[1].rpartition('|') if re.search(r'\|(\d+z?%?|%|,|raw)?$',m[1]) else (m[1],'','')
        v=eval(e,ns);t=A.show(v,f)
        if '\\begin{t' in t:log.append(f'# picture or table drawn from the data: {e}')
        else:log.append(f'chk({e},{f!r},{t!r})')
        return t
    parts=re.split(r'(?ms)^@@\n(.*?)^@@\n',s);o=''
    for i,p in enumerate(parts):
        if i%2:exec(p,ns);log.append(p.rstrip());continue
        o+=re.sub(r'<<(.+?)>>',ev,p,flags=re.S)
    keys=[]
    def mc(m):
        tp,q=m[1] or '',m[2].strip();L=m[3].strip('\n').split('\n');r=[x[2:].strip() for x in L if x[:2]=='= '];w=[x[2:].strip() for x in L if x[:2]=='- '];why=' '.join(x[2:].strip() for x in L if x[:2]=='! ')
        assert len(r)==1 and len(w)==3,(q[:60],len(r),len(w),L);assert len(set(r+w))==4,('same choice twice',q[:80],r+w)
        r,w=[[re.sub(r'^-(?=[\d.])(.*)$',r'$-\1$',x) for x in y] for y in (r,w)]
        rnd.shuffle(w);k=letter();n[0]+=1;c=w[:];c.insert('ABCD'.index(k),r[0]);keys.append(k)
        pic=any('tikz' in x for x in c);cmd='opts' if pic or (max(map(len,map(cut,c)))<=22 and sum(map(len,map(cut,c)))<=64) else 'optsl'
        body=q+f' \\{cmd}'+''.join('{'+x+'}' for x in c);a=k+(f'. {why}' if why else '')
        return (f'\\q{{{tp}}}{{{body}}}{{{a}}}\n' if tp and 'tests' in out else f'\\pr{{{body}}}{{{a}'+(f' ({tp})' if tp else '')+'}\n')
    o=re.sub(r'(?ms)^\?\?(\d+\.\d+)? (.*?)\n((?:^[=\-!] .*?\n)+)',mc,o)
    o=re.sub(r'(?ms)^>> (.*?) \|\| (.*?)\n(?=>>|\?\?|\\|\n|%|$)',lambda m:f'\\pr{{{m[1].strip()}}}{{{m[2].strip()}}}\n',o)
    for ic in re.findall(r'\\world\{[^}]*\}\{([^}]*)\}',o):assert os.path.exists(f'foundations/icons/{ic}.pdf'),ic
    if '-99' in out:
        o=re.sub(r'\n\(([a-h])\)~',lambda m:'\n\\par\\vspace{3pt}('+m[1]+')~',o)
        o=re.sub(r'(?m)^\\textbf\{((?:Multiple choice|Written questions))\.\} (.*)$',r'\\skill{\1} \2',o)
        o=o.replace('\\begin{practice}','\\begingroup\\renewcommand{\\prhead}[1]{}\\begin{practice}').replace('\\end{practice}','\\end{practice}\\endgroup')
    assert '<<' not in o.replace('\\ll','') and '\n>> ' not in o,re.findall(r'(?m)^>> .*',o)[:2]
    open(out,'w').write(o)
    check=check or f'{H}/statistics_{os.path.basename(out)[:-4]}.py'
    head=f'# Checks {out}: every number is computed again from the data in the problem, then compared with the printed text.\n# Letters of the right choices, in order: {"".join(keys)}. Idea questions (no number) were solved again by hand.\nfrom _apstat import *\ntopic({out!r})\n'
    open(check,'w').write(head+'\n'.join(log)+"\nprint('ok')\n")
    ex=len(re.findall(r'\\ex(?:t|fig|tfig)?\{',o));pr=len(re.findall(r'\\pr\{|\\q\{',o));print(f'{os.path.basename(out)}: {ex} examples, {pr} problems, {len(keys)} choice',''.join(keys))
    return o
if __name__=='__main__':make(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
