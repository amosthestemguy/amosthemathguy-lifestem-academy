# Makes douglass.js, chosen parts of the Narrative of the Life of Frederick Douglass (1845), from the plain text of https://www.gutenberg.org/ebooks/23
# python3 douglass.py pg23.txt    The book is in the public domain. This is a selection for readers of 13 and 14.
# Every cut inside a part is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. Nothing is added or changed.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
t=t[t.rindex('CHAPTER I\n'):t.index('*** END OF')]
clean=lambda x:re.sub(r'\s+',' ',re.sub(r'\[\d\]','',x.replace('_',''))).strip()
B=[clean(x).replace('. . . . . .','. . .') for x in re.split(r'\n\s*\n',t) if x.strip()]
# = starts a part. Each line is one paragraph, found by its first words. "a ~ b" keeps only that piece, from words a to words b.
# After ||, "a ~ b" is a piece to cut out of the paragraph, from words a to words b, both cut. "..." alone: paragraphs are left out.
CUT='''=
I was born in Tuckahoe
My mother was named
My father was a white man. || The opinion was also ~ withheld from me.
I never saw my mother,
=
Here, too, the slaves || Children from seven to ~ seasons of the year.
There were no beds
...
The home plantation of Colonel
The slaves selected to go
“I am going away
This they would sing,
I did not, when a slave,
I have often been utterly
=
This establishment was under || I have seen Colonel Lloyd make old ~ ridges upon his back.
To describe the wealth
The colonel, after ascertaining
It is partly in consequence || Moreover, slaves are like ~ a disgrace indeed!
=
As to my own treatment
I was seldom whipped
We were not regularly
I was probably between
The pride of appearance
The ties that ordinarily
We sailed out of
In the afternoon of that
We arrived at Baltimore
Mr. and Mrs. Auld were
I look upon my departure
I may be deemed
=
My new mistress proved
But, alas! this kind
Very soon after I went to live with || nigger ~ nigger || nigger ~ nigger || nigger ~ nigger || nigger ~ nigger
=
I lived in Master Hugh’s
My mistress was, as I
From this time I was
The plan which I adopted,
=
I was now about twelve
In the same book,
I often found myself || I often found ~ have been killed.
=
The idea as to how
=
In a very short time after
We were all ranked
After the valuation, then
I suffered more anxiety || a man who, but ~ nose and ears || After he had committed ~ came into his possession.
Thanks to a kind
Very soon after my return
“Gone, gone, sold
The hearth is desolate.
=
My master and myself had || during which time he ~ no good purpose. || All of this added ~ -breaker.”
...
I lived with Mr. Covey one || During the first six ~ excuse for whipping me.
Covey would be out
...
If at any one time
Sunday was my only || I was sometimes prompted ~ hope and fear.
Our house stood within
“You are loosed from
Thus I used to think,
=
I have already intimated
Mr. Covey was at the house, || He then gave me a savage ~ let him do his worst. In a short time after receiving this blow, my head grew better. Mr. Covey had now left me to my fate. || I was exceedingly feeble; ~ been subjected. || The blood was yet oozing ~ three quarters of an hour, || I then presented an ~ barely escaped them. || causing the blood to run where ~ my fingers.
This battle with Mr. Covey
From this time I was never
=
Henry and John were
I held my Sabbath
=
I was now getting, as
...
Things went on without
I have been frequently asked
Thank Heaven, I remained
Very soon after I went to Mr.
...
Upon receiving this certificate,
It was good indeed
=
We now began to feel
...
In the afternoon of the day when
...
I found employment, the third
...
I had not long been
=
I find, since reading || He who sells my sister, ~ advocate of purity. || , and leaves them to ~ wholesale pollution || and the adulterer against adultery ~ and the adulterer against adultery
...
The Christianity of America is || Ye compass sea and ~ than yourselves.— || —Woe unto you, scribes and Pharisees, hypocrites! for ye are like ~ hypocrisy and iniquity.
Dark and terrible as
Such is, very briefly,
...
Sincerely and earnestly
FREDERICK DOUGLASS.
LYNN, Mass.,'''.split('\n')
S={};n=0;at=-1;gap=1
for l in CUT:
    if l=='=':n+=1;S[n]=[];gap=1;continue
    if l=='...':S[n].append([0,'. . .']);gap=1;continue
    a,*cuts=l.split(' || ');k=[i for i,p in enumerate(B) if p.startswith(a) and i>at]
    assert k and (gap or k[0]==at+1),('paragraphs are left out with no mark',l)
    gap=0
    at=k[0];p=B[at]
    for c in cuts:
        x,y=c.split(' ~ ');i=p.index(x);j=i+len(x) if x==y else p.index(y,i)+len(y)
        p=p[:i].rstrip()+' . . . '+p[j:].lstrip()
    p=re.sub(r'(?<= )\. \. \. ([,.;:])(?! \.)',lambda m:'. . .'+(' .' if m[1]=='.' else m[1]),p).strip();p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
    S[n].append([1 if p.startswith(('“I am going','“Gone, gone')) else 0,p])
S[2]=[x if not x[0] else [1,'“I am going away to the Great House Farm!\nO, yea! O, yea! O!”'] for x in S[2]]
for v in S.values():
    for x in v:
        if x[1].startswith('“Gone'):x[1]=re.sub(r' (?=(To the|Where|Poison|Through|Gone, gone, sold and gone To|From Virginia|Woe is)\b)',r'\n',x[1])
W=lambda x:re.findall(r'\w+',x);raw=' '.join(W(' '.join(B)))              # check: every piece between two marks is in the book, word for word
for k,v in S.items():
    for x in v:
        for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:80])
for k,v in S.items():
    for x in v:
        m=re.search(r'nigger|damned|prostitut|adulter|\bbreeder',x[1]);assert not m,(k,x[1][m.start()-80:m.end()+40])
open('douglass.js','w',encoding='utf-8').write('// Chosen parts of the Narrative of the Life of Frederick Douglass (1845). Public domain. Made by days/douglass.py\nTEXTS.douglass='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
print(len(S),'parts,',sum(c.values()),'words')
for k,v in S.items():print(k,c[k],'words, starts:',v[0][1][:60])
