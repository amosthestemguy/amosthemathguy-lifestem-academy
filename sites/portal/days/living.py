# Makes living.js, the readings of lit12-5, the last term of the eight years: a story, eleven poems, one book in parts, and five short works on words, books and hope.
#   79990 Leo Tolstoy (died 1910), The Death of Ivan Ilyitch, 1886, translated by Constance Garnett (died 1946), John Lane, 1915
#   22403 Gerard Manley Hopkins (died 1889), Poems, edited by Robert Bridges (died 1930), Humphrey Milford, 1918. This web copy leaves out most of the poet's stress marks.
#   130 G. K. Chesterton (died 1936), Orthodoxy, 1908   |   829 Jonathan Swift (died 1745), Gulliver's Travels, 1726, part 3, chapter 5
#   9393 George MacDonald (died 1905), A Dish of Orts, 1893   |   23245 Toru Dutt (died 1877), Ancient Ballads and Legends of Hindustan, 1882
#   22189 Lilias Trotter (died 1928), Parables of the Cross   |   spurgeon542 Charles Haddon Spurgeon (died 1892), sermon 542, Paul: his Cloak and his Books, November 29, 1863 (the web copy at romans45.org)       The numbers are Project Gutenberg book numbers.
# python3 living.py <folder with those .txt files> [-p to print the parts]      This is a selection for readers of 17 and 18.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except the slips of the web copies in SLIP below.
# Changed without a mark: headings and the underscores for italics are taken out; Orthodoxy's words in capitals (the web copy's sign for italics) are put in small letters; in Hopkins the lines that the old page had to break are joined again, and the upright bars in the middle of his longest lines are left out. Added: the labels in bold.
# Left out on purpose. Ivan Ilyitch: his sins as a student and a young man, a hint about the son's private life, the state of the dead body, the care of the sick man's body, details of the three days of screaming and of the drugs, wishes that he were dead, women's bodies, and an old card game played for money. Orthodoxy: jokes about mental illness, about people's deaths by their own hand, and slighting words about other peoples and faiths. Swift: filthy jokes. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
B={}
for k in '79990 130 829 9393 22189 spurgeon542'.split():B[k]=[flat(x) for x in re.split(r'\n\s*\n',body(k)) if x.strip()]
SLIP={'130':[('leads to the throne or the mystic','leads to the throne of the mystic')],'spurgeon542':[('unlawful for a men to utter','unlawful for a man to utter')]}
for k in SLIP:
    for a,b in SLIP[k]:
        assert any(a in x for x in B[k]),a
        B[k]=[x.replace(a,b) for x in B[k]]
CAPS=set('THAT MAY WILFUL ENCORE THEIR NOT DOING SOMETHING ME WRONG MARK ANYTHING BEFORE IMPATIENT DANGER MAKE THEIRS QUA'.split())
B['130']=[re.sub(r'\b[A-Z]{2,}\b',lambda m:m[0].lower() if m[0] in CAPS else m[0],re.sub(r' ?-- ?','--',x)) for x in B['130']]
# the poems: first words of the first line, last words of the last line, and the ends of lines that the old page could not fit in
def poem(book,a,z,join=()):
    t=body(book);i=t.index('\n'+a) if '\n'+a in t else t.index(a);j=t.index(z,i)+len(z);out=[]
    for s in [re.sub(r'\n( *)(?=(?:'+'|'.join(map(re.escape,join))+r')(?:\n|$))',' ',x) if join else x for x in re.split(r'\n\s*\n',t[i:j].strip('\n'))]:
        out.append('\n'.join(re.sub(r'(?<=hardy-) (?=hand)|(?<=Fal)- (?=con)','',flat(l.replace('indig | nation','indignation').replace('|',' '))) for l in s.split('\n')))
    return out
