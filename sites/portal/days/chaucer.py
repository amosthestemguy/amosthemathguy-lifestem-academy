# Makes chaucer.js, chosen parts of Chaucer, Julian of Norwich and The Imitation of Christ, all from books in the public domain in the United States:
#   22120, 43089 and 45027 (Project Gutenberg): The Complete Works of Geoffrey Chaucer, edited by Walter W. Skeat (Oxford, 1894 to 1900), volumes 4, 1 and 3. This is the Middle English.
#   tatlock1912: The Complete Poetical Works of Geoffrey Chaucer, now first put into modern English by John S. P. Tatlock and Percy MacKaye (New York: Macmillan, 1912), the plain text of the scan completepoetical00chau at archive.org
#   52958 (Project Gutenberg): Revelations of Divine Love, recorded by Julian, Anchoress at Norwich, edited by Grace Warrack (London: Methuen, 1901)
#   1653 (Project Gutenberg): The Imitation of Christ, translated by William Benham (1874). Benham died in 1910.
# python3 chaucer.py <folder with those .txt files>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that lines or whole paragraphs are left out there. No word is added or changed, except the printing and scanning slips listed in SLIPS.
# One misprint of the 1912 book itself is mended: "then a cuckoo" is now "than a cuckoo".
# Each scanning slip of 1912 was checked against other scans of the same book (completepoetica00mackgoog, completepoetica01mackgoog, completepoetica06unkngoog).
# Taken out without a mark: line numbers, verse numbers, page headings, footnotes and their numbers, chapter headings. Long paragraphs are divided, so that they are easier to read on a screen. Italics are not kept.
# In Julian the square brackets of 1901 are left out and the words inside them are kept. They are small words that Warrack added for clearness.
# "Plain English" pieces beside the letter to Lewis are NOT from an old book. They were made with AI for this lesson, and the page says so.
# Left out on purpose: lewd lines in the portraits; most oaths by the body of Christ; dice; gory wounds; words that shame Jews (Pardoner's Tale, Julian chapter 33); Julian's sight of the bleeding of Christ and of the Fiend, and her prayer to be ill; lines that wish for death.
import re,json,sys,os
SLIPS={'tatlock1912':[("ardent'y",'ardently'),('an yf with a crown','an A with a crown'),("sow'a ears","sow's ears"),('PaJamon','Palamon'),('clamoi and','clamor and'),('Arclte','Arcite'),('othei to arm','other to arm'),
 ("may^st",'mayst'),('This In short','This in short'),('the ola books','the old books'),('glory I Thy','glory! Thy'),('and 1 will be','and I will be'),('save i^geus','save Ægeus'),('went i^igeus','went Ægeus'),('know that 1 am','know that I am'),
 ('truly 1 never','truly I never'),('I go ; 1 will','I go ; I will'),('only because 1 will','only because I will'),('v/hich','which'),('outas round','out as round'),('roteallthat','rote all that'),('chey are','they are'),
 ('h? will tarry','he will tarry'),('that oak .?','that oak?'),('lightly as It','lightly as it'),('were we In high','were we in high'),('truly It may','truly it may'),('full often In his','full often in his'),
 ('truth h is no','truth it is no'),("Werily you","'verily you"),('old age. If you','old age, if you'),('harm.ed','harmed'),('then a cuckoo','than a cuckoo'),
 ('stone- And therefore','stone. And therefore'),('was o his','was of his'),('hoaryhead','hoary-head'),("false thief 'Now","false thief.' 'Now"),("way,*","way,'"),('Squire^','Squire,'),("cure me,'","cure me.'"),('full »oon','full soon'),("flee, the' water",'flee, the water'),('where now 1 am','where now I am'),("ill befall me ; ' so","ill befall me;' so"),('Teoman with','Yeoman with'),('of the LaWy an','of the Law, an'),('vinctt','vincit'),('followed it himself With','followed it himself. With'),('defend himself He','defend himself. He'),('divert himself For','divert himself. For'),("^aas**^ K'^ '■ EMILY IN THE GARDEN",''),('Miller^','Miller,'),('Pardoner^','Pardoner,'),('departed^','departed,'),('truly,* quoth','truly,\' quoth'),('world,* said','world,\' said'),('cry ^ Or','cry? Or'),("ill .''","ill?"),
 ("P/ow_g'^m<^«",'Ploughman'),('meet with him ^ I vow','meet with him? I vow'),('mine,, what','mine, what'),('dead ^ \'','dead?\''),('heavily ^ why','heavily? why'),('to me,*',"to me,'"),
 ('neatly made,*','neatly made,'),('he wa« a','he was a')],
 '52958':[('thou shall not be travailed, thou shah not','thou shalt not be travailed, thou shalt not')],'1653':[],'22120':[('un-to sëynt','un-to seynt')],'43089':[],'45027':[]}
