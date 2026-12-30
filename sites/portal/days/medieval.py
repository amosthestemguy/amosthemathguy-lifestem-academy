# Makes medieval.js, chosen parts of early medieval books in old public domain translations:
#   3296 Augustine, Confessions, translated by E. B. Pusey (1838) | 14328 Boethius, The Consolation of Philosophy, translated by H. R. James (1897)
#   beowulffightatfi00hall Beowulf and the Fight at Finnsburg, translated into prose by John R. Clark Hall (1901), scanned text from archive.org/details/beowulffightatfi00hall
#   15879 The Dream of the Rood, translated by James M. Garnett (1901) | 38326 Bede, Ecclesiastical History, translated by A. M. Sellar (1907)
#   historyofearlyen00broouoft Riddles 1 to 5 and 7, translated by Stopford A. Brooke in The History of Early English Literature (1892) | codexexoniensisc00sociuoft Riddles 6 and 8, translated by Benjamin Thorpe in Codex Exoniensis (1842), both scanned texts from archive.org
#   The numbers are Project Gutenberg book numbers. All but one of these translators died long before 1957; the dates of A. M. Sellar are not known to us.
# python3 medieval.py <folder with those .txt files>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs or lines are left out there. No word is added or changed, except two slips in the Gutenberg copies of Boethius and Augustine (SLIP below).
# Taken out without a mark: footnotes and their numbers or letters, line numbers, chapter headings, the short summaries in italics that Hall prints between his paragraphs, and the quotation mark that he prints at the head of every line of a speech. Added: the labels in bold (Song, Riddle). Round and square brackets in Beowulf and in the riddles are the translator's own.
# The scan of Beowulf has reading errors (BO I We have for We have). Doubtful places were checked on the pictures of the pages. They are put right in FIX below, word by word. Hyphens lost or added at the ends of lines are also put right there.
# Riddles: the lines were typed out and are checked against the scans by riddles(). Two short lines of Thorpe's are printed as one. Brooke says that he left out several lines of the badger riddle himself.
# Left out on purpose: sexual matters, the worst of the blood, and lines in which grief speaks of hating life. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
SLIP=lambda t:t.replace("greed Alva's makes",'greed always makes').replace('nor for often years\nand more','nor for ten years\nand more')        # slips in the Gutenberg copies; the printed book of 1897 reads always; Augustine's Latin says ten years
V={k:[x for x in re.split(r'\n\s*\n',SLIP(body(k))) if x.strip()] for k in '3296 14328 15879 38326'.split()}       # paragraphs with their lines
B={k:[flat(x) for x in v] for k,v in V.items()}
# --- Beowulf: from the scan to paragraphs
KEEP='war-gear|battle-shields|gem-decked|bitter-cold|war-bill|exile-paths|brother-thanes|wave-blendings|sea-girt|hostile-hearted|heart-strings|valiant-hearted|heart-sorrows|long-earned|firing-wood|men-at-arms|much-loved|hearth-companions|bench-boards|ale-cup|sea-boat|patriarch-scylding|weder-folk|war-equipments'.split('|')      # hyphens at the ends of lines that belong to the word
GLUE=(75,85,126,149,343,415,430,498,511,512,513)      # paragraphs that the scan breaks in two
HIDE=(2,24,40,71,81,94,184,186,287,295,308,313,320,327,349,460,461,496,508,515,551,557,564)      # more of the translator's summaries
FIX='''Father's arms 1=Father's arms!|able race 1 =able race! |life's dayl=life's day!|idoltemples=idol-temples|wellknown=well-known|hoardkeeper=hoard-keeper|earthdwelling=earth-dwelling|highsouled=high-souled|warcorslet=war-corslet|nation and hearth — companions=nation and hearth-companions|by its feather-gear.=by its feather-gear.”|BO I We have=We have|until 45 straightway=until straightway|DanisJi king lie re mod, a cruel and ungenerous tyrant, as a contrast to that of Beo:cu/f Not so did Iieremod=“Not so did Heremod|Me did not flourish=He did not flourish|to be arrogant or unmindful (like Heremod) of the future. His flourishing time will last for a while, and then death will come, Against=“Against|28piJ He foreshadows their miserable Now=“Now|Now, I must know your=“Now, I must know your|Now quickly do thou go, beloved=“Now quickly do thou go, beloved|did not pick M treach=did not pick treach|cau-tiously=cautiously|be-sides=besides|be-cause=because|brother-hood=brotherhood|dark-ening=darkening|twist-ing=twisting|adven-ture=adventure|youth-ful=youthful|wag-gon=waggon|shaft-ed=shafted|laid him clown=laid him down|spoke. "Behold=spoke: "Behold|The noble 5 inspired=The noble inspired|any of the tribes I=any of the tribes!|ornaments from] far=ornaments from far|for certain tell I=for certain tell!|middle- earth=middle-earth|but he, the no Creator=but he, the Creator|j~t- There was=There was|svvan's-road=swan's-road|him answered the chieftain=Him answered the chieftain|: — M The keen=: — "The keen|It is M time=It is time|race:— " Whence=race: — "Whence|beloved lord: People=beloved lord: "People|gracious Hrothgar 1 In=gracious Hrothgar! In|Hretel the Geat=Hrethel the Geat|to thee, Hrothgar 1 I am=to thee, Hrothgar! I am|became 4IQ " plainly=became plainly|evening Might has=evening light has|“4X5 "Then my=“Then my|giant, Grendell"=giant, Grendel!"|as it must I "=as it must!"|spake: My friend=spake: "My friend|his deeds 1"=his deeds!"|ale- cup=ale-cup|lord- of the=lord of the|adventure 1 In sooth=adventure! In sooth|courage is good I Well=courage is good! Well|with my sword I Never=with my sword! Never|Afterawards=Afterwards|mead-drinking I "=mead-drinking!"|of the foe 1 I will=of the foe! I will|latest dayl"=latest day!"|“45 straightway=straightway|7IO Then came=Then came|against 30t- conquering=against conquering|come to passl=come to pass!|Almighty 1 Many=Almighty! Many|schemings. Weill That=schemings. Well! That|just now! "=just now!"|sentence himl "=sentence him!"|company: Have joy=company: "Have joy|thrive welll Be=thrive well! Be|was ex-posed=was exposed|folk I Aeschere=folk! Aeschere|on the flood 1 None=on the flood! None|the whid stirs=the wind stirs|a reputation while we may, Beowulf son of Kcgtheow=Beowulf son of Ecgtheow|as I expect of thee I "=as I expect of thee!"|his life 1 Thereto=his life! Thereto|a harci 0f its=hard of its|water- wolf=water-wolf|dekdly foe=deadly foe|the h°\\y God=the holy God|flesh- wrapping=flesh-wrapping|)95 I loary-haired=Hoary-haired|victor}', to=victory, to|every one 1 " Lo=every one! "Lo|It is a 7_s "wondrous=It is a wondrous|spirit, He has=spirit. He has|klle lets=He lets|a man of y^o "famous=a man of famous|may not:735 "think=may not think|lie lives=He lives|estate [XXVJ until=estate until|warrior I Now=warrior! Now|warrior 1 "=warrior!"|any (oc under=any foe under|ancient (oc, became=ancient foe, became|from tin's came=from this came|thanks he to=thanks be to|- that with mine=— that with mine|patriarch- Scylding=patriarch-Scylding|soul was he I And=soul was he! And|forth: u Now=forth: "Now|so far clone=so far done|2200 >7-V FTERWARDS=Afterwards|“22cc "Now=“Now|castle yai"d- The Da^e °f death=castle yard. The bale of death|flame, — 5 sorely=flame, — sorely|to the 5 wretched=to the wretched|him false 1 Then=him false! Then|your lord 1 "=your lord!"|Come I let us=Come! let us|time of need I That=time of need! That|ruled over so loner=ruled over so long|Storm-Goats=Storm-Geats|shorn o( his=shorn of his|famous -) prince=famous prince|day of death 1 Now=day of death! Now|birth. thnaTan.inglorious=birth than an inglorious|from on high 1 The=from on high! The|load oi hoarded=load of hoarded|10 Then Weohstan=Then Weohstan|(rocky) walll I=(rocky) wall! I|over the cliff-wall,- let=over the cliff-wall, — let|twelve 31?0 in all=twelve in all|lor their king, Utter=for their king, utter|— SO it is=— so it is|gentlest o( men=gentlest of men|their lord and }iSo said=their lord and said'''
def hall():
    T=re.sub('[ \t]+',' ',rd('beowulffightatfi00hall')).split('\n');o=[]
    a=next(k for k,l in enumerate(T) if '[Lines 1 —' in l);z=next(k for k,l in enumerate(T) if k>8500 and 'FINNSBURG' in l)
    for l in T[a+1:z]:         # page heads, section heads and loose line numbers go out
        t=l.strip()
        if len(t)<34 and re.search('BEOWUL|ENGLISH PROSE',t):o.append('@');continue
        if re.search(r'^.{0,3}Lines? \d|\[Lines',t) or re.fullmatch(r'[A-Z \W\dl]+',t) and re.search('[A-Z]',t) or t and not re.search('[A-Za-z]{2}',t) and len(t)<6:continue
        o.append(t)
    T=re.sub(r'\n\s*@\s*\n(\s*@?\s*\n)*','\n@\n','\n'.join(o))
    T=re.sub(r'([^\n]*)\n+@\n+',lambda m:m[1]+('\n\n' if re.search(r'[.!?]\W*$',m[1]) else '\n'),T)
    P=[]
    def join(m):w=(m[1]+'-'+m[2]).lower();return m[1]+('-' if w in KEEP else '')+m[2]
    for b in re.split(r'\n\s*\n',T):
        L=[x for x in b.split('\n') if x.strip()]
        if not L:continue
        if re.match(r'^\W?[(\[fj]{0,3}[\w.^ °$<\']{1,9} ?[—–-] ?[\w^ °.!$<?]{1,9}[)\]J]|^\([\dIl^ij.]{2}',L[0]) or re.search(r'\d{3,4} ?[—–-] ?[\w ]{3,5}\)',L[0]):P.append('#'+flat(' '.join(L)));continue      # the translator's summaries, in italics
        q=re.match(r'(?:[\w°^!]{1,5} )?["“] ?',L[0]);M=[]
        for x in L:         # line numbers, and the quotation marks at the head of every line of a speech
            x=re.sub(r"^\[?[\dTIi!^°lJ][\d°^$*!oSJ]{1,4}\]? (?=[\"'*1u\w•—(])",'',x)
            x=re.sub(r'''^(?:["'*•«<>„]+|1{1,2}(?=\s)|1\\|11\s|u(?=\s)|li(?=\s)|ll(?=\s))\s*''','',x);M.append(x)
        p=flat(re.sub(r'([\w-]+)- ?\n([a-z]+)',join,'\n'.join(M)))
        if P and P[-1][0]!='#' and not re.search(r'[.!?;:](?:\W|[1Il](?=\W*$))*$|\w[1Il]["”]?$',P[-1]) and re.search(r'[\w,;—-]$',P[-1]):P[-1]+=(''if P[-1][-1]=='-' else ' ')+p
        else:P.append(('“' if q else '')+p)
    P=['']+P
    for i in reversed(GLUE):P[i-1]+=' '+P[i].lstrip('“');P[i]='#'+P[i]
    for i in HIDE:P[i]='#'+P[i]
    P[43]=P[43].split(' (i8p')[0];P[153]=P[153].split(' fypi')[0];P[236]=re.sub(r' \(125 1 .*?(?= And so they)','',P[236])      # summaries run into the text
    P=[re.sub(r' (?=[;:!?,.](?! \.))','',p) for p in P]
    for x in FIX.split('|'):
        if x:
            a,b=x.split('=',1);n=sum(p.count(a) for p in P);n or print('FIX NOT USED',a)
            P=[p.replace(a,b) for p in P]
    return P