H='22403'
B['spring']=poem(H,'NOTHING is so beautiful','worthy the\n     winning.',['winning.'])
B['king']=poem(H,'As kingfishers catch','features of men\'s faces.')
B['burn']=poem(H,'THIS darksome burn','the wilderness yet.')
B['wind']=poem(H,'I CAUGHT this morning','gash gold-vermillion.',['con, in his riding','striding','the hurl and gliding','thing!','billion','sillion'])
B['harvest']=poem(H,'SUMMER ends now','under his feet.',['stooks rise','behaviour','Saviour;','shoulder','beholder','under his feet.'])
B['fall']=poem(H,'MARGARET, are you','you mourn for.')
B['lantern']=poem(H,'SOMETIMES a lantern','last friend.',['follows kind,'])
B['heart']=poem(H,'MY own heart let me','a lovely mile.')
B['just']=poem(H,'THOU art indeed just','my roots rain.')
B['felix']=poem(H,'FELIX RANDAL the farrier','battering\n     sandal!',['handsome','offended!','sandal!'])
B['fire']=poem(H,'CLOUD-PUFFBALL','Is immortal diamond.',['chevy on an air-','they glitter in marches.','arches,','earth bare','starches','rection,','diamond,'])
B['burn']=[x.replace('faawn-froth','fawn-froth') for x in B['burn']]
B['tree']=poem('23245','    Broad daylight, with a sense','close-prest, my hand.')
B['casuarina']=poem('23245','    Like a huge Python','from Oblivion\'s curse.')
POEMS=set(B)-{'79990','130','829','9393','22189','spurgeon542'}
for k in POEMS:B[k]=[re.sub(r'^([A-Z])([A-Z]+)\b(?=[ ,])',lambda m:m[1]+m[2].lower(),x) if i==0 else x for i,x in enumerate(B[k])]
B['felix']=[x.replace('Felix RANDAL','Felix Randal') for x in B['felix']]
B['wind']=[x.replace('I CAUGHT','I caught') for x in B['wind']]
B['79990']=[x.replace('INSIDE the great','Inside the great') for x in B['79990']]
B['fire']=[x.replace('CLOUD-PUFFBALL','Cloud-puffball') for x in B['fire']]
def clean(k,p):
    p=re.sub(r'\[Footnote:.*?\]','',p).replace('_','').replace('--','—').replace('`','‘')
    p=re.sub(r"(?<=[\s(—“])'(?=[A-Z][^']{2,60}')",'‘',p) if k!='130' else p.replace("Hanwell' written",'Hanwell’ written')
    p=re.sub(r'(^|[\s(—“‘])"',r'\1“',p).replace('"','”')
    return re.sub(r'\.\.\.\.?','. . .',p.replace("'",'’')) if k!='79990' else re.sub(r'(?<=[\w,?!’]) ?\.\.\.\.?','…',p)
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. "130:93-94" takes paragraphs. After ||, "a ~ b" is a piece to cut out, both ends cut; ^ is the start and $ the end of a paragraph. "@Label" after the numbers gives a label. "+" at the start of a line: joined to the paragraph before.
HEAD=re.compile(r' ?[IVX]+$')
def main():
    S={};N=[];n=0;last=None;PIECE=[]
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);continue
        join=l[0]=='+';l=l.lstrip('+');r,*cuts=l.split(' || ');lab=None;used=set()
        if '@' in r:r,lab=r.split(' @')
        k,_,r=r.partition(':')
        a,z=map(int,(r.split('-')*2)[:2]) if r else (0,len(B[k])-1)
        if S[n] and last and last[0]==k:assert a>last[1],l
        gap=S[n] and last and not join and k not in POEMS and last[0]==k and any(not HEAD.match(B[k][i]) for i in range(last[1]+1,a))
        if gap:S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            p=clean(k,B[k][i]);v=int(k in POEMS)
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                if x=='^':x=p[:9]
                if y=='$':
                    if x not in p:continue
                    y=p[-9:]
                if x not in p:continue
                j=p.index(x);q=len(p)-len(y) if c.endswith(' $') else p.find(y,j)
                if q<0:continue
                used.add(c);q+=len(y);p=p[:j].rstrip()+' . . . '+p[q:].lstrip()
            if not v:p=flat(p)
            if p.endswith(' . . .') and re.search('[”’]$',clean(k,B[k][i])):
                if p.count('“')>p.count('”'):p+='”'
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'^\. \. \.(?: \. \. \.)+','. . .',p)
            p=re.sub(r'\. \. \. ([”?!)])',r'. . .\1',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p).strip()
            p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'(?<= )\. \. \.;','. . .',p);p=re.sub(r'; \. \. \. ([A-Z])',r' . . . \1',p)
            PIECE.append((n,p))
            if join and S[n]:S[n][-1][1]+=' '+p;continue
            S[n].append([v,p]+([lab] if lab and i==a else []))
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:14],c)
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join([' '.join(W(' '.join(clean(k,p) for p in v))) for k,v in B.items()])
    for k,p in PIECE:
        for q in p.split('. . .'):
            if W(q) and ' '.join(W(q)) not in raw:print('NOT IN THE BOOK',k,q[:90])
        if p.count('“')!=p.count('”') or re.search(r'\w \. \. \.[a-z]',p):print('LOOK AT QUOTES',k,p[:70])
    for i,k in enumerate(S,1):print('# part %d %s | %d words'%(i,N[i-1],sum(len(p[1].split()) for p in S[k])))
    LOOK=re.compile(r'\b(corpse|scream\w*|opium|morphia|morphine|suicid\w*|throat|poker|stakes|bosom|naked|bare|lunatic\w*|mad\w*|insan\w*|negro\w*|savage\w*|Buddh\w*|Jew\w*|damn\w*|wish\w* \w+ (?:were )?dead|sensual\w*)\b',re.I)
    for k in S:
        h={m[0].lower() for p in S[k] for m in LOOK.finditer(p[1])}
        if h:print('LOOK',k,sorted(h))
    if '-p' in sys.argv:
        pick=[int(x) for x in sys.argv[sys.argv.index('-p')+1:]] or list(S)
        for k in pick:
            print('\n=====',k,N[k-1])
            for p in S[k]:print(('[%s] '%p[2] if len(p)>2 else '')+p[1]+'\n')
    here=os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here,'living.js'),'w',encoding='utf-8').write('// Chosen parts of Tolstoy, Hopkins, Chesterton, Swift, MacDonald, Spurgeon and Toru Dutt, in public domain texts. Made by days/living.py\nTEXTS.living='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
'''CUTS
= Ivan Ilyitch, chapter 1: the news
79990:29 || Fyodor Vassilievitch hotly ~ but from the first
79990:30-47
79990:49
79990:51 || Downstairs in the entry ~ did not know.
79990:53
79990:60 || Sitting down on ~ green leaves. || Seating herself on ~ furniture and things),
79990:61-63 || and noticing that ~ and said:
79990:65-66
79990:70 || He saw again ~ awful suffering and death.
79990:73 || Pyotr Ivanovitch sighed, and waited ~ ‘Indeed it is,’ and again || Then she sighed ~ $
79990:75-76
79990:78-80
= Chapter 2: the most ordinary life
79990:82
79990:83 || , whose career in ~ $
79990:84 || The eldest son’s career ~ recollecting his existence. || His sister had ~ father-in-law. || He was not so frigid ~ the youngest. || He had been educated ~ fifth class. || All the enthusiasms ~ $
79990:86 || ordered his clothes at Sharmer’s, || , said good-bye ~ $
79990:90 || As an examining magistrate, ~ few in number. || In the work itself ~ $
79990:92-95 || when he was an assistant secretary ~ In this spirit he || To say that Ivan ~ approved of the match.
79990:97 || , it seemed to Ivan Ilyitch, ~ as he expressed it, || She began without ~ $
79990:98 || At first Ivan Ilyitch ~ protecting himself.
79990:100-103
79990:104 || They moved, money ~ were larger.
79990:105 || For every mischance ~ every instant. || There remained only ~ from one another. || This aloofness might ~ home life.
= Chapter 3: a promotion, a house and a fall
79990:109 || Even his father ~ $
79990:112
79990:114-115 || He was ready now ~ his value. || At Kursk there got ~ $
79990:119
79990:124 || Ivan Ilyitch started off; ~ all the time. || Spacious, lofty ~ for them. || , by preference ~ all ready. || Looking at the drawing-room, ~ their places. || He was particularly ~ surprise them. || During sittings ~ or fluted.
79990:125-126
79990:128 || Ivan Ilyitch, after ~ But, on the whole, || People with petitions, ~ and preliminary. || A man would come, ~ $
79990:131 || Young men began ~ theatricals.
= Chapter 4: the doctor
79990:133
79990:134 || Scenes became ~ $
79990:136
79990:137 || And this question ~ altered. || From the doctor’s point ~ intestinal appendix.
79990:138-144
79990:149 || That month he called ~ kept dwindling. || Those of his own ~ $
79990:155 || At one time it ~ $
79990:156-159 || ; they shuffled ~ And suddenly || , and pushes the cards ~ about it, while
= Chapter 5: “It’s not a question of the kidney”
79990:161-168 || Then he bared his arm ~ sleeve down again,
79990:175-187
79990:190-192
= Chapter 6: Caius is mortal
79990:194-206
= Chapter 7: Gerasim
79990:208
79990:212 || At first the sight ~ $
79990:215 @Gerasim, the young peasant who waited at table, has come in to clean the room.
79990:216-219
79990:222 || when the latter ~ clean,
79990:223 || ; as lightly as ~ and
79990:224-226
79990:230-242 || (somewhat as they ~ unpleasant)
= Chapter 8: the evening of the theatre
79990:290 || ; they gave him ~ oblivion
79990:291 || , dressed as though ~ on her face
79990:292 || , and that it was ~ alone
79990:293-294
79990:295 || , her fresh young ~ him suffer so
79990:297 || , in gloves, ~ meaning of
79990:298-299
79990:303-307
= Chapter 9: “As you used to live before?”
79990:314 || And he is lying ~ $
79990:315-318
79990:319
79990:322-330
79990:331 || as gratuitous ~ sensuality, the hypocrisy!
79990:333-335
= Chapters 10 and 11: “What if my whole life has been wrong?”
79990:341 || If Ivan Ilyitch thought ~ playthings. || The button on ~ mamma bought us the tarts.’
79990:342
79990:344-345
79990:347-349
79990:352-354
79990:356-368 || , and with that hatred agonising physical sufferings, ~ $
= Chapter 12: light
79990:373 || He struggled as the man ~ save himself.
79990:374-377 || The dying man was ~ his arms.
79990:378-387
79990:388 || There was a rattle ~ $
79990:389-392
= Hopkins: Spring, Kingfishers, Inversnaid
spring @Spring
king @As kingfishers catch fire
burn @Inversnaid
= Hopkins: The Windhover, Hurrahing in Harvest, Spring and Fall
wind @The Windhover: To Christ our Lord
harvest @Hurrahing in Harvest
fall @Spring and Fall: to a young child
= Hopkins: three poems for dark days
lantern @The Lantern out of Doors
heart @My own heart
just @Thou art indeed just, Lord
= Hopkins: Felix Randal, and the comfort of the Resurrection
felix @Felix Randal
fire @That Nature is a Heraclitean Fire and of the comfort of the Resurrection
= Orthodoxy, chapter 1: the man in the yacht
130:13 || There will probably ~ take him for. || What could be better ~ landing there? || This at least seems ~ this book.
130:15 || I do not see ~ $
130:16
130:18 || I have been forced ~ $
= Chapter 2: in what is a man to believe?
130:20 || And I remember that as I ~ written “Hanwell.” || Shall I tell you where ~ debtors who won’t pay. || Believing utterly in ~ on that omnibus.
130:28 || Nevertheless he is ~ single argument. || Or suppose it were ~ $
130:38 || This chapter is purely ~ what drives men mad, || By the end of this ~ keeps men sane. || Buddhism is ~ breaks out.
= Chapter 3: humility in the wrong place
130:42 || Mr. Blatchford is not ~ $ || (as Christianity ~ Reformation)
130:43-44
130:48 || Just as one generation ~ into the sea, so || They are both movements ~ ape?
= Chapter 4: votes for the dead, and fairy tales
130:72 || The man who quotes some ~ a mob. || It is quite easy ~ who is mad. || Those who urge ~ or fable.
130:75 || Compared with them ~ abnormally wrong. || This was at one ~ $
130:76 || For the rebel ~ Jacobite.
130:82 || But though (like ~ in Latin. || This is the next ~ cannot be described.
130:83 || But when these ~ $
130:88 || The frame was ~ $
= Chapter 4: “Do it again”
130:93 || He gets into an omnibus ~ of death. || If the human being ~ $
130:94
= Chapter 5: loving a place before it is great
130:104 || The only thing which might ~ left. || For there might, ~ $
130:105 || To put shortly ~ essential matter,
130:106 || The reader may, ~ approval.
130:107 || : in that case ~ Chelsea
130:113 || Women who are utter ~ his value.
= Chapters 5 and 6: a spike, a key and a lock
130:128 || Instinct after ~ $
130:131 || Life is not an ~ in wait. || Having noted ~ the brain.
130:133 || It will admit ~ two hearts.
130:134 || I have alluded ~ creed cannot be believed in our age. || If snowflakes ~ faith.
= Chapter 6: any stick was good enough
130:136 || There is, therefore, ~ alienated me from it. || I did, indeed, ~ of them now.
130:138 || ; for I thought ~ Cathedral. || One great agnostic ~ impossible to be free. || If it falsified ~ $
130:142 || The great sceptics ~ decidedly men. || The very people ~ mean?
130:144 || Again Christianity had ~ too little. || Or, again, certain phrases ~ went to it. || In the same ~ $
130:146 || , while negroes ~ blonde || I tested this ~ $
= Chapter 6: courage, pride and charity
130:150 || Let us follow ~ suicide; and
130:153 || Man was a statue ~ peacock plumage. || When one came ~ at himself. || let him call himself ~ Calvinistic); but
130:154 || A sensible pagan would say ~ fascination of the charitable.
= Chapters 6 and 7: the horses and the white post
130:162 || She left on one hand ~ pit of predestination. || To have fallen into any of those ~ $
130:189 || It is the custom ~ $
130:191
= Chapter 8: the man at the cross-roads
130:224 || There is a great deal ~ Catholic churches.
130:225 || When somebody discovered ~ inclined. || It is a large matter ~ to be profligates.” || If a man is to be saved ~ $
130:227 || Lastly, this truth ~ before I end. || Christianity is the only religion ~ as a king. || In this indeed I ~ $
= Chapter 9: my father’s garden
130:234 || The secularist is not ~ his evidences against it.
130:249-251 || And if this was true ~ $ || It not only certainly ~ priests were shaven. || I give one instance ~ $
130:252 || Theosophists for instance ~ despise the beggar. || Men of science ~ spiritual tedium. || Orthodoxy makes us ~ for pagan freedom.
130:253
= Chapter 9: the gigantic secret
130:254 || In Sir Oliver Lodge’s ~ $
130:256-257
= Swift: the writing engine of Lagado
829:371-373 @From Gulliver’s Travels, part 3, chapter 5
829:376
829:384-385
829:387-389
829:392 || And this invention ~ common people.
= MacDonald: the maker and the made
9393:31 @From “The Imagination: Its Functions and Its Culture”, 1867 || The word itself means ~ its exercise creation. || It is better to keep ~ it was fashioned.
9393:32
= MacDonald: roses, not boiled
9393:712-713 @From “The Fantastic Imagination”
9393:719 || Does any aspect ~ $
9393:720-721 || One difference between ~ $
9393:722-725
= MacDonald: a book worth reading
9393:126 @From “The Imagination”. “He” is a wise parent or teacher.
= Spurgeon: “Bring the books”
spurgeon542:1 || our very ultra Calvinistic
spurgeon542:3-4
= Toru Dutt: two poems
tree @The Tree of Life
casuarina @Our Casuarina Tree
= Lilias Trotter: the buttercup and the diamond
22189:52-53 @From Parables of the Cross || There is a tendency ~ needs around. || The unearthly ~ $
22189:60-61 @A few pages later
'''
if __name__=='__main__':main()
