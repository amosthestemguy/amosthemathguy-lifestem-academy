# Makes tragedy.js, chosen parts of five Greek tragedies and of Aristotle's Poetics, for readers of 14 and 15. All the translations are in the public domain.
# python3 tragedy.py 31.txt 8714.txt 8604.txt 1974.txt    (plain text files from Project Gutenberg)
#   31 Oedipus the King and Antigone, by Sophocles, translated by F. Storr (1912)    8714 The Persians, by Aeschylus, translated by E. D. A. Morshead
#   8604 The House of Atreus (Agamemnon and The Furies), by Aeschylus, translated by E. D. A. Morshead    1974 The Poetics, by Aristotle, translated by S. H. Butcher
# Every cut inside a speech is marked " . . . ". A line with only ". . ." means that whole speeches are left out there. No word is added.
# Left out on purpose: the way each suicide is done, the blinding, talk of the marriage of Oedipus beyond the plain fact, the worst battle wounds, and lines that wish for death. The lessons say so.
# Taken off: the labels (Str. 1), (Ant. 1), the two footnote numbers and the lines under single words. FIX mends slips of the Gutenberg typing of Storr; each was checked against scans of the printed books at archive.org (sophoclesstor01sophuoft, sophocleswitheng01soph; houseofatreusbei00aesciala; suppliantmaidens00aesc; poeticsofaristo00aris).
import re,json,sys
FIX='''_Ye_are_bound_to_tell_=Ye are bound to tell|_The_King,_ye_cannot_hide_it;=The King, ye cannot hide it;|the due of Heaven\n=the due of Heaven.\n|the spear-point\n  well.=the spear-point well.|all wert\n  held!=all wert held!|Them will I chose=Them will I choose|found1=found|thine.2=thine.|If men to man and guards to guard them tail.=If men to man and guards to guard them fail.|But one escape, who=But one escaped, who|wind bird’s=wild bird’s|wouldst thou goad me on?=or wouldst thou goad me on?|unwitting in thy shame=unwitting of thy shame|striken=stricken|shall henceforward endless=shall see henceforward endless|I know not thou wouldst=I knew not thou wouldst|prolong the span of life=prolong my span of life|What’s mean’st=What mean’st|If so he thou knowest=If so he says thou knowest|unjust suspicious=unjust suspicions|were thou wast=ere thou wast|Mehtinks=Methinks|higher claim that thou=higher claim than thou|not true son=no true son|be not bade plain=be not made plain|Then let I no more=Then let it no more|death lights out darkness=death lights our darkness|I trove abroad=I throve abroad|Is the same of whom=Is he the same of whom|the herdsman who we=the herdsman whom we|thou mast then=thou must then|What didst thou give it then=Why didst thou give it then|incestuously, triply=incestuous, triply|he who must abhorred=he who most abhorred|I have bee proved=I have been proved|bold wooers who=bold wooer who|With the it rests=With thee it rests|I know ’twas so, and=I knew ’twas so, and|ever dawn upon=ever dawned upon|To earthy from=To earth from|great Area=great Ares|festal should=festal shout|righted one again=righted once again|flight thought=flight of thought|kept he fellow=kept his fellow|Does thou plead=Dost thou plead|Bring forth the older=Bring forth the other|Where they not gagged=Were they not gagged|terror, Manifold=terror. Manifold|good and evil fare alive=good and evil fare alike|the dead if thou must=the dead if love thou must|flits about never=flits about on never|Learning may fixed=Learning my fixed|loving goverance=loving governance|But small and great=Both small and great|yield to title=yield no tittle|have dulled wits=have dulled my wits|And deemed not=And deem not|father’s guild=father’s guilt|Religion has her chains=Religion has her claims|From with these=For with these|all more miserable=all most miserable|Why tidings=What tidings|if I promise gain=if it promise gain|Like anchors=Like archers|are leagues to=are leagued to|craven’s vaulted=cavern’s vaulted|His past endure=Ills past endure|turn I know now;=turn I know not;|pray thee, but not stubborn=pray thee, be not stubborn|A home distant=A home far distant|And alien midst=An alien midst|Does claim me too=Dost claim me too|Yea, and it is that proves=Yea, this it is that proves|Apollo, friend, Apollo=Apollo, friends, Apollo|rise once more\n\nThe great=rise once more\nThe great'''
FIX=[x.split('=') for x in FIX.split('|')]
NAMES='OEDIPUS|PRIEST|CREON|CHORUS|TEIRESIAS|JOCASTA|MESSENGER|HERDSMAN|SECOND MESSENGER|ANTIGONE|ISMENE|GUARD|HAEMON|EURYDICE|ATOSSA|GHOST OF DARIUS|XERXES|ATHENA|ORESTES|OSESTES|APOLLO|CLYTEMNESTRA|_A Watchman_|A HERALD'
def play(f,a,b,fix=()):
    t=open(f,encoding='utf-8-sig').read().replace('\r','');t=t[t.index('*** START'):t.index('*** END')]
    i=-1
    for _ in range(a[1]):i=t.index(a[0],i+1)
    t=t[i:t.index(b,i+10) if b else None]
    for x,y in fix:t=t.replace(x,y)
    out=[]
    for l in t.split('\n'):
        s=l.strip();m=re.fullmatch(rf'({NAMES})\.?(?: \(_?(.*?)_?\))?',s)
        if m:
            w=m[1].strip('_').replace('OSESTES','ORESTES').title().replace(' Of ',' of ');out.append([w,'']);
            if m[2]:out[-1][1]='[To '+m[2].replace('to ','',1)+']\n' if m[2].startswith('to ') else '['+m[2]+']\n'
            continue
        if re.fullmatch(r'\((Str|Ant)\.? ?\d?\.?\)\.?',s):l=''
        if re.match(r'\[(?!None)|_The [Ss]cene|[ ]?Enter |Re-enter |The GHOST',s):       # a stage direction stands alone
            out.append(['',s.replace('_','')]);continue
        if not out:out.append(['',''])
        if out[-1][0]=='' and out[-1][1]:
            if out[-1][1][0]=='[' and ']' not in out[-1][1]:out[-1][1]+=' '+s.replace('_','') if s else ']';continue
            if out[-1][1][0]=='[':
                if not s:continue
                out.append(['',''])
        out[-1][1]+=l.replace('_','').rstrip()+'\n'
    return [[w,re.sub(r'\n{2,}','\n\n',x).strip('\n')] for w,x in out if x.strip()]

