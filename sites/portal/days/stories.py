# Makes stories.js, the readings of Grade 8 Great Books, Term 4: short stories chosen and shortened for readers of 13 and 14.
# python3 stories.py folder    The folder holds plain texts from Project Gutenberg, all in the public domain, named by book number:
# 513 Hawthorne, 2148 Poe, 119 and 3189 Twain, 6157 Tolstoy, 2776 and 1646 O. Henry, 13417 and 1944 Chekhov, 710 London.
# Every cut is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added.
# Quotation marks and dashes are made alike in all the books. Chekhov's own dots are shown as one sign (…), so that they are not taken for cuts.
# A few misprints in the Gutenberg files are put right: Fyokia and Fyolka (Fyokla), a lost full stop or dash, a paragraph broken in two.
import re,json,sys,os
def book(n,a,b,last=0):                                   # the paragraphs of one story, from words a to words b
    t=open(os.path.join(sys.argv[1],f'{n}.txt'),encoding='utf-8-sig').read().replace('\r','')
    i=t.rindex(a) if last else t.index(a);t=t[i:t.index(b,i+50)]
    if n in(13417,1944,710):t=re.sub(r'\s?\.(?:\s?\.){2,3}',lambda m:'.…' if len(re.sub(r'\s','',m[0]))==4 else '…',t).replace('Fyokia','Fyokla').replace('Fyolka','Fyokla').replace('T he student','The student')
    for x,y in[('him-when','him—when'),('Go-take','Go—take'),('a living What','a living. What'),('floor.. He','floor. He'),('next moment “I','next moment. “I'),('next moment "I','next moment. "I'),('already\n\nintroduced','already introduced')]:t=t.replace(x,y)
    return [re.sub(r'\s+',' ',x.replace('_','')).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]
def curl(x):
    x=re.sub(r'\s*--+\s*|-(?=")','—',x)
    x=re.sub(r'—"(?=$|\s)','—”',re.sub(r"(?<=\.)'(?=s\b)",'’',x))
    x=re.sub(r"(?<=\s)'(?=(em|tis|m|ll|peared|s'prise)\b)",'’',x)
    x=x.replace('.‘s','.’s')
    x=re.sub(r'''(^|[ (—‘'\[])"''',r'\1“',x).replace('"','”').replace("'“","'”")
    return re.sub(r"(^|[ (—“])'",r'\1‘',x).replace("'",'’')
B={'haw':book(513,'THE GREAT STONE FACE','MAIN STREET',1),'poe':book(2148,'THE PURLOINED LETTER','THE THOUSAND-AND-SECOND TALE',1),
 'jay':book(119,'Animals talk to each other','CHAPTER IV'),'agr':book(3189,'HOW I EDITED AN AGRICULTURAL PAPER','THE PETRIFIED MAN',1),
 'tol':book(6157,'A shoemaker named Simon','THREE QUESTIONS'),'mag':book(2776,'One dollar and eighty-seven cents. That was all','A COSMOPOLITE'),
 'ref':book(1646,'A RETRIEVED REFORMATION','CHERCHEZ LA FEMME',1),'van':book(13417,'VANKA ZHUKOV, a boy','AN INCIDENT'),
 'day':book(13417,'BETWEEN eight and nine','BOYS'),'stu':book(1944,'THE STUDENT','IN THE RAVINE',1),
 'kee':book(710,'THE STORY OF KEESH','THE UNEXPECTED',1),'wol':book(710,'BROWN WOLF','THE SUN-DOG TRAIL',1)}
