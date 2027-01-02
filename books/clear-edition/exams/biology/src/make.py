# python3 exams/biology/src/make.py  : turns src/*.txt into the Exam Practice files and tests (CLEP: question | right | 4 wrong | reason, 5 choices; AP: 3 wrong, 4 choices) (then run tool.py on them)
import os,sys,re,random,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../..')
def rows(f):
    for l in open(f'exams/biology/src/{f}'):
        l=l.rstrip('\n')
        if not l.strip() or l.startswith('%'):continue
        if l[0]=='#':yield '#',l[1:].strip();continue
        p=[x.strip() for x in re.split(r' \|(?: |$)',l)]
        yield 'q',p
def practice(book,f,note,fr):
    ch={};c=None
    for k,p in rows(f):
        if k=='#':c=int(p);ch[c]=[];continue
        v='' if fr else 'v';assert len(p)==(7 if v else 6),(len(p),p);ch[c].append('\\mc'+v+''.join('{'+x+'}' for x in p))
    for c,L in ch.items():
        assert len(L)==20,(book,c,len(L))
        x=''
        if fr:
            q=open('exams/biology/src/ap-written-practice.tex').read().split('%%');x=[y for y in q if y.startswith(f' {c}\n')][0].split('\n',1)[1]
        open(f'exams/books/{book}/{c:02d}-99.tex','w').write('\\input{exams/biology/bio}\n\\topic{}{Exam Practice}\n\n\\key{'+note+'}\n\n\\begin{practice}\n'+'\n'.join(L)+'\n'+x+'\\end{practice}\n')
def tests(book,f):
    s=open(f'exams/biology/src/{book}-tests.tex').read()
    T={};c=None;n={}
    for k,p in rows(f):
        if k=='#':c=p;T[c]=[];continue
        v='v' if 'clep' in book else '';assert len(p)==(8 if v else 7),(len(p),p);p[1]=re.sub(r'^(\\begin\{tikzpicture\}.*?\\end\{tikzpicture\})\\par ',lambda m:'Use the picture. \\dt{'+m[1]+'}',p[1]);T[c].append('\\mq'+v+''.join('{'+x+'}' for x in p))
    for c,L in T.items():
        g=collections.Counter(re.match(r'\\mqv?\{(\d\d)',x)[1] for x in L);print(book,c,len(L),sorted(g.items()));random.Random(c+book).shuffle(L);s=s.replace(f'%%{c}%%','\n'.join(L))
    open(f'exams/books/{book}/tests.tex','w').write(s)
w=sys.argv[1]
if w=='cp':practice('clep-biology','clep-practice.txt','20 questions like the exam. Give yourself 16 minutes. No calculator. Answer every question.',0)
if w=='ap':practice('ap-biology','ap-practice.txt','20 multiple choice questions, 30 minutes. Then 2 written questions: write in full sentences and show your work. You may use a calculator.',1)
if w=='ct':tests('clep-biology','clep-tests.txt')
if w=='at':tests('ap-biology','ap-tests.txt')
