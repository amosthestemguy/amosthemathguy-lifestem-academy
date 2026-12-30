# Makes rome.js, chosen parts of Virgil, Plutarch, Epictetus and the Gospel of John, from the plain texts of Project Gutenberg:
#   22456 The Aeneid, translated into English prose by J. W. Mackail (1885)            674 Plutarch's Lives, the Dryden translation, corrected by A. H. Clough (1859)
#   10661 A Selection from the Discourses of Epictetus with the Encheiridion, translated by George Long (1877)            10 The King James Bible
# python3 rome.py FOLDER    where FOLDER holds 22456.txt, 674.txt, 10661.txt and 10.txt. All four are in the public domain in the United States.
# This is a selection for readers of 14 and 15, word for word. " . . . " marks words left out, and a line with only ". . ." marks whole paragraphs left out.
# Left out on purpose: the hunt and the cave and the way Dido and the queen of Latium died (Aeneid 4 and 12), sensual lines, the worst wounds, and Epictetus on leaving life by choice, on being struck, and on giving in to a harsh father.
# Taken out or changed without a mark: page numbers, footnotes, Greek words in brackets, capital headings in Epictetus, a few printer's slips (listed in FIX), and the dots with which Mackail shows
# the lines that Virgil left unfinished. Long paragraphs are divided at the end of a sentence. Quotation marks are curly. No word is added.
import re,json,sys,os
SRC={'m':'22456','p':'674','e':'10661'}
# "= title" starts a part. "m:18-19" is paragraphs 18 to 19 of Mackail (p Plutarch, e Epictetus). "j John 1:1-18" is the Bible. After ||, "a ~ b" is cut out, from words a to words b.
# After ++, only the pieces "a ~ b" are kept, and dots stand for the rest.
CUT=r'''= The storm (Aeneid, Book 1)
m:18-19
m:21 || , the hated race ~ ravished Ganymede; fired with this also
m:24 || They with mighty moan ~ at command.
m:27 || Ah, son of Tydeus, ~ brave bodies of men.
m:29 || Juno's guile ~ speaks thus:
m:31 || Cymothoë and Triton ~ along the water.
m:32 || There lies a spot ~ crooked bite. || At once Achates ~ had rescued.
m:34
m:35 ++ Such words he utters, ~ deep in his breast.
= The bees and the queen (Aeneid, Book 1)
m:43 ++ Punic is the realm ~ Tyrian town. ++ They came at last ~ would encircle.
m:49 || pastoral huts once of old, marvels at
m:50 || wherein first the Phoenicians, ~ grating hinges.
m:51 ++ So speaks he, ~ river of tears. ++ Thrice had Achilles ~ unarmed hands.
m:52 || Even as on Eurotas' ~ such was Dido, so || Dizzy with the shock ~ towards the temple.
m:54 || There is a place Greeks ~ trackless reefs. || In Sicilian territory ~ briefly speaks:
m:55 || Whether your choice ~ supply your need.
m:57 || as when ivory ~ laid in gold.
m:58 || With these words he ~ Cloanthus.
m:60 || And well I remember ~ Teucrian stem.
m:65 ++ Soon as the noise of banquet ~ expel the night. ++ 'Nay, come,' ~ earth and sea.'
= The wooden horse (Aeneid, Book 2)
m:68
m:70 || , and fill the vast ~ armed soldiery
m:71 || Here the Dolopian ~ meet in battle.
m:72
m:73 || Know now the treachery ~ learn all.
m:79
m:80 || (I shudder as I recall) || And first the serpents ~ wounded from the altar. || But the two snakes ~ of her shield. || Even then Cassandra ~ by the Trojans.
m:81 || Thessander and ~ of the treachery.
m:82 || ; torn by the chariot, ~ ancestral walls || What indignity ~ these wounds?
= The father on his shoulders (Aeneid, Book 2)
m:86 || Then, like wolves ~ Night's sheltering shadow flutters dark around us. || ; corpses lie ~ of the gods
m:92-93
m:94 || flies wounded down ~ with his spear. || , and shed his life in a pool of blood || Thereat Pyrrhus ~ to the hilt in his side. || The great corpse ~ without a name.
m:95 ++ But then an awful terror ~ my loved father ++ there rose Creüsa ~ little Iülus' peril.
m:100 || I descend, ~ retire.
m:101
m:102 || Thus, oh thus ~ scathe of flame.
m:104-107 || and fitting my left arm into the clasps of the shield, || You of my household, ~ diverse quarters. || and spread over my neck ~ for covering,
m:108 ++ And now I was nearing ~ outwearied? I know not; ++ here at last, ~ husband's company. ++ I regain the city, ~ on its perils. ++ Yes, and I dared ~ to fluttering sleep. || Never will I look ~ in these her borders.
m:109
= A city stops growing (Aeneid, Book 4)
m:147 || But rather, I pray, ~ thy laws.
m:148 || On this side are ~ menaces? || Do thou only, ~ unvoyageable.
m:149 || First they visit ~ silent and alive. || Thereafter, when all are gone ~ may not utter.
m:156 || Her, one saith, ~ of the house-roof, and || on him beautiful ~ passionate dishonour.
m:160
m:161 || And first he laces ~ to the water. || his sword twinkled ~ thin gold.
m:162
= “Not of my will” (Aeneid, Book 4)
m:164 || Our love holds ~ for Dido's portion? || , since naught ~ rites preparing || How leavest thou me ~ lead me to captivity? || At least if before ~ utterly.
m:165-166 || I never hoped to slip ~ into alliance.
m:168 || Hath our weeping ~ on his lover? || Alas, the fire ~ me on. || In murky fires ~ in every region.
m:170 || Again, she must ~ death in vain.
m:172
m:179 || She, fixed on death, ~ surge of wrath. || Woman is ever ~ changing thing.
m:180
m:181 || Thrice and four times ~ yellow hair: || Could I not have riven ~ gods of dying Elissa, || , distressed in war ~ waste of sand || and my blood with it || Arise out of our dust, ~ firebrand and steel.
= The golden bough (Aeneid, Book 6)
m:216
m:221-222 || while thou in thy need, ~ foreign marriage-chamber. || So soon as the spasm ~ silence, || If Orpheus could ~ Alcides?
m:223-224 || Some few of gods' ~ round. || Yet if thy soul ~ mad task, || But to him only ~ even such ore again. || First lay him ~ this first thine expiation;
m:225 ++ Aeneas goes forth, ~ faithful Achates ++ So all surrounded him ~ foremost. ++ Aeneas likewise is first ~ depth of woodland! ++ Scarcely had he said ~ under his eyes. ++ then, when they came to Avernus' ~ flicker of gold. ++ Immediately Aeneas ~ Sibyl's roof.
= The river and the queen (Aeneid, Book 6)
m:228-229
m:231-232
m:234
m:235 || By the rough seas ~ master it. || , if in any wise ~ Stygian pool,
m:236
m:239 ++ Dido the Phoenician ~ Dido the Phoenician ++ wandered in the vast ~ lovingly and sweet:
m:240-241 || , and the sword sealed thy doom
= A son finds his father (Aeneid, Book 6)
m:247 ++ Aeneas looks swiftly back, ~ rolling rocks. ++ Aeneas stopped ~ upsurging wail?' ++ no pure foot ~ guilty courts ++ Here are they who hated ~ multitude of all ++ Phlegyas in his misery ~ at a price ++ Not had I an hundred ~ their punishments.'
m:249 || with them is the Thracian ~ ivory rod. || Here is Teucer's ~ low under earth. || To their encircling ~ upward gaze:
m:252-255 || Around it flitted ~ humming.
m:256 ++ All these before thee, ~ again into the body.'
= The Romans who are not yet born (Aeneid, Book 6)
m:257
m:258 ++ Now come, the glory ~ thy destinies. ++ behold this people, ~ cope of heaven. ++ Here is he, he of whose ~ once were Saturn's realm ++ And do we yet hesitate ~ Ausonian land? ++ Wilt thou see also ~ Brutus the Avenger ++ He shall first receive ~ honour shall prevail. ++ Nay, O my children, ~ O blood of mine. ++ Fabricius potent in poverty ~ Fabricius potent in poverty ++ Others shall beat ~ haughty down.'
m:259-262 || Too mighty, lords ~ abiding. || Neither shall ~ foaming horse.
m:263-264
= Pallas (Aeneid, Books 8, 10, and 11)
m:343 ++ Mine own Pallas ~ look up to thee.
m:345 ++ Then Evander, ~ speaks thus:
m:346 ++ But you, O heavenly powers, ~ to endure.
m:347 ++ And now the cavalry ~ darkness away. ++ Fearful mothers ~ gleaming in brass.
m:408 ++ When he saw his ~ here to see.' ++ But then as they withdrew, ~ away with menaces.' ++ When Pallas deemed ~ overmatched strength ++ But Pallas hurls ~ hollow scabbard. ++ At this Turnus long ~ on Pallas ++ He falls heavily ~ hostile soil. ++ And with these words, ~ heavy sword-belt ++ Now Turnus exults ~ rejoices at his prize. ++ Ah spirit of man, ~ takes thee away
m:422-423 ++ So speaks he weeping, ~ out for burial ++ Around is the whole ~ after their fashion. ++ 'Did Fortune in her ~ obstinate in battle. ++ Ah me, what a shield ~ to thee!'
m:424 ++ Then Aeneas bore forth ~ delicate gold. ++ When the whole long ~ towards his camp.
= Under equal law (Aeneid, Book 12)
m:454 || As the lion ~ even so
m:455-456 || I might not ally ~ unrighteous arms.
m:457-458 || The goddess his mother ~ phantom's hiding.
m:463 || On this side all ~ against them.
m:467 ++ Meanwhile the kings go forth; ~ broad-headed spears. ++ Then Aeneas the good, ~ invocation:
m:468
m:469-470 || shall never burgeon ~ Latin fathers' bearing.
m:472
m:473 ++ Tolumnius the augur ~ lost king.' ++ He spoke, and darting ~ the air. ++ They pull the altars ~ broken treaty.
m:474 ++ But good Aeneas, ~ Aeneas' wound. ++ Turnus, when he saw ~ handles the reins.
m:475 ++ set down Aeneas ~ long spear. ++ And now Iapix ~ Iapix ++ he, to lengthen ~ art unrenowned. ++ With that water ~ as of old. ++ he clasps Ascanius ~ uncle Hector.'
= The two scales (Aeneid, Book 12)
m:476 ++ Himself he deigns not ~ alone calls him to conflict.
m:477 ++ What god may now ~ vast a shock? ++ Menoetes the Arcadian, ~ land he tilled.
m:478 ++ Standing on the high ~ treaty in fire.'
m:481 || Hapless Ufens ~ Teucrian hands. || Shall my hand ~ Drances' jeers? || Is Death all so bitter?
m:482 ++ 'Now, O my sister, ~ stern fortune call. ++ leaves his sorrowing sister ~ sorrowing sister ++ and beckons with his ~ left him room.
m:483 || Now indeed ~ their shoulders. || And as in broad Sila ~ fills the sky. || So in distracted ~ hem him in.
m:485-488 || With what device ~ sweet lips. || I counselled Juturna, ~ in loathing.
= The belt (Aeneid, Book 12)
m:491 || rising higher and quickening his speed || Never with such a roar ~ sevenfold shield. || Right through the thigh ~ hurtling on;
m:492 || , he fiercely plunges the steel full in his breast
= The marks of the soul (Plutarch, Alexander)
p:1917
p:1925-1926 ++ Philonicus the Thessalian ~ Philip's attendants. ++ Alexander, who stood by, ~ price of the horse." ++ he immediately ran ~ motion of his own shadow ++ then letting him ~ spurring him. ++ Philip and his friends ~ little for thee." ++ considering him to be ~ to anything
= What shall we do then? (Plutarch, Pyrrhus)
p:1193
p:1199 || At supper, amongst ~ war with us." || , and entrusted the prisoners to him alone, ~ stayed behind.
p:1200 ++ After this, Fabricius ~ do it by force." ++ he punished the physician, ~ Samnites ++ and, it is said, Pyrrhus ~ commanders
= Aristides the Just (Plutarch, Aristides)
p:1017 || Being chosen ~ Themistocles:
p:1019
p:1020 ++ Every leader by his day ~ only to him. ++ Aristides, being left ~ others to do it
p:1022 || But after it came ~ ostracism.
p:1023 ++ It was performed, ~ enjoyment of his estate. ++ As, therefore, they ~ remember Aristides.
p:1024 || And in this, ~ room left us for flight."  || Also relating to him ~ approbation of his counsel.
= “O mother!” (Plutarch, Coriolanus)
p:744 ++ But Caius Marcius, ~ associating with others.
p:747 ++ And, whereas others ~ person in the world.
p:770 || That such was ~ clients with him. || He determined, ~ from the Romans.
p:775 ++ "If," said he, ~ secrets of the enemy that I am attacking.
p:799 ++ In the perplexity ~ Jupiter Capitolinus. ++ Valeria lived still, ~ mother of Marcius.
p:802
p:803-805 ++ Having spoken thus, ~ respectful silence. ++ Marcius was then sitting ~ caresses ++ When he had satisfied ~ observed that his mother Volumnia was desirous to say something ++ he heard her ~ walls of Rome. ++ Your wife and children ~ native soil. ++ But, as it is, ~ receive the same. ++ yet thus much is certain ~ friends and patrons." ++ Marcius listened to his mother ~ desired of him.
p:806 ++ The next morning, ~ to his authority.
p:810 ++ the boldest of their ~ offering to defend him. ++ When the Romans heard ~ or a brother
= What is ours (Epictetus)
e:241 || (magisterial power)
e:256
e:258
e:250 || for example, ~ terrible thing.
e:274
e:270 || But if you take none ~ so called.
e:298 ++ A man wishes to conquer ~ go to the contest: if you do not you will behave like children, ++ You must be one man, either good or bad. ~ You must be one man, either good or bad.
= Everything has two handles (Epictetus)
e:338
e:280 || or strikes you
e:296
e:313
e:336 || for if a man shall ~ about it.
e:300 || to yield to him ~ but to a father. || For another will not ~ that you are damaged.
e:122-124 || For when you have once ~ but sores.
e:340
e:344
= Whose son are you? (Epictetus)
e:27
e:28 ++ God constitutes every ~ God constitutes every animal, one to be eaten, another to serve for agriculture, ++ But God has introduced ~ spectators of these things.
e:29
e:15 ++ I must die. ~ cannot be cut off?
e:37
= In the beginning was the Word (John 1)
j John 1:1-18
j John 1:35-51
= Born again, and living water (John 3 and 4)
j John 3:1-21
j John 4:3-30
j John 4:39-42
= The towel and the judgment seat (John 13, 18, and 19)
j John 13:1-17
j John 18:28-38
j John 19:7-18
j John 19:25-30
= The garden and the shut doors (John 20)
j John 20:1-31
= Lovest thou me? (John 21)
j John 21:1-19
'''