# The same kind of scanning slip, mended after the quotation marks are made curly.
FIX=[('whither 1 have','whither I have'),('knew naught of She','knew naught of. She'),('be served.’’','be served?'),('humor hot. cold','humor hot, cold'),('tafi^eta','taffeta'),('shortshouldered','short-shouldered'),('over-nice \\ but','over-nice; but'),
 ('Thomas-a- Waterings','Thomas-a-Waterings'),('providence orof Fortune','providence or of Fortune'),('cried ‘Ah!,’','cried ‘Ah!’'),('Benediciie^ how','Benedicite, how'),('‘Ho ‘no more','‘Ho! no more'),('your ‘doors','your doors'),('green. Right welcome','green, Right welcome'),
 ('‘Victory! ‘, wherefore','‘Victory!’ wherefore'),('ever was. Radix','ever was, Radix'),('this matter. ‘Then','this matter. Then'),('shall arise; “wherefore','shall arise;” wherefore'),('Come forth. Sir Host','Come forth, Sir Host'),('false thief\n\n','false thief.’\n\n')]
def raw(n):
    t=open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
    return t
def curl(p):      # straight quotation marks become curly ones, and -- becomes a dash
    p=re.sub(r' ?-- ?','—',p);p=re.sub(r' ?— ?','—',p);p=re.sub(r' +([!?;:,.])(?=[\s"\'”’)*,—]|$)',r'\1',p)
    p=re.sub(r'([!?]) "(?=\s|$)',r'\1”',p);p=re.sub(r"([!?]) '(?=\s|$)",r'\1’',p)
    p=re.sub(r"(^|[\s(—“])['*^]\s*(?=\S)",r'\1‘',p)
    p=re.sub(r'(^|[\s(—“‘])"\s*(?=\S)',r'\1“',p).replace('"','”').replace("'",'’').replace('.*','.’')
    return re.sub(r'\s+',' ',p).strip()
def tat():
    t=re.sub(r'[ \t]+',' ',raw('tatlock1912'))
    t=re.sub(r'\n+ ?[\w!§]{1,4} THE CANTERBURY TALES ?\n+','\n',t);t=re.sub(r"\n+ ?(?:THE|PROLOGUE OF THE) [A-Z^'’ ]+ [\w!)]{1,4} ?\n+",'\n',t);t=re.sub(r'\n+ ?\d+ THE MINOR POEMS ?\n+','\n',t)
    t=re.sub(r'- ?\n+ ?(?=[a-z])','',t)
    for a,b in SLIPS['tatlock1912']:
        a2=re.sub(r'\s+',r'\\s+',re.escape(a).replace('\\ ',' '))
        t=re.sub(a2,lambda m:b,t)
    t='\n\n'.join(curl(re.sub(r'\s+',' ',x)) for x in re.split(r'\n\s*\n',t) if x.strip())
    for a,b in FIX:assert a in t,a;t=t.replace(a,b)
    return t
def jul():
    t=raw('52958')
    for a,b in SLIPS['52958']:
        assert re.sub(r'\s+',' ',a) in re.sub(r'\s+',' ',t),a
    out=[]
    for x in re.split(r'\n\s*\n',t):
        x=re.sub(r'\s+',' ',x).strip()
        if not x or re.match(r'\[\d+\] ',x):continue
        x=re.sub(r'\[\d+\]','',x)
        for a,b in SLIPS['52958']:x=x.replace(a,b)
        out.append(curl(x.replace('_','').replace('[','').replace(']','')))
    return '\n\n'.join(out)