# "= title" starts a part. "O:5" or "O:5-9" takes speeches 5 to 9 of the play O (python3 tragedy.py ... list prints the numbers).
# After ||: "a ~ b" is a piece to cut out of those speeches, from words a to words b, both cut. "+ a ~ b" is a piece to keep, and everything outside the kept pieces of that speech is cut.
CUT='''= Fire on the mountains (Agamemnon)
G:0-2 || My master’s dice ~ lucky flame!
G:4 || + ’Tis Zeus alone who shows ~ above the sky!
G:5-23 || Goaded by restless ~ and her shrines; || So shall the spoilers not in turn be spoiled.
= The queen’s dream, and the messenger (The Persians)
P:0 || + Away unto the Grecian land ~ News to our city from afar! || + Gone are they, gone ~ at their delay!
P:4 || Such was my vision ~ it be to hear!
P:6-23 || Loyal thou that ~ lineage well.
P:35-37
P:39-46 || And hacked and hewed ~ dying men, || No beach nor reef ~ corpses strewn,
= The king who chained the sea (The Persians)
P:62-65
P:67-77 || who didst couch with me of old
P:93-104 || Over the folk a Mede ~ set for this. || So deep shall lie ~ Plataea’s field!
P:109-112 || Oh God! I would ~ Fate’s command!
P:132-141
P:148-151
P:189
= A man on the run (The Furies)
F:0-1
F:2-3 || + It may not be! ~ For aye indelible! || + And thou and whatsoe’er ~ Recordeth it for ever.
F:4 || + I, schooled in many ~ Commands the same.
F:6-19 || As by Scamander’s ~ speeds a car.
F:20-30 || Lo, the law stands ~ speak away that fear. || enwound and slain ~ laver ran.
= Twelve citizens vote (The Furies)
F:32-33
F:35-41
F:44-47
F:51-56
F:59-60
F:67-72 || Where camped of old ~ even Ares’ Hill.
F:84-91 || or strangling cords. || For me no mother ~ of her home; and
F:92 || + O Pallas, light and safety ~ I wandered;
F:93-94 || + Woe on you, younger gods! ~ heavily my wrath || + Venom of vengeance ~ As I have suffered;
F:101-111
F:120-121
= The plague, and the promise (Oedipus the King)
O:0-5
O:7-34
= “Thou art the man” (Oedipus the King)
O:38-109 || nor teeming increase of the womb, || his bed, his wife, ~ swooped down upon him), || , when thou hast found ~ in one line. || And of the children ~ assassin of his sire.
= The king turns on his friend (Oedipus the King)
O:111-156
O:158-187
= The place where three roads meet (Oedipus the King)
O:197-240 || Woes, lamentations ~ behold, || Yea with these hands ~ him I slew.
O:241 || + My lot be still to lead ~ on him I wait.
= Good news from Corinth (Oedipus the King)
O:242-271
O:273-342 || This wedlock ~ lives most at ease. || mate with mine own mother, and
= The herdsman speaks (Oedipus the King)
O:343-344
O:346-403 || A parricide ~ triply cursed! || Thy cradle was ~ such a wrong? || The son and sire commingled in one bed.
= The blind king and his daughters (Oedipus the King)
O:404-409 || The worst to bear are self-inflicted wounds. || And all the horror ~ lady’s woe. || When in her frenzy ~ man and wife.
O:411-416 || his mother’s—
O:418-422 || How, How, could I longer ~ delight?
O:428 || + O Polybus, O Corinth ~ root and fruit. || + Come hither, deign ~ I can share.
O:429-459 || My tomb predestined ~ awful doom. || Lack-luster sockets ~ whom he sprang. || For what of infamy ~ cast at you.
= Two sisters before dawn (Antigone)
A:0-29 || Think of his mother-wife ~ twined to death || How sweet to die ~ love’s embrace—
= The king’s first law (Antigone)
A:30 || + Sunbeam, of all ~ fountain shone, || + Seven captains at our ~ slain by brother.
A:31-65 || Hanged on a cross ~ of this outrage.
= “I knew, all knew” (Antigone)
A:66-105 || No lottery this time; ~ treasure-trove. || And bared the clammy body. ~ stench, || and if death ~ but blissful; for
A:106-107
A:109-132
A:138-141
= A son speaks to his father (Antigone)
A:143-188 || And her embraces ~ with the dead.
= Too late to be sorry? (Antigone)
A:190
A:194 || + Alack, alack! ~ to my face? || + Was ever fate ~ and the dead.
A:197-200 || What is the law I call ~ born for me. || And marriage-bed ~ motherhood,
A:203-206
A:208-217 || and from the thigh ~ thigh bones bare. || Gorged with ~ human gore.
A:218
A:235-247
= The end of the house of Creon (Antigone)
A:249-262 || for a life ~ living death. || , gnawn and mauled, || I saw the maiden ~ halls of Death:
A:263-271
A:272-276
A:278-279 || Beside the altar ~ but erst
A:281
A:284
A:290-291
= What a tragedy is (Poetics, chapters 4 and 6)
T:4 || + First, the instinct of imitation ~ things imitated. || + Aeschylus first introduced ~ added scene-painting.
T:6 || + Tragedy, then, is an imitation ~ purgation of these emotions.
T:6 || + Every Tragedy, therefore, must have ~ Spectacle, Song.
T:6 || + But most important of all ~ is the chief thing of all.
T:6 || + The Plot, then, is the first ~ outline of a portrait. || + Character is that which reveals ~ chooses or avoids. || + The Spectacle has, indeed, ~ that of the poet.
= The turn and the discovery (Poetics, chapters 7, 9, 10 and 11)
T:7 || + A whole is that which has ~ conform to these principles.
T:9 || + It is, moreover, evident ~ history the particular.
T:9 || + Of all plots and actions ~ probable or necessary sequence. || + The tragic wonder ~ mere chance.
T:10 || + Plots are either Simple ~ or by both.
T:11 || + Reversal of the Situation ~ the opposite effect. || + Recognition, as the name ~ as in the Oedipus.
= The hero who is like us (Poetics, chapters 13, 14 and 15)
T:13 || + A perfect tragedy should, ~ men of such families. || + The change of fortune should ~ better rather than worse.
T:14 || + Fear and pity may be ~ the story of the Oedipus. || + But when the tragic incident ~ looked for by the poet.
T:15 || + In respect of Character ~ if the purpose is good. || + Thirdly, character must be true to life || + Thus a person of a given ~ probable sequence.
'''
def poetics(f):
    t=open(f,encoding='utf-8-sig').read().replace('\r','');t=t[t.index('*** START'):t.index('*** END')];R=dict(zip('IV VI VII IX X XI XIII XIV XV'.split(),(4,6,7,9,10,11,13,14,15)));out={}
    p=re.split(r'\n([IVXL]+)\n',t)
    for a,b in zip(p[1::2],p[2::2]):
        if a in R:out[R[a]]=['',re.sub(r'\s+',' ',b.replace('--','—')).replace('will thee be greater','will then be greater').replace('the change, of fortune','the change of fortune').replace('good and just,-yet','good and just,—yet').replace("'episodic'",'‘episodic’').replace("'epeisodic'",'‘epeisodic’').replace("'",'’').strip()]
    return out