B['hl']=hall()
def clean(n,p):
    p=re.sub(r'\[[A-Z0-9]{1,2}\]|\(\d{3}\)','',p).replace('_','')
    p=p.replace('--','—');p=re.sub(r' ?— ?','—',p)
    p=re.sub(r'(^|[\s(—“‘])"\s?',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'(?=[A-Z“])",r'\1‘',p)
    if n=='14328':p=re.sub(r"(?<=[ (—])'(?!tis|twas|gins|scaped|gainst)(?=[a-z])",'‘',p)
    return p.replace("'",'’')
def verse(n,p):
    L=[re.sub(r'^\d+\s+','',l.rstrip()) for l in p.split('\n') if l.strip()]
    if n=='15879':L=[re.sub(r'\s{3,}\d+$','',l) for l in L]
    L=[flat(clean(n,l)) for l in L]
    if n=='14328':L=[re.sub(r'^\’(?=[A-Z])','‘',l) for l in L]
    if n=='15879':L=[re.sub(r' ?\[\d+\]','',l).replace('[voice]','[voice]') for l in L]
    return '\n'.join(re.sub(r'‘(?=(?:Gainst|Twas) )','’',re.sub(r'\[\]|\s+([,;:.])',r'\1',l)) for l in L)
RID=open(__file__,encoding='utf-8').read().split("\n'''RIDDLES\n")[1].split("\n'''")[0]
def riddles():       # (A of A cruel one is blurred in this scan and clear in another) typed from the two scans, and checked here against them, letter by letter; "/" joins two short lines of Thorpe's into one
    o=[];L=lambda x:re.sub('[^a-z]','',x.lower())
    for r in RID.split('#')[1:]:
        h,*v=r.strip().split('\n');f,lab=h.split(' ',1);s=L(rd({'broouoft':'historyofearlyen00broouoft','sociuoft':'codexexoniensisc00sociuoft'}[f]).replace(' l ',' '))
        for l in v:
            for x in re.split(r'/|\. \. \.',l.replace('A cruel','cruel')):assert L(x) in s,(lab,x)
        o.append([1,clean('','\n'.join(flat(l.replace('/',' ')) for l in v)),lab])
    return o
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. "3296:93-100" takes paragraphs. After ||, "a ~ b" is a piece to cut out, both ends cut. "V14328:78-83 Song" takes verse, with a label for its first stanza. "V15879:235@a ~ b" takes the lines from words a to words b.
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        r,*cuts=l.split(' || ');v=r[0]=='V';r=r[v:];lab=None;sel=None;used=set()
        if '@' in r:r,sel=r.split('@')
        if ' ' in r:r,lab=r.split(' ',1)
        k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2])
        if last and last[0]==k and not lab:assert a>last[1],l
        if last and (k!=last[0] or any(x[:1]!='#' for x in B[k][last[1]+1:a])) and not lab:S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            if B[k][i][:1]=='#':continue      # a summary by the translator, not the poem
            if v:
                p=verse(k,V[k][i])
                if sel:x,y=sel.split(' ~ ');j=p.index(x);e=p.index(y,j)+len(y);p=('. . . ' if j and p[j-1]!='\n' else '')+p[j:e]
                S[n].append([1,p]+([lab] if lab and i==a else []));continue
            p=clean(k,B[k][i]);who=lab if i==a else None
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                if x not in p:continue
                j=p.index(x);assert y in p[j:],(k,i,'not found',y)
                used.add(c);q=p.index(y,j)+len(y);p=p[:j].rstrip()+' . . . '+p[q:].lstrip()
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p).strip()
            p=re.sub(r'’(?=where (?:he|thou), )','‘',re.sub(r'‘(?=(?:Gainst|Tis) )','’',p))
            S[n].append([0,flat(p)]+([who] if who else []))
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:14],c)
    S[n+1]=riddles();N.append('Eight riddles (from the Exeter Book)')
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join([' '.join(W(' '.join(clean(k,p) for p in v))) for k,v in B.items()]+[' '.join(W(' '.join(verse(k,p) for p in V[k]))) for k in ('15879',)])      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in re.split(r'\. \. \.',x[1]):assert ' '.join(W(y)) in raw or k==28,(k,y[:90])
            m=re.search(r'\b(naked|concubine|wantonness|mistress|lust|suicide|entrails|corpse|gore|devoured|loathed|gallows|drunk\w*|dice)\b|\d|[_+\[\]"*^~■@{}/]| [,;:]|(?<![\w’])[b-hj-np-zJ](?= )',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-50):m.end()+40].replace('\n',' / '))
    open('medieval.js','w',encoding='utf-8').write('// Chosen parts of Augustine, Boethius, Beowulf, The Dream of the Rood, Bede and the Old English riddles in public domain translations. Made by days/medieval.py\nTEXTS.medieval='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len((x[1]+' '+(x[2] if len(x)>2 else '')).split()) for x in v) for k,v in S.items()}
    print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':main()