# "= haw 1-13" starts a part with those paragraphs of a story, counted from 0. "x 7" leaves a paragraph out.
# "14 || a ~ b" cuts a piece out of paragraph 14, from words a to words b, both cut.
CUT='''= haw 1-13
= haw 14-22
16 || black and white
14 || The ocean, not to be ~ make a profit of it.
15 || It had a richly ornamented ~ beneath his eyelids.
= haw 23-35
23 || According to their idea ~ idle habit.
25 || An aid-de-camp of ~ at that period.
26 || As he approached, ~ they were assembled. || Over the general's chair, ~ won his victories. || and a volunteer company, ~ among the throng.
30 || All these comments, ~ served the more to interest our friend;
32 || for, the cloth being ~ shouts of applause, and
= haw 36-50
37 || The phrase was considered ~ other than his own.
38 || Of course, he had no ~ upon the election.
39 || All the great men ~ upon his back. || We must not forget ~ distinguished guest.
44 || The brow, with its ~ Titanic model.
= haw 51-76
51 || his wrinkles and furrows ~ tenor of a life. || Whether it were sage, ~ or their own.
53 || Some, indeed, there were ~ the truest truth.
61 || Their minds accorded ~ to be there always.
73 || and mingling its ~ constrained to pass.
74 || Pearls, pure and rich, ~ this precious draught.
= poe 2-33
x 14
2 || For myself, however, ~ something of a coincidence, when
7 || “Nothing more in ~ hope?”
8 || Oh no; ~ that nature.
= poe 34-74
x 40 41 42 46 49 51 52 53 55 59 60 61 63 64 65 66
37 || They sleep at a ~ readily made drunk. || My honor is ~ is enormous.
39 || , would render ~ equal importance with its possession
48 || Any man is a dolt ~ could not escape us.
50 || The bottoms and tops ~ same way.
62 || Had any of the ~ with the needles.
= poe 75-99
x 94 98
95 || If the guess is right, ~ all the marbles of the school. || For example, an arrant ~ guesses even, and wins. || whom his fellows ~ ‘lucky,’—
97 || This response of the ~ Campanella.
99 || This always happens ~ altogether beyond question. || All fools are poets; ~ are fools.
= poe 110-123
110 || ; and here the physical ~ self-evident
116 || the size alone formed ~ correspondence.
119 || as a lunatic or a drunkard
121 || It is all very well ~ to come down.
123 || , and I just copied ~ the words—
= jay 0-7
x 3 4 5
2 || A jay hasn't got ~ Congressman. || a jay knows when ~ maybe better. || Now, on top of all ~ human or divine.
= jay 8-13
x 10
8 || ; but his feelings got ~ in the face || and I'm damned ~ fill you,
9 || He laid into ~ and
11 || and heard him doing his devotions,
12 || and ripping and cussing
= agr 1-16
= agr 17-31
29 || Ah, heavens and earth, friend!
26 || and started out to kill ~ might as well begin. || I have crippled ~ if I want him. || , and I tell you it is lucky ~ as I went back
27 || I felt a little ~ accessory to them.
30 || Who criticize the ~ in the grave. || , yellow-colored novel ~ city-editor line || Heaven knows
= tol 0-28
x 5 13
4 || He spent the twenty kopeks ~ sheep-skin coat.
6 || I've had a drop, ~ my veins. || Drink it- ~ can do! Hard up,
28 || He was getting over his tipsiness by now, and
= tol 30-91
x 53 54 58
34 || I only hope he has not gone on the spree!
36 || Matryona noticed at once ~ thought she. And when || “He has drunk ~ home with him.”
45 || It seems to me ~ wits away. || I have no supper ~ like you.
51 || We can't feed ~ world.
56 || , you mangy dog, ~ take you
= tol 93-161
x 107 144
160 || He was dead already, ~ out of the carriage.
= tol 163-189
x 183
181 || I fed them both at my own breasts.
185 || It fell across ~ bowels out.
186 || The village folk came ~ and buried her. || So I nursed ~ and began to feed her. || And so I fed my own ~ nursed the third.
= tol 191-211
x 196 202
195 || , but she could not ~ to her breast || I placed one child ~ into her arms, and || The babes dropped ~ twisting its leg.
197 || The woman was still ~ she would die.
= mag 0-16
= mag 17-42
19 || If Jim doesn’t kill me,” ~ chorus girl.
29 || , with an air almost of idiocy
= ref 1-37
x 17
1 || When a man with as many ~ cut his hair.
9 || and a bottle of white wine— ~ given him || , who was alone behind the bar
= ref 38-66
49 || All be quite for a moment.
51 || My God!
= van 0-22
x 4 5 6 7
2 || and drunken eyes || Under his politeness ~ always revived.
3 || , and, with an aged ~ then the cook
9 || The workmen laugh at me ~ comes to hand.
11 || and if I do anything you can thrash me like Sidor's goat.
14 || Before chopping down ~ frozen Vanka.… || … Grandfather could not ~ devil!”
20 || with drunken drivers and ringing bells
= day 0-35
6 || , looking with drowsy, ~ like a starling-cote
8 || , drunken
= day 38-60
57 || , while Terenty, ~ tavern
= stu 1-21
x 7
3 || with a stupid-looking face
8 || first as a wet-nurse, ~ children's nurse, || , who had been beaten ~ deaf mute
= kee 1-23
= kee 24-66
x 45 46 47 49 50
44 || But the bear gave ~ within him.
48 || I know not,” Bawn ~ squeal and cry. || The bear grew weak, ~ from his pain.
= wol 1-76
x 6 7 8 9 10 11 12 13 14 15 16 17 18 19 35 36 37 38 39 40 41 42 59 70
28 || and made love to ~ love-making.
32 || A low growl ~ wolf-snarling before.
53 || He was gazing at ~ floundered.
56 || But he could not ~ feel uncomfortable.
58 || The pretty woman ~ of vision.
61 || , and slowly and ~ damned!”
= wol 77-156
x 83 84 92 93 94 95 96 133 138
104 || and an obstinate ~ his forehead
114 || like hell, that's all, ~ pardon || , the darn little cuss—
'''
CUT=re.sub(r'\n\d+ \|\| (?=\n)','',CUT)
S={};raw={}
W=lambda x:re.findall(r'\w+',x)
def part(n,s,a,b,out,cuts):
    r=[];at=a-1
    for i in range(a,b+1):
        if i in out:continue
        if any(not re.fullmatch('[IVX]+',B[s][q]) for q in range(at+1,i)):r.append([0,'. . .'])   # a chapter number is left out without a mark
        at=i;p=curl(B[s][i])
        for c in cuts.get(i,[]):
            c=curl(c);x,_,y=c.partition(' ~ ');x=x.strip()
            j=p.find(x);assert j>=0,(n,i,x)
            e=j+len(x)
            if y:k=p.find(y.strip(),e);assert k>=0,(n,i,y);e=k+len(y.strip())
            p=p[:j].rstrip()+' . . . '+p[e:].lstrip()
        p=re.sub(r'(?<= )\. \. \. ([,.;:?!])(?! \.)',lambda m:'. . .'+(' .' if m[1]=='.' else m[1]),p).strip()
        p=re.sub(r'(?: \. \. \.){2,}',' . . .',p);p=re.sub(r'\. \. \. ([”’])',r'. . .\1',p);p=re.sub(r'([“‘]) \. \. \.',r'\1. . .',p)
        if p[:5]=='. . .' and r and r[-1][1]=='. . .':r.pop()
        if n==9 and i==b:p+='”'                             # Dupin's speech ends here
        r.append([0,p])
    if b<len(B[s])-1 and s in('van',):r.append([0,'. . .'])
    S[n]=r;raw[n]=' '.join(W(' '.join(map(curl,B[s]))))