def load(a):
    o,p,f,b=a
    return {'O':play(o,('Suppliants of all ages',1),'FOOTNOTES',FIX),'A':play(o,('\nANTIGONE\n\n',2),None,FIX),'P':play(p,('  Away unto the Grecian',1),'THE SEVEN AGAINST THEBES\n',FIX),'F':play(f,('The scene changes to Athens',1),None,FIX),'G':play(f,('_A Watchman_',1),'THE LIBATION-BEARERS',FIX),'T':poetics(b)}
def find(p,c):
    x,_,y=c.partition(' ~ ');g=lambda z:r'\s+'.join(map(re.escape,z.split()))
    m=re.search(g(x),p)
    if not m:return None
    n=re.compile(g(y or x)).search(p,m.start());assert n,('not found',y)
    return m.start(),n.end()
def dots(a,b):                                  # joins two pieces with the mark of a cut, and keeps the line break of the verse
    a=a.rstrip();nl='\n' if b[:1]=='\n' or b[:1].strip()=='' and '\n' in b[:len(b)-len(b.lstrip())] else ' ';b=b.strip('\n ') if b.strip() else ''
    return (a+' . . .' if a else '. . .')+(nl+b if b else '')
def main(P):
    S={};N=[];n=0
    for l in CUT.strip().split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        r,*cuts=l.split(' || ');k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2]);used=set();keep=[c[2:] for c in cuts if c[0]=='+'];cuts=[c for c in cuts if c[0]!='+']
        if last is not None and (k!=last[0] or a!=last[1]+1):S[n].append([0,'. . .'])
        last=(k,z);who=''
        for i in range(a,z+1):
            w,p=P[k][i];p=p.replace('(To MESS','(To MESS')
            if k=='A' and i in (0,):w=''
            if k=='A' and i==240:w='Creon'                     # Gutenberg gives this line to the Chorus; in the printed book it is Creon’s
            stage=bool(re.match(r'Enter |ANTIGONE and|The GHOST|The scene|Suppliants|\[[^\]]*\]?$',p.strip()))
            if stage:w='';p='['+re.sub(r'\s+',' ',p.strip().strip('[]'))+']'
            w=w or (who if not stage else '');who=w or who
            if k=='O' and i==157:continue
            K=[(find(p,c),c) for c in keep];K=[x for x in K if x[0]]
            if K:
                q='';e=0
                for (x,y),c in K:
                    used.add(c);assert x>=e,c;gap=p[e:x].strip();piece=p[x:y];q=(dots(q,('\n' if '\n' in p[e:x] else '')+piece) if gap else q+p[e:x]+piece);e=y
                p=dots(q,'') if p[e:].strip(' ”’') else q+p[e:]
            for c in cuts:
                m=find(p,c)
                if m:used.add(c);p=dots(p[:m[0]],p[m[1]:])
            p='\n'.join(re.sub(r' {2,}',' ',y).strip() for y in p.split('\n'));p=re.sub(r'(?<!\S)\. \. \.(?:\s+\. \. \.)+(?!\S)','. . .',p);p=re.sub(r'\. \. \. ([,;:!?”’])',r'. . .\1',p)
            q=p.split('\n\n')
            for j,y in enumerate(q):
                v=0 if stage or k=='T' else 1
                S[n].append([v,y]+([w] if w and j==0 else []))
        for c in cuts+keep:
            if c not in used:print('NOT USED',l[:12],c)
    for v in S.values():
        i=0
        while i<len(v):
            if v[i][1]=='. . .' and (i==0 or i+1==len(v) or v[i-1][1].endswith('. . .') or v[i+1][1].startswith('. . .')):v.pop(i)
            else:i+=1
    raw=' '.join(re.findall(r"[\w’]+",' '.join(x[1] for q in P.values() for x in (q.values() if type(q) is dict else q))))      # check: every piece between two marks is in the source, word for word
    for k,v in S.items():
        for x in v:
            for y in x[1].split('. . .'):assert ' '.join(re.findall(r"[\w’]+",y)) in raw,(k,y[:90])
            m=re.search(r'\b(noose|hang|hanged|womb|bed|incest\w*|dice|gore|strangled|begat|seed|corpses|trulls)\b',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-50):m.end()+30].replace('\n',' / '))
    open('tragedy.js','w',encoding='utf-8').write('// Chosen parts of Agamemnon, The Persians, The Furies, Oedipus the King, Antigone and the Poetics, in translations by Morshead, Storr and Butcher. Public domain. Made by days/tragedy.py\nTEXTS.tragedy='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
    print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':
    P=load(sys.argv[1:5])
    if sys.argv[5:]==['list']:
        for k,q in P.items():
            for i,(w,x) in (q.items() if type(q) is dict else enumerate(q)):print(k,i,w,'|',x[:60].replace('\n',' / '))
    else:main(P)
