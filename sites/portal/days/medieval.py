# Makes medieval.js, chosen parts of early medieval books in old public domain translations:
#   3296 Augustine, Confessions, translated by E. B. Pusey (1838) | 14328 Boethius, The Consolation of Philosophy, translated by H. R. James (1897)
#   beowulf00tink Beowulf, translated into prose by Chauncey Brewster Tinker (1902, revised 1912), scanned text from archive.org/details/beowulf00tink
#   15879 The Dream of the Rood, translated by James M. Garnett (1901) | 38326 Bede, Ecclesiastical History, translated by A. M. Sellar (1907)
#   31172 Riddles from Old English Poems, translated by Cosette Faust and Stith Thompson (1918)        The numbers are Project Gutenberg book numbers.
# python3 medieval.py <folder with those .txt files>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs or lines are left out there. No word is added or changed, except two slips in the Gutenberg copies of Boethius and Augustine (SLIP below).
# Taken out without a mark: footnotes and their numbers or letters, line numbers, chapter headings, and the titles that give away the riddles. Added: the labels in bold (Song, Riddle).
# The scan of Beowulf has reading errors (GrendePs for Grendel's). They are put right in FIX below, word by word. Hyphens lost or added at the ends of lines are also put right there.
# Left out on purpose: sexual matters, the worst of the blood, and lines in which grief speaks of hating life. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
SLIP=lambda t:t.replace("greed Alva's makes",'greed always makes').replace('nor for often years\nand more','nor for ten years\nand more')        # slips in the Gutenberg copies; the printed book of 1897 reads always; Augustine's Latin says ten years
V={k:[x for x in re.split(r'\n\s*\n',SLIP(body(k))) if x.strip()] for k in '3296 14328 15879 38326 31172'.split()}       # paragraphs with their lines
B={k:[flat(x) for x in v] for k,v in V.items()}
# --- Beowulf: from the scan to paragraphs
FIX='''heartsickening=heart-sickening|Ecg- theow=Ecgtheow|past2=past|man. can=man can|battle- weapons=battle-weapons|people* serve=people serve|fatherin-law=father-in-law|GrendePs=Grendel's|man wTho=man who|splendid warharness=splendid war-harness|foamynecked=foamy-necked|shieldbearers=shield-bearers|shieldwarrior=shield-warrior|tablecompanions=table-companions|terror of GrendeL=terror of Grendel.|boldness Make=boldness. Make|undertaken jn=undertaken in|defence of thw=defence of the|I seeded that=I settled that|treasures x to=treasures to|warn riors=warriors|stouthearted=stout-hearted|oceanstreams=ocean-streams|goldadorned=gold-adorned|could J descry=could descry|mnd-swept=wind-swept|H582-609] BEOWULF ==|whales.^=whales.|Spear- Danes=Spear-Danes|meaddrinking=mead-drinking|grayhaired=gray-haired|meadhall=mead-hall|hand- grip=hand-grip|firehardened=fire-hardened|fenbanks=fen-banks|battleshields=battle-shields|its windswept=its wind-swept|armor ■ —=armor —|towering .helm=towering helm|hammerforged=hammer-forged|Ring- Danes=Ring-Danes|fear wras=fear was|^Eschere=Æschere|/Eschere=Æschere|^Elfhere=Ælfhere|desires. s "I=desires. "I|vOne of=One of|hang- groves=hang groves|dursts not=durst not|handwoven=hand-woven|weaponsmith=weapon-smith|battlesark=battle-sark|shewolf=she-wolf|ringbones=ring-bones|of this worlds=of this world.|valiant - BEOWULF [1626-1650] band=valiant band|fiercehearted=fierce-hearted|our hearts desire=our hearts' desire|Sea- Geats=Sea-Geats|treasureprince=treasure-prince|Beowulf x of=Beowulf of|people x went=people went|arm; l sorrow=arm; sorrow|Ecglaf l bear=Ecglaf bear|bath; l the=bath; the|mound l kept=mound kept|venomous 1 dragon=venomous dragon|a certain man x angered=a certain man angered|invader; x . . . just=invader; . . . just|filled, with=filled with|ut' terly=utterly|warking=war-king|wideflying=wide-flying|boastful wrords=boastful words|if I knewT=if I knew|chance wras=chance was|X17 mound=mound|warsword=war-sword|heirloom wreaken=heirloom weaken|mead iu I2Q hall=mead in hall|spearmen=spear-men|helm-bearers ;=helm-bearers;|Weders* king=Weders' king|in common.,,=in common."|BeOwulf=Beowulf|firedragon=fire-dragon|warleader=war-leader|await wThat=await what|awaited wThat=awaited what|mailshirt=mail-shirt|balefire=bale-fire|the Almighty.' '=the Almighty."|woodsmoke=wood-smoke|bondage. — > Heaven=bondage. Heaven|warharness=war-harness|Weder * people=Weder people|as of old * the=as of old the|deadly hate * is=deadly hate is|call it ' Beowulf's Mound.' "=call it 'Beowulf's Mound.'"|victorious 2 king=victorious king|Hrethel * had=Hrethel had|breastadornments=breast-adornments|speech at even1;=speech at even;|treasure of his speech :=treasure of his speech:|deed. Death x is=deed. Death is|Almighty.1 ,=Almighty.|swallowed up the warrior, It=swallowed up the warrior. It|life of shame !=life of shame!'''
def tinker():
    T=re.sub(' +',' ',rd('beowulf00tink')).split('\n');T=T[next(i for i,l in enumerate(T) if l.strip()=='PROLOGUE'):];o=[];f=False
    for l in T:         # page heads, page numbers and footnotes go out
        t=l.strip()
        if re.fullmatch(r'(\[.*\] ?)?BEOWULF( ?\[.*\])?|\[.*\]|\d{1,3}',t):f=False;o.append('@');continue
        if re.match(r'[1-9] [A-Z"\'‘“]',t):f=True
        if f:
            if not t:o.append('')
            continue
        o.append(t)
    T=re.sub(r'\n\s*@\s*\n(\s*@?\s*\n)*','\n@\n','\n'.join(o))
    T=re.sub(r'([^\n]*)\n+@\n+',lambda m:m[1]+('\n\n' if re.search(r'[.!?”"\'’]$',m[1]) else '\n'),T)
    T=re.sub(r'(\w)- ?\n(?=[a-z])',r'\1',T)
    P=[flat(p) for p in re.split(r'\n\s*\n',T) if flat(p)]
    for a,z in ((16,17),(32,42),(67,68),(76,79),(171,172),(196,218),(318,319),(326,327),(386,392),(407,410)):P[a-1]=' '.join(P[a-1:z])          # paragraphs broken by the scan
    P[16-1]=P[16-1].replace('the IS track','the track')
    P[406]=P[406].split(' INDEX OF')[0]
    for i in range(len(P)):
        for x in FIX.split('|'):
            a,b=x.split('==') if '==' in x else x.split('=',1);P[i]=P[i].replace(a,b)
        P[i]=re.sub(r'(?<=[A-Za-z,.;:!?"—]) ?\d(?=[\s,.;:!?"—)]|$)','',P[i])
    return ['']+P