n=0;cur=None
for l in CUT.strip().split('\n')+['=']:
    if l[0]=='=':
        if cur:part(*cur)
        if l=='=':break
        n+=1;_,s,ab=l.split();a,b=map(int,ab.split('-'));cur=[n,s,a,b,set(),{}]
    elif l[0]=='x':cur[4]|={int(i) for i in l[2:].split()}
    else:i,*c=l.split('||');cur[5][int(i)]=[y.strip() for y in c]
for k,v in S.items():                                     # check: every piece between two marks is in the book, word for word
    for _,p in v:
        for y in p.split('. . .'):assert ' '.join(W(y)) in raw[k],(k,y[:90])
        m=re.search(r'nigg|negro|damn|\bhell\b|\bdevil|drunk|vodka|tavern|my god|\bJews|my own breast|her breast|\bcuss',p,re.I);assert not m,(k,m[0],p[max(0,m.start()-90):m.end()+50])
open('stories.js','w',encoding='utf-8').write('// Short stories by Hawthorne, Poe, Twain, Tolstoy, O. Henry, Chekhov and London, chosen and shortened. Public domain. Made by days/stories.py\nTEXTS.stories='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
print(len(S),'parts,',sum(c.values()),'words')
for k,v in S.items():print(k,c[k],'words, starts:',v[0][1][:60])