FIX=[('p','and on]y impatient','and only impatient'),('p','back ward','backward'),('p','spite and auger','spite and anger'),('p',' an horrid',' an horrid')]
def paras(d,k):
    t=open(os.path.join(d,SRC[k]+'.txt'),encoding='utf-8-sig').read().replace('\r','');t=t[t.index('*** START'):t.index('*** END')]
    return [clean(k,x) for x in [re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]]
def clean(k,t):
    if k=='m':
        t=re.sub(r'\[\d+-\d+\] ?','',t);t=re.sub(r'(?<=\S)\.( \.){3}','.',t);t=re.sub(r' \. \. \.( \.)?','',t)
    if k=='e':t=re.sub(r' ?\(\[Greek:[^\]]*\]\)','',t);t=re.sub(r' ?\[(Greek|Footnote)[^\]]*\]','',t);t=re.sub(r"^[A-Z][A-Z ,’'()]{12,}\.—",'',t)
    if k=='p':t=re.sub(r'(?<=[a-z])- (?=[a-z])','-',t);t=re.sub(r' ([;,:])',r'\1',t)
    for a,b,c in FIX:
        if a==k:t=t.replace(b,c)
    t=t.replace('_','').replace(' -- ','—').replace(':--',':').replace('--','—')
    t=re.sub(r"(^|[\s(\[—])'\"",r'\1‘“',t)
    t=re.sub(r"(^|[\s(\[—“‘])\"",r'\1“',t).replace('"','”')
    for _ in 1,2:t=re.sub(r"(^|[\s(\[—“‘])'",r'\1‘',t)
    t=re.sub(r"(^|[\s(\[—“‘])\"",r'\1“',t)
    return re.sub(r'\s+',' ',t.replace("'",'’')).strip()