B['tk']=tinker()
def clean(n,p):
    p=re.sub(r'\[[A-Z0-9]{1,2}\]|\(\d{3}\)','',p).replace('_','')
    p=p.replace('--','—');p=re.sub(r' ?— ?','—',p)
    p=re.sub(r'(^|[\s(—“‘])"\s?',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'(?=[A-Z“])",r'\1‘',p)
    if n=='14328':p=re.sub(r"(?<=[ (—])'(?!tis|twas|gins|scaped|gainst)(?=[a-z])",'‘',p)
    return p.replace("'",'’')
def verse(n,p):
    L=[re.sub(r'^\d+\s+','',l.rstrip()) for l in p.split('\n') if l.strip()]
    if n=='15879':L=[re.sub(r'\s{3,}\d+$','',l) for l in L]
    if n=='31172':
        o=[]
        for l in L:
            if re.match(r'\s{12,}\S',l) and o:o[-1]+=' '+l.strip()
            else:o.append(l)
        L=o
    L=[flat(clean(n,l)) for l in L]
    if n=='14328':L=[re.sub(r'^\’(?=[A-Z])','‘',l) for l in L]
    if n=='15879':L=[re.sub(r' ?\[\d+\]','',l).replace('[voice]','[voice]') for l in L]
    return '\n'.join(re.sub(r'‘(?=(?:Gainst|Twas) )','’',re.sub(r'\[\]|\s+([,;:.])',r'\1',l)) for l in L)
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
        if last and (k,a)!=(last[0],last[1]+1) and not lab:S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            if k=='tk' and (i==17 or B[k][i]=='XXXVIII' or B[k][i].startswith('Beowulf beholdeth the treasure')):continue      # already joined to 16, or a chapter heading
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
            if k=='tk' and i in (186,196,316):S[n][-1][1]+=' '+flat(p);continue      # one paragraph in the book, broken by the end of a page
            if k=='tk' and i==145:S[n]+=[[0,flat(q)] for q in re.split(r'(?<=all your desires\.) ',p)];continue      # two paragraphs in the book
            S[n].append([0,flat(p)]+([who] if who else []))
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:14],c)
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join([' '.join(W(' '.join(clean(k,p) for p in v))) for k,v in B.items()]+[' '.join(W(' '.join(verse(k,p) for p in V[k]))) for k in ('15879','31172')])      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in re.split(r'\. \. \.',x[1]):assert ' '.join(W(y)) in raw,(k,y[:90])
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
tk:3-6
tk:10-12 || , and Halga the Good; ~ brave Scylfing || Yet it awaited ~ deadly strife. 
tk:15-22
= The voyage of the Geats (Beowulf)
tk:25
tk:27-29
tk:32
tk:43
tk:48-50
tk:53-55 || They had themselves beheld ~ foe in pieces. || Thou shalt have no need ~ sustenance of my body.
tk:58-59 || Thy father fought ~ oaths to me. || , the benches reeking ~ drenched in blood
= A quarrel, a cup, and a long night (Beowulf)
tk:60
tk:63-67
tk:69-71
tk:74-76
= The fight in the dark (Beowulf)
tk:82-85 || , rent him in pieces ~ hands and feet
tk:88-89 || Upon his shoulder ~ rent apart.
tk:93
tk:103-105
= The mother in the mist (Beowulf)
tk:134 || Receive with joy ~ I will be mindful of thy reward. || Be, while thou livest, ~ do as I bid ye.
tk:135-136
tk:141 || But he had found at Heorot ~ abode of death. || But the fear was less ~ foeman’s helmet. || All in its gore ~ lives of friends.
tk:144-146
tk:149-151 || for there upon the sea-cliff ~ the people gazed.
= Under the water (Beowulf)
tk:153 || Moreover, the white helmet ~ could bite it.
tk:154 || Surely when the son ~ armed him for the fight.
tk:157-161
tk:164 || , breaking the ring-bones; the blade drove right through her doomed body,
tk:167-171
tk:173 || They bore away the head ~ gold-hall. || And Grendel’s head ~ and to queen.
tk:176
= Keep thee from pride (Beowulf)
tk:177-187
= The gray king weeps (Beowulf)
tk:188-192
tk:195-196
tk:219-220
= The dragon wakes (Beowulf)
tk:264-265 || by reason of the crash ~ in war—after that,
tk:268-274
tk:277-280
tk:285-286
tk:315-318
tk:320-321
= Wiglaf (Beowulf)
tk:324-326 || This was known among men ~ hence from life.
tk:328-330 || He was all wetted ~ in streams.
tk:333-343
= The mound by the sea (Beowulf)
tk:348-349
tk:395-401 || , saying: “Now shall fire ~ sped the barb.” || And when the men had seen ~ borne out thence. || For the mighty princes, ~ grace of the Almighty.
tk:404-407
= The tree speaks (The Dream of the Rood)
V15879:235@Lo! choicest ~ rested He there.
= The tree of glory (The Dream of the Rood)
V15879:235@Yet weeping ~ where was His home.
= Cædmon, who could not sing (Bede, Book 4)
38326:613-617
= Eight riddles (from the Exeter Book)
V31172:222 Riddle 1
V31172:224 Riddle 2
V31172:226 Riddle 3
V31172:229 Riddle 4
V31172:220 Riddle 5
V31172:239 Riddle 6
V31172:241 Riddle 7
V31172:234 Riddle 8
'''
