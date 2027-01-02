# Makes crusoe.js, chosen parts of Robinson Crusoe (1719), from the plain text of https://www.gutenberg.org/ebooks/521
# python3 crusoe.py pg521.txt    The book is in the public domain. It has about 120,000 words, so this is a selection. Each part is one unbroken piece of the book: nothing is cut inside it.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
t=t[t.rindex('CHAPTER I. START IN LIFE'):t.index('*** END OF')]
clean=lambda x:re.sub(r'\s+',' ',x.replace('_','')).strip()
B='\n'.join(clean(x) for x in re.split(r'\n\s*\n',t) if x.strip())      # one paragraph on each line
# the first words | the last words (each found only once in the book)
CUT='''I was born in the | no consent to it.”
It was not till | and the mercy of.
My comrade, who had helped | out for a voyage.
It was an inexpressible | the captain have him.
To come, then, by | to my own interests.
The same day I | up in a moment.
Nothing can describe the | on such an occasion.
When I waked it | near the coast as I could.
I had the biggest | small use to me.
I had a dismal | side of the account.
Having now brought my | to leave it off.
During this time I | also after some time.
June 19.—Very ill, and | was but a dream.
I had, alas! no | made for many years.
June 28.—Having been somewhat | This was the 29th.
July 3.—I missed the | regular as I could.
Sept. 30.—I was now | memorandum of other things.
The rainy season of | out of the wreck of the ship.
It would make the reader | have had it been.
One would have thought I could | go through with it.
In the middle of this work | of thankfulness for what we have.
When I was on shore, | home along with me.
It happened one day, | least on that occasion.
In the middle of these | land upon the spot.
As long as I | of my own life.
In that very moment this poor wretch | for above twenty-five years.
After he had slumbered | very good for him.
This frequently gave me | place where I lived.
During the long time | the means of salvation.
I therefore diverted the | part in its order.
It was after this | to stay with me.
Those that were in | had done his father’s.
It was my design, | to England passage free.”
As soon as the ship | such clothes at first.
When they had all | of almost £200 sterling.'''.split('\n')
S={};end=0
for n,l in enumerate(CUT,1):
    a,b=l.split(' | ');assert B.count(a)==1==B.count(b),l
    i=B.index(a);j=B.index(b)+len(b);assert end<=i<j,l;end=j       # the parts follow the order of the book
    S[n]=[[0,x] for x in B[i:j].split('\n') if not x.startswith('CHAPTER ')]      # chapter headings are left out
W=lambda x:re.findall(r'\w+',x);raw=W(clean(re.sub(r'(?m)^CHAPTER .*$','',t)));at=0
for v in S.values():                                                     # check: every word of a part, in order, against the source
    w=[y for x in v for y in W(x[1])]
    while raw[at:at+12]!=w[:12]:at+=1
    assert raw[at:at+len(w)]==w;at+=len(w)
open('crusoe.js','w',encoding='utf-8').write('// Chosen parts of Robinson Crusoe, by Daniel Defoe (1719). Public domain. Made by days/crusoe.py\nTEXTS.crusoe='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
print(len(S),'parts,',sum(c.values()),'words, no word lost')
for k,v in S.items():print(k,c[k],'words, starts:',v[0][1][:60])