P=lambda t:t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')   # same length, for finding words whatever the quotation marks are
def dots(p):
    p=re.sub(r' \. \. \. ([,;:])',r' . . .\1',p);p=re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',p)
    p=re.sub(r'(?<= )\. \. \. \.(?=[ ’”]|$)','. . .',p);p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p);return re.sub(r' +',' ',p).strip()
def split(p):                                             # long paragraphs are divided at the end of a sentence
    n=len(p.split())
    if n<200:return [p]
    s=re.split(r'(?<=[.!?])(?<! \.) (?=[A-Z])|(?<=[.!?][’”])(?<! \.[’”]) (?=[A-Z])',p);k=max(2,round(n/140));o=[];c=[]
    for x in s:
        if c and sum(len(y.split()) for y in c)+len(x.split())/2>n/k and len(o)<k-1:o.append(' '.join(c));c=[]
        c.append(x)
    return o+[' '.join(c)]
def bible(d):
    T=open(os.path.join(d,'10.txt'),encoding='utf-8-sig').read().replace('\r','');T=T[T.index('The Gospel According to Saint John',T.index('1:1 In the beginning')+10):] if 'The Gospel According to Saint John' in T else T
    i=T.index('1:1 In the beginning was the Word');T=T[i:T.index('1:1 The former treatise')]
    return {(int(c),int(v)):re.sub(r'\s+',' ',re.split(r'\n\n\n',t)[0]).strip().replace("'",'’') for c,v,t in re.findall(r'(?<!\d)(\d+):(\d+)\s(.*?)(?=\s\d+:\d+\s|\Z)',T,re.S)}
