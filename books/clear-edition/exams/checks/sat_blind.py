"""Second solving of the Reading and Writing questions of the SAT book.
sheet N : print the questions of part N without the key, choices in a new order
check   : compare exams/checks/sat_src/blind_answers.json with the key"""
import json,glob,random,sys,os,re
D=os.path.dirname(os.path.abspath(__file__))+'/sat_src/'
def load():
    o=[]
    for f in sorted(glob.glob(D+'[1t]*.json')):
        n=os.path.basename(f)[:-5]
        for i,(tp,p,st,r,w) in enumerate(json.load(open(f))):
            c=[r]+w;random.Random(f'{p}{st}{r}').shuffle(c);o.append((f'{n}#{i+1}',p,st,c,'ABCD'[c.index(r)]))
    return o
clean=lambda s:re.sub(r'\\begin\{axis\}\[.*?(title=|\])','[AXIS]',re.sub(r'\\(setlength|renewcommand)\{[^}]*\}\{[^}]*\}|\\(footnotesize|sffamily|textbf|emph|hd|par|vspace\{\w*\})','',s)).replace('\\bl','____').replace('\\item','*')
if __name__=='__main__':
    Q=load()
    if sys.argv[1]=='sheet':
        a,b=map(int,sys.argv[2:4])
        for k,p,st,c,_ in Q[a:b]:print(f'{k}: {clean(p)}\n ? {clean(st)}\n '+' | '.join(f'{l}) {clean(x)}' for l,x in zip('ABCD',c)))
    else:
        A=json.load(open(D+'blind_answers.json'));miss=[q[0] for q in Q if q[0] not in A];bad=[(q[0],A[q[0]],q[4]) for q in Q if q[0] in A and A[q[0]]!=q[4]]
        print(len(Q),'questions; answered',len(Q)-len(miss),'; different from the key:',bad,'; missing',miss)
