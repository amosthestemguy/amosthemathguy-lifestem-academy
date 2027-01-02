# python3 verses.py <Project Gutenberg 10 as .txt> [files] : lists Bible quotations that do not match a reference given near them.
import re,sys,glob
T=open(sys.argv[1],encoding='utf-8').read()
B='Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth 1_Samuel 2_Samuel 1_Kings 2_Kings 1_Chronicles 2_Chronicles Ezra Nehemiah Esther Job Psalms Proverbs Ecclesiastes Song_of_Solomon Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi Matthew Mark Luke John Acts Romans 1_Corinthians 2_Corinthians Galatians Ephesians Philippians Colossians 1_Thessalonians 2_Thessalonians 1_Timothy 2_Timothy Titus Philemon Hebrews James 1_Peter 2_Peter 1_John 2_John 3_John Jude Revelation'.replace('_','~').split()
B=[b.replace('~',' ') for b in B];n=lambda x:re.sub(r'\s+',' ',re.sub(r'[^a-z ]','',re.sub(r'[\s—-]+',' ',x.lower()))).strip()
V={};i=-1
for c,v,t in re.findall(r'(?<!\d)(\d+):(\d+) (.*?)(?=\s\d+:\d+ |\Z)',T[T.index('1:1 In the beginning'):],re.S):
    c,v=int(c),int(v)
    if c==1 and v==1:i+=1
    if i<66:V[B[i],c,v]=n(t)
assert i>=65,i
ALL=' '.join(V.values());R=re.compile(r'('+'|'.join(sorted(map(re.escape,B+['Psalm']),key=len,reverse=True))+r') (\d+)(?::(\d+)(?:[-–](\d+))?(?:, ?(\d+))?)?')
tot=bad=0
for f in sys.argv[2:] or sorted(glob.glob('*-?.txt')):
    day='';refs=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('=='):day=l.split()[1];refs=[]
        here=[]
        for b,c,a,z,x in R.findall(l):
            b='Psalms' if b=='Psalm' else b;c=int(c)
            here+=[(b,c,v) for v in (range(int(a),int(z or a)+1) if a else range(1,200))]+([(b,c,int(x))] if x else [])
        refs+=here
        for q in re.findall(r'"([^"]+)"',l):
            q=n(q)
            if q not in ALL:continue
            tot+=1;txt=' '.join(V.get(r,'') for r in refs)
            if q not in txt:
                w=[f'{b} {c}:{v}' for (b,c,v),t in V.items() if q in t][:3];bad+=1;print(f,day,'|',q[:70],'| is in',w or 'more than one verse')
print(tot,'Bible quotations,',bad,'to look at')