def main():
    d=sys.argv[1];B={k:paras(d,k) for k in SRC};V=bible(d);K=sorted(V);S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if not l:continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        if l[0]=='j':
            m=re.fullmatch(r'j John (\d+):(\d+)-(\d+)',l);c,a,z=map(int,m.groups())
            if last:S[n].append([0,'. . .'])
            last='j';cur=[];who=f'John {c}'
            for v in range(a,z+1):
                cur.append(f'{v} {V[c,v]}')
                if sum(len(y.split()) for y in cur)>70 or v==z:S[n].append([0,' '.join(cur)]+([who] if who else []));cur=[];who=None
            continue
        r,*cuts=re.split(r' \|\| ',l);r,*keep=r.split(' ++ ');k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2]);used=set()
        if last and (k!=last[0] or a!=last[1]+1):S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            p=B[k][i]
            if keep:
                o=[];at=0
                for c in keep:
                    x,y=c.split(' ~ ');q=P(p)
                    if x not in q[at:]:continue
                    j=q.index(x,at)
                    if y not in q[j:]:print('NO END',k,i,y);continue
                    e=q.index(y,j)+len(y);used.add(c);o.append(('' if j==0 else '. . . ')+p[j:e]);at=e
                
                if not o:print('NOTHING KEPT',l[:9],i);continue
                p=' '.join(o)+('' if at==len(p) else ' . . .')
            for c in cuts:
                x,_,y=c.strip().partition(' ~ ');y=y or x;q=P(p)
                if x not in q:continue
                j=q.index(x);e=q.find(y,j)+len(y)
                if y not in q[j:]:print('NO END',k,i,y);continue
                used.add(c);p=p[:j].rstrip()+' . . . '+p[e:].lstrip()
            for y in split(dots(p)):S[n].append([0,y])
        for c in cuts+keep:
            if c not in used:print('NOT USED',l[:14],c)
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join(' '.join(W(' '.join(v))) for v in B.values())+' | '+' '.join(W(' '.join(V.values())))   # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in re.split(r'\. \. \.',x[1]):assert ' '.join(W(y)) in raw,(k,y[:90])
            m=re.search(r'\b(lie with|naked|ravish\w*|womb|breasts|suicide|copulate|adulter\w*|bed|maidenhead|virgin|eunuch|bowels|entrails|gore|orgies)\b|[_+\[\]"]',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-60):m.end()+50])
    open('rome.js','w',encoding='utf-8').write('// Chosen parts of the Aeneid, Plutarch, Epictetus and the Gospel of John in public domain translations. Made by days/rome.py\nTEXTS.rome='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len((x[1]+' '+(x[2] if len(x)>2 else '')).split()) for x in v) for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':main()