'''CUTS
= The restless heart (Augustine, Confessions, Book 1)
3296:7
= A book, and a mother's dream (Confessions, Book 3)
3296:71-73 || Some there be that seduce ~ Godhead bodily.
3296:83-85 || For almost nine years passed, ~ involved in that darkness. || At the same time he told her, ~ and had avoided it.
= The death of a friend (Confessions, Book 4)
3296:93-94
3296:95-100 || For I neither hoped he should ~ please us? || Thus was I wretched, ~ feared to die. || For I wondered that others, ~ should die wholly. || , nor in the pleasures of the bed and the couch || , with whom I did love, ~ as any of my friends died || For where doth he not find ~ truth Thou.
= The shore, the bishop, and the beggar (Confessions, Books 5 and 6)
3296:133 || , preserving me, thus full ~ under her face || ; whilst through my desires, ~ allotted scourge of sorrows || and by this agony ~ she had brought forth.
3296:141 || I made application ~ and so send me. || , more recondite, yet ~ salvation most soundly
3296:145 || Hadst not Thou created ~ fowls of the air? || , for which she bewailed me ~ deliver him to his mother || But that man she loved ~ “the crisis.”
3296:147 || ; only his celibacy ~ nor had experienced || ; and perchance he dreaded ~ as he desired
3296:153-154 || How wretched was it! ~ and be healed. || Yea, and so was he ~ swelling praise.
= Alypius: the arena and the hatchet (Confessions, Book 6)
3296:157-159
= The man who was ashamed of the church (Confessions, Book 8)
3296:203-206 || But when I mentioned ~ and His Word.
= The garden (Confessions, Book 8)
3296:212-213 || But when he had subjoined ~ on Thee only. || But I still under service ~ encumbered with it.
3296:219-222 || And he having brought ~ I into myself. || ; and she feared, ~ wasting to death || So many things then I did, ~ momentous will.
3296:226
3296:229-231 || , not in chambering and wantonness, || For thou convertedst me ~ grandchildren of my body.
= The window at Ostia (Confessions, Book 9)
3296:255-260
= Tears for a mother (Confessions, Books 9 and 10)
3296:261-270 || It seemed also good ~ out of my heart. || , how I know not
3296:309
= A visitor in the prison (Boethius, Book 1)
14328:42-43 || On the lower-most edge ~ to the upper letter. || These it is who kill ~ my pains for naught.
14328:55
14328:60-62 || And when, one after the ~ my disciples. || It may be thou knowest ~ ways of the wicked.
14328:70 || Is this the library, ~ in heaven and earth? || Yet thou hast enjoined ~ no aim but zeal for the public good. || How often have I risked ~ no less than the sufferers.
V14328:79 Song
V14328:82-84
14328:88-89 || Now, if thou wilt call ~ dwell therein, he likewise ceases to deserve to do so. || Now, what thou hast said ~ rule earth also.
14328:109-112 || These are serious enough ~ even death; but,
= Fortune's wheel (Boethius, Book 2)
14328:127
V14328:130 Song
14328:132 || Didst not know how Croesus, ~ the good jar?
14328:139-141 || I say nothing of how, ~ any private person.
14328:155 || Or is it the glitter ~ lower grade than your own.
14328:191
= Where happiness lives (Boethius, Book 3)
14328:217-218 || A great many measure ~ over to pleasure. || wife and children, ~ health brings pleasure.
V14328:222 Song
V14328:224-226
14328:326-333
V14328:339 Song@Oh, grant, almighty ~ and the goal.
14328:343-346
14328:352-354
14328:371 || That which has not ~ things desirable.
= The God who sees all at once (Boethius, Book 5)
14328:739 || Wherefore they deem ~ but the world everlasting.
14328:740-742 || And if to this thou sayest ~ not have come to pass.
14328:746
= Scyld and the golden hall (Beowulf)
hl:3-8
hl:10-15 || I have been told that Elan ~ warrior-Scylfing.
hl:19-28 || , for that he (Cain) had slain Abel
hl:30-43
= The voyage of the Geats (Beowulf)
hl:44-48
hl:50-54
hl:58
hl:60
hl:66-79
hl:82-88 || ; they had themselves observed, ~ ground down their oppressors
hl:90 || I doubt it not ~ flower of the Hrethmen.
hl:92 || feast unpityingly ~ sustenance.
hl:95-99 || Thy father fought ~ oaths to me. || , stained with gore; ~ whom death took off
= A quarrel, a cup, and a long night (Beowulf)
hl:101-126
hl:131
hl:137-139
= The fight in the dark (Beowulf)
hl:141-159 || , rent him undisturbed, ~ his feet and hands || on his shoulder gaped ~ covering burst. || , the [daily-]number of his days
hl:163
hl:181-185
= The mother in the mist (Beowulf)
hl:233-236 || Among the feasters ~ doomed.
hl:238-246 || The terror was less by just ~ prominent on the helmet.
hl:248
hl:251-263 || , proud of her carrion, || , manifest by her meal || ; which may seem a hard ~ helped your every will
hl:265-267 || , blood-stained and turbid
= Under the water (Beowulf)
hl:276-296 || , so that the hard sword clung ~ on the floor she fell || Thereto the shining helmet ~ could ever bite it.
hl:300-309 || ; the sword was already melted ~ who in that place had died
hl:311 || ; toilsomely ~ murderous pole
hl:316-318
= Incline thee not to arrogance (Beowulf)
hl:321-336 || bloody butchered
= The gray king weeps (Beowulf)
hl:338-346
hl:350-352
= The dragon wakes (Beowulf)
hl:411-431
hl:442-444
hl:462-472
= Wiglaf (Beowulf)
hl:474
hl:479-518 || ; he was bathed ~ in streams || The sword of the aged prince ~ by a violent death he died.
= The mound by the sea (Beowulf)
hl:524-529
hl:552-569 || Who should then spoil ~ carried off the costly treasures.
= The tree speaks (The Dream of the Rood)
V15879:235@Lo! choicest ~ rested He there.
= The tree of glory (The Dream of the Rood)
V15879:235@Yet weeping ~ where was His home.
= Cædmon, who could not sing (Bede, Book 4)
38326:613-617
'''
'''RIDDLES
#broouoft Riddle 1
Voiceless is my robe when in villages I dwell,
When I fare the fields, or drive the flood along.
Whiles, my glorious garments and this lofty Lift
Heave me high above the housing place of heroes!
When the Craft of clouds carries me away
Far the folk above, then my fretted feathers
Loudly-rustling sound, lulling hum along,
Sing a sunbright song, when stayed to earth no more,
Over flood and field I'm a spirit faring far.
#broouoft Riddle 2
Many varied voices voice I through my mouth.
Cunning are the notes I sing, and incessantly I change them.
Clear I cry and loud; with the chant within my head;
Holding to my tones, hiding not their sweetness.
I, the Evening-singer old, unto earls I bring
Bliss within the burgs, when I burst along
With a cadenced song. Silent in their dwellings
They are sitting, bending forwards. Say what is my name.
#broouoft Riddle 3
I a weaponed warrior was! Now in pride bedecks me
A young serving man all with silver and fine gold,
With the work of waving gyres! Warriors sometimes kiss me;
Sometimes I to strife of battle, summon with my calling
Willing war-companions! Whiles, the horse doth carry
Me the march-paths over, or the ocean-stallion
Fares the floods with me, flashing in my jewels—
Often times a bower-maiden, all bedecked with armlets,
Filleth up my bosom; whiles, bereft of covers,
I must, hard and headless, (in the houses) lie!
Then, again, hang I, with adornments fretted,
Winsome on the wall where the warriors drink.
Sometimes the folk fighters, as a fair thing on warfaring,
On the back of horses bear me; then bedecked with jewels
Shall I puff with wind from a warrior's breast.
Then, again, to glee feasts I the guests invite
Haughty heroes to the wine—other whiles shall I
With my shouting save from foes what is stolen away,
Make the plundering scather flee. Ask what is my name!
#broouoft Riddle 4
White of throat I am, fallow gray my head;
Fallow are my flanks, and my feet are swift:
Battle-weapons bear I! Bristles on my back,
Like a sow's, stand up: from my cheeks two ears
O'er mine eyes prick up. With my pointed toes
Through the green grass step I! Great is then the grief
Fated to me if a fighter, fierce as death in battle,
Findeth me concealed where I keep the house,—
With my bairns the building . . .
When he comes, that deadly guest,
(Digging) to my doors, death is doomed to them.
So full stoutly must I, with my foreclaws working,
Through the mountain steep make myself a street.
By a hidden way, through the hole of the hillside
Lead my precious ones, my children. Then I shall no more
Fear in anywise war with the Death-whelp.
If the greedy battle-scather in the straitened way
Seeks me on my gang-slot; then he shall not miss
War-mote on the (mark)-path where the fighters meet.
When I rise at last, through the roofing of the hills,
And I furiously deal strokes with my darts of war
On the loathly foes whom I long had fled!
#broouoft Riddle 5
I am all alone, with the iron wounded,
With the sword slashed into, sick of work of battle,
Of the edges weary. Oft I see the slaughter,
Oft the fierceful fighting. Of no comfort ween I,—
So that, in the battle-brattling, help may bring itself to me;
Ere I, with the warriors, have been utterly fordone.
But the heritage of hammers hews adown at me,
Stark of edges, sworded-sharp, of the smiths the handiwork,
On me biting in the burgs! Worse the battle is
I must bear for ever! Not one of the Leechkin,
In the folk-stead, could I find out,
Who with herbs he has then should heal me of my wound!
But the notching on my edges more and more becomes
Through the deadly strokes of swords, in the daylight, in the night.
#sociuoft Riddle 6
A moth ate words;/ to me that seem'd
a curious hap,/ when I that wonder heard,
that the worm had swallow'd/ some man's saying,
a thief in darkness,/ some noble speech, . . .
The stealing guest was not/ in aught the wiser,
who the words had swallow'd.
#broouoft Riddle 7
On the sand I stayed, by the sea-wall near,
All beside the surge-inflowing! Firm I sojourned there,
Where I first was fastened. Only few of men
Watched among the waste where I wonned on the earth.
But the brown-backed billow, at each break of day,
With its water-arms enwrapt me! Little weened I then,
That I ere should speak, in the after days,
Mouthless o'er the mead-bench. . . .
Only for us two, utter boldly there,
Message in my speech, so that other men
Would not be aware of my words to thee.
#sociuoft Riddle 8
Me some enemy/ cut off from life,
of worldly strength deprived me,/ afterwards wetted me,
dip'd me in water,/ again took me thence,
set me in the sun,/ there I was much depriv'd of
the hairs which I had./ A cruel one me then
cut with a knife's edge. . . .
Over the brown brim/ a tree-branch swallow'd
part of the stream,/ came then on me,
departed black of track./ Me then cover'd
a man with skreens,/ conveniently serv'd me,
adorn'd me with gold;/ for me delighted
the curious works of smiths,/ with wire encircled; . . .
If me the sons of men/ will use,
they will be the healthier,/ and the more victorious,
with hearts the keener,/ and in mind the kinder,
in soul the wiser,/ will have of friends the more,
dear and near,/ true and good,
excellent and faithful, . . .
and them with love/ in their embraces firmly clasp.
Find out what I am call'd/ for use to men.
My name is great, . . ./ and holy itself.
'''