def imi():
    return '\n\n'.join(curl(re.sub(r'\(\d+\)','',re.sub(r'^\d+\. ','',re.sub(r'\s+',' ',x).strip())).replace('_','')) for x in re.split(r'\n\s*\n',raw('1653')) if x.strip() and not x.strip().startswith('(1)'))
def ske(n):      # the lines of a poem, without the notes under the page
    o=[]
    for x in re.split(r'\n\s*\n',raw(n)):
        if re.match(r'\s*(HEADING|\d+(, \d+)*\. |_No title|TITLE|_The_)',x):continue
        for l in x.split('\n'):
            l=re.sub(r'\s*=[^=]+=\s*$','',l);l=re.sub(r'\s*\(?\d+\)?\s*$','',l);l=re.sub(r'\s*\(?\d+\)?\s*$','',l).strip()
            if l and not re.match(r'\[\d+: T',l):o.append(l)
        o.append('')
    t='\n'.join(o)
    for a,b in SLIPS[n]:assert a in t,a;t=t.replace(a,b)
    return t
def ast():
    return re.sub(r'\s+',' ',re.sub(r'\s+\d+\s*\n','\n',raw('45027')))
B={'T':tat,'J':jul,'I':imi,'K':lambda:ske('22120'),'B':lambda:ske('43089'),'L':ast}
WHO={'K':'Middle English','B':'Middle English','L':'Middle English','P':'Plain English, made with AI for this lesson','M':'Modern English'}
def pieces(p,big=150):      # divides a very long paragraph after a full stop where no quotation is open
    out=[];cur='';o=0
    for s in re.split(r'(?<=[.!?”’]) (?=[A-Z“‘])',p):
        if cur and o<=0 and len(cur.split())+len(s.split())>big:out.append(cur);cur=s
        else:cur=(cur+' '+s).strip()
        o=max(0,o+len(re.findall(r'(?:^|[\s(—“])‘',' '+s))-len(re.findall(r'’(?=[\s.,;:!?)”]|$)',s)))
    return out+[cur]
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. A letter names the book: T Tatlock and MacKaye, M the same beside Middle English, K Canterbury Tales, B the ballad Truth, L the letter to Lewis, J Julian, I Imitation, P plain English made with AI.
# "T a ~ b" takes the text from the words a to the words b. After ||, "a ~ b" is a piece to cut out, both ends cut.
def main():
    X={k:f() for k,f in B.items()};S={};N=[];n=0;last={};bad=0
    for l in CUT.split('\n'):
        if not l.strip():continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last={};continue
        c,r=l[0],l[2:]
        if c=='P':S[n].append([0,r,WHO[c]]);continue
        b='T' if c=='M' else c;t=X[b];head,*cuts=r.split(' || ');x,_,y=head.partition(' ~ ');y=y or x
        if b in'TJI':x,y=curl(x),curl(y)
        s=t.find(x,last.get(b,0));
        if s<0:print('NOT FOUND',N[-1],c,x);bad+=1;continue
        e=t.find(y,s)
        if e<0 or e-s>16000:print('END NOT FOUND',N[-1],y);bad+=1;continue
        e+=len(y);p=t[s:e]
        gap=t[last[b]:s].strip(' \n') if b in last else ''
        if gap and not all(len(g.split())<14 and not re.search(r'[a-z][.!?]$',g) for g in re.split(r'\n\n',gap)) and c!='M' and S[n][-1][1]!='. . .':S[n].append([0,'. . .'])
        last[b]=e
        for k in cuts:
            x,_,y=k.strip().partition(' ~ ');y=y or x
            if b in'TJI':x,y=curl(x),curl(y)
            
            j=p.find(x)
            if j<0 or y not in p[j:]:print('CUT NOT FOUND',N[-1],'|',x,'|',y);bad+=1;continue
            q=p.index(y,j)+len(y);p=p[:j].rstrip(' ')+' . . . '+p[q:].lstrip(' ')
        w=[WHO[c]] if c in WHO else []
        if c in'KB':
            for st in re.split(r'\n\n+',p):S[n].append([1,st.strip()]+w)
            continue
        for q in re.split(r'\n\n',p):
            q=re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',q);q=re.sub(r'\s+',' ',q).strip()
            if re.fullmatch(r'(CHAPTER [IVXLC]+|“[^”]*”(?! )|Of [^.]*|On [^.]*|The [A-Z][^.]*Part)',q) and (b=='J' or b=='I' and q[0]!='“'):continue
            if q:
                for z in ([q] if c in'ML' else pieces(q)):S[n].append([0,z]+w)
    assert not bad
    for k,v in S.items():S[k]=[x for i,x in enumerate(v) if not(x[1]=='. . .' and i and v[i-1][1].endswith('. . .'))]
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    bag={k:' '.join(W(t)) for k,t in X.items()};al=' | '.join(bag.values())      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            if len(x)>2 and x[2]==WHO['P']:continue
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in al,(k,y[:90])
            for m in re.finditer(r"\b(naked|womb|bed|mistress|wench\w*|lecher\w*|lust\w*|Jews?|Jew’s|dice|hazard|gam\w+|gelding|cuckold|devil\w*|blood\w*|shiten|dung|stews|heathen\w*)\b|[_+\[\]\"*^\d]|\s'|‘\s|\s’\s|- ",x[1]):print('LOOK',k,m[0],'|',x[1][max(0,m.start()-50):m.end()+45].replace('\n',' / '))
    open('chaucer.js','w',encoding='utf-8').write('// Chosen parts of Chaucer (Skeat; Tatlock and MacKaye), Julian of Norwich (Warrack) and The Imitation of Christ (Benham), all in the public domain. Made by days/chaucer.py\nTEXTS.chaucer='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':main()
'''CUTS
= When April comes (General Prologue)
K Whan that Aprille ~ Of which vertu engendred is the flour;
M When the sweet showers ~ brings forth the flowers;
K Whan Zephirus eek ~ halfe cours y-ronne,
M when Zephyr also ~ half-course in the Ram,
K And smale fowles ~ couthe in sondry londes;
M and little birds ~ seek strange shores.
K And specially, from every ~ whan that they were seke.
M And especially from every shire's end ~ when they were sick.
= The Knight (General Prologue)
K A KNIGHT ther was ~ fredom and curteisye.
M There was a Knight ~ liberality and courtesy.
K And though that he were worthy ~ to no maner wight.
M And though he was valorous ~ to any living creature,
K He was a verray ~ he was nat gay.
M but was truly a perfect ~ he was not gaily clad.
K Of fustian he wered ~ doon his pilgrimage.
M He wore a jerkin ~ went to do his pilgrimage.
= A letter to a boy of ten (A Treatise on the Astrolabe)
L Litell Lowis my sone, ~ Tretis of the Astrolabie.
P Little Lewis, my son, I have seen by sure signs that you are able to learn the sciences of numbers and proportions. And I have also thought about your eager prayer, above all, to learn the Treatise of the Astrolabe.
L This tretis, divided in fyve parties, ~ my lyte sone.
P This treatise, divided into five parts, I will show you in very easy rules and plain words, in English. For you know only a little Latin yet, my little son.
L But natheles, suffyse to thee ~ to the Latin folk in Latin;
P But all the same, let these true teachings in English be enough for you, just as the same teachings are enough in Greek for these noble Greek scholars, in Arabic for the Arabs, in Hebrew for the Jews, and in Latin for the Latin people.
L right as diverse pathes ~ wey to Rome.
P Just as different paths lead different people the right way to Rome.
L And the seconde cause ~ he for-gete it ones.
P And the second reason is this: truly it seems better to me to write a good thought twice for a child than to have him forget it once.
L But considere wel, that ~ this swerd shal I sleen envye.
P But understand well that I do not claim to have invented this work by my labor or my wit. I am only an unlearned gatherer of the labor of old astronomers, and I have translated it into my English only to teach you. And with this sword I shall kill envy.
= Forth, pilgrim, forth! (Truth, a ballad)
B Flee fro the prees ~ hit is no drede.
M Flee from the press ~ doubt it not.
B Tempest thee noght ~ hit is no drede.
M Be not in a tempest ~ doubt it not.
B That thee is sent ~ hit is no drede.
M Receive submissively ~ doubt it not.
B Therfore, thou vache ~ hit is no drede.
M Therefore, brute-beast ~ doubt it not.
= The Tabard Inn (General Prologue)
T On a day in that season ~ With a knight I will begin.
T His son was with him, a young Squire ~ carved before his father at table.
T They had a Yeoman with them ~ He was a woodman indeed, I trow.
= A Prioress and a Monk (General Prologue)
T There was also a nun, a Prioress ~ Amor vincit omnia.
T There was a Monk ~ as brown as a berry.
= The Merchant, the Clerk, the Lawyer and the Doctor (General Prologue)
T There was a Merchant ~ I know not his name.
T There was also an Oxford Clerk ~ full of high matter.
K Souninge in moral vertu ~ gladly teche.
M All that he said ~ to learn and to teach.
T There was also a Sergeant ~ make a longer story.
T With us was a Doctor of Physic ~ gold above all else. || He knew well the old ~ Gilbertine.
= The Parson and the Plowman (General Prologue)
T There was a good man of religion, ~ a staff in his hand.
K This noble ensample ~ what shal iren do?
M This noble example ~ what shall iron do?
T For if a priest upon whom we trust ~ first he followed it himself.
T With him was his brother, ~ rode upon a mare.
= The Miller and the Reeve (General Prologue)
T The Miller was a stout fellow, ~ out of town. || His beard was as red ~ black and wide. || and it was mostly of sin and scurrility
T The Reeve was a slender, bilious man. ~ rode last of us all.
= The Host makes a bargain (General Prologue)
T Our host made us all great cheer, ~ God's name, welcome be the cut! || (and he is in heaven) || So may I ever drink beer or wine,
T Now let us ride on, ~ spoke in this wise.
= Two cousins and a window (The Knight's Tale)
T Whilom, as old histories tell us, ~ in arms behind him.
T When this duke was come ~ 'Have some mercy upon us wretched women, and let our woe sink into your bosom!' || (but first she swooned with such a deathly look that it was pitiful to see) || , cursed be the day || but in scorn gives them to hounds to eat
T The noble duke sprang ~ Athens; and then onward he rode.
T he fought with Creon, ~ bones of their husbands,
T After the battle and defeat, ~ what need of more words? || pierced through and through by many a grievous, bloody wound,
T And Palamon and Arcite in a tower ~ no gold should free them.
T This passed on by day ~ each of us take his lot!' || Some evil ~ endure it;
= Which is worse off? (The Knight's Tale)
T Great and long was the strife ~ his neck is in pledge! || For he so loved ~ I list not write.
T How great is Arcite's sorrow now! ~ naught can cure me.' || He feels death stab ~ slay himself privily. || Well has Fortune cast ~ changeful Fortune thou mayst sometime attain thy desire. || well may I die in distress and despair! || Another would fain ~ by his household. || I am but dead; naught can cure me.
T On the other hand, Palamon, ~ doubles all my torment.' || For by way of ~ here in a cage.
T Now for a season ~ I will tell forth as I began.
= Arcite comes back (The Knight's Tale)
T When he had endured a year ~ Theseus held no man dearer. || save for a squire, ~ all his secret, || They said that it were a charity ~ employ all his powers. || And eke from year to year ~ whence he had it.
T Now in the seventh year, ~ his full intent.
= Two men in the grove (The Knight's Tale)
T Now will I return again to Arcite, ~ Palamon sat full quietly in the bush.
T When Arcite had sung he began to sigh, ~ O Juno? || that I was born!
T And now I am such a caitiff ~ not worth a farthing!
T Palamon, who thought he felt a cold sword ~ indeed Arcite and Palamon found. || and slay me in this wood
T Arcite rode anon to the town; ~ I leave them fighting, || and hears him come rushing ~ if ill befall me;' so were they, and || up to the ankles they fought in blood
T Clear was the day, ~ Fairly and well they swore || The duke would have ~ list to order. || , two caitiffs, weary of our own lives, || for the love of holy charity || It needs not torture ~ rack. || They beheld their bloody wounds wide and sore, and one || Behold how they bleed, for God's sake in heaven!
T My will is this, ~ None other terms shall you make with me || can slay your adversary or
T Whose look is light now ~ broad old walls.
= Three prayers (The Knight's Tale)
T And to do his rites and sacrifice, he built ~ Dian the chaste.
T The Sunday night ere daybreak, ~ I mean Venus,
T And down he kneeled, ~ have pity on my bitter burning tears
T But I would fully have ~ grant me my love, thou blessed lady.' || so I have my lady in mine arms || And if thou deny me, ~ to wife.
T But at last the statue ~ with glad heart.
T Chaste goddess, thou well knowest ~ desires me most. || , and not to be a wife ~ man's society || that all their hot desire and love ~ elsewhere
T Dian appeared, in the guise ~ I may remain no longer.
T In the next hour of Mars ~ right thus.
T Then help me to-morrow in my fight, ~ I ask of thee no more.' || , and bethink thee ~ now burns me; || And I will bind me ~ whilst I live.
T And with that sound Arcite ~ laud and honor to Mars.
T Forthwith such strife ~ found a manner to content either side full soon.
= The day of the tournament (The Knight's Tale)
T When day began to spring on the morrow, ~ and now go your ways.'
T The voice of the people ~ proud young knights!'
T At times Theseus made them to rest ~ drink if they would.
T Some time there must be an end ~ resisting, unto the stake. || , and made his sword to bite deep into his flesh
T And when Theseus had seen it, ~ cast a friendly eye on him in return,
T Out of the ground burst ~ crown of his head.
T Anon he was borne ~ crying alway for Emily.
= The death of Arcite, and a long peace (The Knight's Tale)
T This is the sum of it—Arcite must die ~ the devotion of my soul.
K What is this world? ~ Allone, with-outen any companye.
M What is this world, ~ without any company!
T Many a day I have had strife ~ forget not the noble Palamon.'
T His last word was ~ I cannot tell where.
T No man could cheer Theseus ~ to be consoled. || ; death is an end ~ in this world
T In process of certain years ~ Theseus had tarried a season,
T When the high First Cause ~ that they could not flee, the water and the earth, the fire and the air.
T Lo the oak, ~ what we cannot eschew, || Who has ordained ~ of any degree.
T And, ere we depart hence, ~ make amends.
T 'Sister,' quoth he, ~ Amen.
= The man who sells pardons (General Prologue)
T With him rode a gentle Pardoner, ~ the people his dupes. || his friend and crony, || whilst the Sumner bore ~ half such a sound. || His voice was as small ~ mare or a gelding.
= The preacher tells his tricks (The Pardoner's Prologue)
T You there, you Pardoner,' ~ whilst I drink.'
T 'Lordings,' quoth he, 'when I preach ~ they are holy relics.
T Here too is a mitten. ~ groats.
T With this trickery ~ especially to me. My aim is all for gain and not at all for correction of sin.
T I say again, in few words, ~ gain gold and silver
T I will imitate none ~ will begin.' || I will have a merry wench ~ vine. || by the Lord
= Three friends hunt for Death (The Pardoner's Tale)
T Whilom there dwelt in Flanders ~ day and night, || and gaming in stews || and played at dice
T These three rioters ~ I must go whither I have to go.' || God's arms! || I vow to God's bones || , by God's dignity || and many a grisly oath ~ they rent to pieces, || Alas, death will not take me!
= Under the oak (The Pardoner's Tale)
T 'Nay, old churl, not so fast, ~ Thus spoke this old wight. || by God, || or by God and the Holy Sacrament || By my troth,
T And each of these revellers ran ~ precious hoard that they sat them down by the fair shining florins.
K No lenger thanne ~ the firste word.
T The worst of them spoke ~ the false poisoner also. || God's precious dignity! || and play at dice at our own pleasure || , the Devil take him! || And certes Avicenna ~ ere they died.
= The preacher holds out his bag (The Pardoner's Tale)
T O cursed sin, ~ false and unkind, alas! || lust and gaming
T Now, good men, God forgive you ~ straightway unbuckle your purse!
T This Pardoner answered not a word; ~ kissed and rode on.
= The sickness and the cross (Julian, chapter 3)
J And when I was thirty years old and a half, ~ look thereupon and comfort thee therewith.
J After this my sight began to fail, ~ as ever I was afore.
= A thing as small as a hazelnut (Julian, chapter 5)
J In this same time our Lord shewed me a spiritual sight ~ and all this of His Goodness.
= The ground of our asking (Julian, chapter 41)
J After this our Lord shewed concerning Prayer. ~ shouldst not have thy beseeching?
J Pray inwardly, ~ Thou shalt have me to thy meed.
J And also to prayer belongeth thanking. ~ full blissful thanking in His sight.
= All shall be well (Julian, chapters 27, 29, 31 and 32)
J After this the Lord brought to my mind ~ why He suffered sin to come. || In this naked word sin, ~ it is cause of.
J But in this I stood beholding ~ make well all that is less.
J I may make all thing well, ~ manner of thing shall be well.
J And in this sight I marvelled greatly ~ I took of our Lord's meaning in this time. || and man in earth ~ heathen men; and also
= I said that I had raved (Julian, chapters 66, 68 and 70)
J And at the end all was close, ~ comfort of all this blessed Shewing of our Lord God. || And I was as barren and as dry ~ but little. || The Cross that stood ~ bled fast. || I believe not our Lord God.
J But herein would our Courteous Lord not leave me.
J And He gave me to know ~ and all shall be well.
J For He left with me neither sign nor token ~ rejoicing.
= Love was His meaning (Julian, chapter 86)
J This book is begun ~ in God, without end.
= The words of Christ, and a lowly heart (Imitation, Book 1, chapters 1 and 2)
I He that followeth me shall not walk in darkness, ~ thou no man more frail than thyself. || Be ofttimes mindful ~ grace of God. || He who knoweth himself well is vile ~ praises of men.
= What we have done, not what we have read (Imitation, Book 1, chapters 3 to 5)
I Happy is the man whom Truth ~ hurtful! Having eyes, we see not. || , concerning which ~ knew them not
I Who is so full of hindrance ~ forsaketh his own will. || , nor such ill living among houses of religion || , and counteth ~ win Christ
I We must not trust every word ~ at peace.
I It is Truth which we must look for ~ without cause.
= Peace, trouble and temptation (Imitation, Book 1, chapters 11 to 13)
I We may enjoy abundance of peace ~ zealous for spiritual profit. || How came it to pass ~ thought of Him. || Our great and grievous ~ way of the Saints.
I It is good for us that we sometimes have sorrows ~ fulness of peace. || Then he groweth weary of life, ~ be with Christ.
I So long as we live in the world, ~ weak in small things. || And they who endured not ~ fell away. || in that we are born in concupiscence || Some men suffer ~ elect.
= Look well unto thyself (Imitation, Book 1, chapters 14 to 16)
I Look well unto thyself, ~ of what temper he is. || Established custom ~ love towards Him.
= The peaceable heart (Imitation, Book 2, chapters 1 to 3)
I The kingdom of God is within you, ~ make our abode with him.
I Make no great account ~ rebuke our faults.
I First keep thyself in peace, ~ inheritor of heaven.
= Few bearers of His Cross (Imitation, Book 2, chapters 7 and 11)
I Cleave thou to Jesus ~ all men fail thee, is alone able to help thee.
I Jesus hath many lovers ~ to serve God altogether for nought?
I Rarely is any one found ~ lowly in his own eyes. || and naked in spirit
= The royal way (Imitation, Book 2, chapter 12)
I That seemeth a hard saying to many, ~ way of the Holy Cross. || But it will ~ eternal damnation.
I Sometimes thou wilt be forsaken ~ perchance a heavier. || Sometimes thou wilt be forsaken of God, sometimes || No man understandeth ~ suffering himself.
I But yet the man who is thus ~ inward grace.
I Set thyself, therefore, ~ enter into the kingdom of God. || When thou hast come ~ willing to practise it. || Know thou of a surety ~ troubles and adversities.
= Love is a great thing (Imitation, Book 3, chapters 5 and 23)
I I bless Thee, O Heavenly Father, ~ sorrow we cannot live in love. || Enlarge Thou me ~ forth from Thee. || , manly,
I “My Son, now will I teach ~ work out my salvation.
I Oh send forth Thy light ~ things of earth.
'''
