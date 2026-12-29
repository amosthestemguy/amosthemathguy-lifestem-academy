# Makes carol.js, the whole text of A Christmas Carol (1843), from the plain text of https://www.gutenberg.org/ebooks/46
# python3 carol.py pg46.txt    The book is in the public domain. Nothing is cut: the preface and all five staves are here, in 26 parts.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
pre=t[t.index('I HAVE endeavoured'):t.index('CONTENTS')];body=t[t.rindex("STAVE I:  MARLEY'S GHOST"):t.index('*** END OF')]
def clean(x):
    x=re.sub(r'\s+',' ',x).strip();x=re.sub(r' ?-- ?','—',x)                    # the source types a dash as two hyphens
    x=x.replace('munifi—"','munifi—”');x=re.sub(r'(^|[ (—‘])"',r'\1“',x).replace('"','”')
    x=re.sub(r"(^|[ (—“])'(?!em\b|prentice|Change\b)",r'\1‘',x).replace("'",'’')   # 'em, 'prentice and 'Change take an apostrophe
    return x
B=[clean(x) for x in re.split(r'\n\s*\n',pre)+re.split(r'\n\s*\n',body) if x.strip()]
# the first words of each part (each found at the start of only one paragraph)
CUT='''I HAVE endeavoured
Once upon a time
This lunatic, in letting
Scrooge took his melancholy
“How now!” said Scrooge
“At this time of the rolling
STAVE II:
As the words were spoken
Although they had but
“My time grows short,”
STAVE III:
Holly, mistletoe, red
And perhaps it was the
“Spirit,” said Scrooge, with an interest
By this time it was getting
It was a great surprise
After tea, they had some
Much they saw, and far
STAVE IV:
They left the busy scene
He recoiled in terror
“Let me see some tenderness
“Spectre,” said Scrooge
STAVE V:
Shaving was not an easy
But he was early at the'''.split('\n')
S={};n=0
for p in B:
    if n<len(CUT) and p.startswith(CUT[n]):n+=1;S[n]=[]
    S[n].append([0,p])
assert n==len(CUT),CUT[n]
for v in S.values():                                                          # the two lines of the carol that the boy sings
    for x in v:
        if x[1].startswith('“God bless you, merry'):x[0]=1;x[1]=x[1].replace('! May','!\nMay')
W=lambda x:re.findall(r'\w+',x);a=W(pre)+W(body);b=[w for v in S.values() for x in v for w in W(x[1])]
assert a==b,next((a[i-5:i+9],b[i-5:i+9]) for i in range(len(a)) if a[i:i+1]!=b[i:i+1])   # every word of the source, in order
open('carol.js','w',encoding='utf-8').write('// A Christmas Carol, by Charles Dickens (1843), the whole text. Public domain. Made by days/carol.py\nTEXTS.carol='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(S),'parts,',len(b),'words, no word lost')
for k,v in S.items():print(k,sum(len(x[1].split()) for x in v),'words, starts:',v[0][1][:60],'... ends:',v[-1][1][-40:])
