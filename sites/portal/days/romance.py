# Makes romance.js, chosen parts of five medieval romances and songs, all in the public domain in the United States. All but the Cid are Project Gutenberg plain texts:
#   14019 The Song of Roland, translated by John O'Hagan (1880; this text is the Harvard Classics reprint of 1910)
#   cu31924026395719 The Poem of the Cid, translated partly into verse and partly into prose by John Ormsby (1879), scanned text from archive.org/details/cu31924026395719. The poem is also called The Lay of the Cid.
#   831 Yvain, from Four Arthurian Romances by Chretien de Troyes, translated by W. W. Comfort (1914)
#   66084 Sir Gawain and the Green Knight, retold in modern prose by Jessie L. Weston (London: David Nutt, 1898)
#   1251 and 1252 Le Morte d'Arthur, volumes 1 and 2, by Sir Thomas Malory (Caxton's text of 1485, spelling modernized)
# python3 romance.py <folder with those .txt files>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that lines or whole paragraphs are left out there. No word is added or changed, except the printing slips listed in SLIPS.
# The scan of the Cid has many reading errors (sasking for asking). They are put right in CIDFIX, word by word; doubtful places were compared with a second scan. Lost accents are put back (Doña, Muñoz). Ormsby prints speech in single quotation marks, and so do we. NOTES lists his footnotes, which are taken out.
# Taken out without a mark: footnotes and their numbers, verse numbers, stanza numbers and chapter headings. Very long paragraphs of Yvain and Malory are divided, so that they are easier to read on a screen.
# Left out on purpose: the worst wounds, torture and executions; insults to Muslims and to Jews that are not needed for the story; the beating of the Cid's daughters; a sneer at preachers in Yvain; the bedroom scenes in Gawain, except words about honor and courtesy;
# Lancelot's love affair with the queen; lines that make death look better than life. The lessons say so where it matters.
import re,json,sys,os
SLIPS={'14019':[("Chistians'","Christians'")],
  '831':[('one of those." said my lord Gawain','one of those," said my lord Gawain'),('blows you have I struck','blows you have struck')],
  '66084':[('“Gramercy!” quote Gawain','“Gramercy!” quoth Gawain')],'1251':[('should fail you Sir, said','should fail you. Sir, said')],'1252':[]}
def text(n):
    t=open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
    for a,b in SLIPS[n]:
        assert a in t,(n,a);t=t.replace(a,b)
    return t
RAW={n:text(n) for n in SLIPS}
def paras(n):
    t=RAW[n];t=t[t.index('*** START'):t.index('*** END')]
    return [re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]
P={n:paras(n) for n in ('831','66084','1251','1252')}
L={n:RAW[n].split('\n') for n in ('14019',)}
def quotes(p):      # straight quotation marks become curly ones, and -- becomes a dash
    p=p.replace('_','');p=re.sub(r' ?-- ?','—',p)
    p=re.sub(r'(^|[\s(—“‘])"(?=\S)',r'\1“',p);p=p.replace('"','”')
    p=re.sub(r"(^|[\s(—“])'(?=(?:Tis|Twas|Twere|Neath|Twixt|Gainst|Tisn|tis|twas|twere|neath|gainst|twixt|scaped?|venged)\b)",r'\1’',p)
    p=re.sub(r"(^|[\s(—“])'",r'\1‘',p).replace("'",'’')
    return p
def clean(n,p):
    if n=='831':p=re.sub(r'^\(Vv\. [^)]*\) ','',p)
    if n in('831','66084'):p=re.sub(r' ?\[\d+\]','',p)
    return re.sub(r'\s+',' ',quotes(p)).strip()
def pieces(p,big=170):      # divides a very long paragraph after a full stop where no quotation is open
    out=[];cur='';o=0
    for s in re.split(r'(?<=[.!?”]) (?=[A-Z“])',p):
        if cur and o==0 and len(cur.split())+len(s.split())>big and not cur.endswith((',',',”')):out.append(cur);cur=s
        else:cur=(cur+' '+s).strip()
        o+=s.count('“')-s.count('”')
    return out+[cur]
# --- The Cid: from the scan to clean lines. In NOTES and in CIDFIX "/" is the end of a line.
def cid():
    T=[re.sub(r'\s+',' ',l).strip() for l in open(os.path.join(sys.argv[1],'cu31924026395719.txt'),encoding='utf-8')];T=[l for l in T if l]
    T=T[next(i for i,l in enumerate(T) if l.startswith('With tearful eyes he turned')):]
    T=[l for l in T if not re.fullmatch(HEADS,l)];t='\n'.join(T)
    for x in NOTES.split('\n'):
        a,b=x.split(' ~ ');i=t.index(a);j=t.index(b,i)+len(b);t=t[:i]+t[j:].lstrip('\n')
    t=re.sub(r'\n +','\n',re.sub(' +',' ',re.sub(r'[\\/|^■•\[\]*]','',t)))
    for x in CIDFIX.split('\n'):
        a,b=x.replace('/','\n').split('=',1);assert a in t,('CIDFIX not used',a);t=t.replace(a,b)
    return t
HEADS=r"""[-\W\dIiosTAZt]{0,7}T?[AZH]?[AZi:HE]{0,3}:? ?(?:CID|OID)\W*[ .\-\dIiom/l&^¥t]{0,6}|[A-Z] ?\d?|\W+"""
NOTES='''' Bivar, now a small hamlet ~ claimed by the bringer of
news. Alvar Fanez (or Fernandez) ~ taking of Almeria.
■■ The Cid's town house ~ modern
' The Glera is ~ river flows.
' The monastery of San Pedro ~ Cid and Ximena.
' Spinar de Can — probably ~ Old from New Castile.
'. The chief river of Valencia ~ he helped to raise.
' For Count Garcia Ordonez ~ from the very com
' Literally, ' the web of my heart ~ del corazon.'
' 'UnMoro latinadc' ~ found there now.
^ ' The good Emperor ' was ~ from the railway station.
' ' Crespo de Granon.' ~ individual.
« ' Dumb Peter,'—' Pero Mudo.' ~ Mudo.'
^ ' Lengua sin manos ~ fablar? '
' As has been already said, this is an error ~ names of the envoys.
' In several instances the lines ~ original.'''
CIDFIX='''Bivar ' the crow=Bivar the crow
Ruy Diaz=Ruy Díaz
RuyDiaz=Ruy Díaz
Alvar/Fanez=Alvar/Fáñez
dismounted/-/and=dismounted/and
Alvar Fanez=Alvar Fáñez
Dona =Doña 
Doiia =Doña 
Dpfia =Doña 
Garcfa=García
Garcia=García
Muiioz=Muñoz
Ordonez ' was=Ordoñez was
Pena Cadiella=Peña Cadiella
goods,, his=goods, his
- ' A worthy=' A worthy
forfli=forth
spurred,/date./=spurred,/
stroke,- '=stroke; '
he who grt_oii_the- sword- in -a/good hour=he who girt on the sword in a/good hour
around him, pft3iea"Tiis~teht/there=around him, pitched his tent/there
of ityhe rode=of it, he rode
lost, fro-morrow=lost. To-morrow
cavaUers=cavaliers
sasking=asking
weiitto San=went to San
Pfedro=Pedro
church, J=church,
torn away./Even=torn away,/Even
favpur=favour
good hour bom=good hour born
they holdj=they hold,
the.loyal=the loyal
'and had made=and had made
the/loors=the/Moors
to brmg=to bring
' Be/f silent=' Be/silent
he/(gave=he/gave
from/jthe=from/the
they/shou ld=they/should
Carrion/sS3 between=Carrion/said between
importance. _ It=importance. It
led forth'/Babieca=led forth/Babieca
and' fondly=and fondly
jnto=into
thte=the
neath 'the=neath the
neyer=never
and/me/Toui/in=and/in
to/tEeTJalace=to/the palace
but/55und=but/found
''Ye give=' Ye give
strong and—swifiaQdraiment=strong and swift, and raiment
Golada and Tizoij=Colada and Tizon
knightly fashion."=knightly fashion.
andTn=and in
my heart.' Let=my heart. Let
Huerta. ,=Huerta.
these/( marriages=these/marriages
given/fco=given/to
by/Jolina=by/Molina
the Salon, fiut=the Salon. But
ybenga tagn=Abengalvon
was'very=was very
favour. Ladies=favour, Ladies
to the heart'=to the heart.'
if the infantes=if the Infantes
so/I doing=so/doing
forth/mSHrSan=forth/from San
the/"" Count=the/Count
the/others, irose to tjjeir=the/others, rose to their
Grafion ' would=Grañon would
would not/_nse=would not/rise
triie=true
that/.was=that/was
yur=your
demanc,=demand,
hesir=hear
roseto=rose to
king>that=king, that
dis-/. honoured=dishonoured
of rhine=of mine
ye./King=ye,/King
sWprds=swords
pummels- and=pummels and
swords,,=swords,
glory.? Then=glory.' Then
feet., '=feet. '
gold and/no THE CID./silver=gold and/silver
iiiy=my
alL=all.
judges, . '=judges, '
wiU=will
Whydid=Why did
and/spurs./And=and/spurs,/And
beard,, and=beard, and
gro'th=growth
my pride j=my pride ;
fii:fd=find
'"Cid, let=' Cid, let
spumed=spurned
haeaning=meaning
! Cid, first=' Cid, first
n Cortes ever=In Cortes ever
gfnce=since
hand? 9=hand ?
Again,""Ferran(io=Again, Ferrando
f My Cid=My Cid
near ; ,=near ;
the cage I he=the cage ! he
Ajid=And
cUngs=clings
to fight./The=to fight,/The
of Aragon.' They=of Aragon. They
Carapeador=Campeador
silent/aadave ear=silent/and gave ear
' I' ratify=' I ratify
the 'field=the field
chain-/pions three. ./=champions three./
-But=But
journeyed oh./=journeyed on,/
in th6=in the
lords 6f=lords of
heravy=heavy
there be.-=there be.
scorn. ' ' ,=scorn.
to speak' of=to speak of
champion? of=champions of
beard :' Thanks=beard : ' Thanks
said Tie=said he
/Of part or=/' Of part or
free ; _=free ;
Navar re=Navarre
Ara gon=Aragon
bOrn=born
hath/' sped=hath/sped
twain ; '=twain ;
mondrchs=monarchs
of/Spain=of Spain
Uponthe=Upon the
Estban ' next=Estéban next
'Ca.t=the
strongly-/barred=strongly/barred
tiine. Dumb Peter, speak=time. Dumb Peter, speak
to-our trail=to our trail'''
def cquotes(p):
    p=re.sub(r"(^|[\s—“])' ?(?=[A-Z\"“])",r'\1‘',p,flags=re.M);p=re.sub(r"(?<=\S) '(?=\s|$)","'",p,flags=re.M)
    p=re.sub('‘"','‘“',p);p=re.sub(r'(^|\s)" ?(?=[A-Z])',r'\1“',p);p=re.sub(' ?"','”',p).replace("'",'’')
    p=re.sub(r"(?<=[,;]’ )’(?=[a-z])|(?<=[a-z],)’(?= (?:wife|in the waste|and it will|who heaven))|(?<=said he, )’|(?<=[a-z], )’(?=(?:and|in|who|wife|it|there|are|where)\b)|(?<=he cried, )’",'‘',p)
    p=re.sub(r' (?=[;:!?,.])','',p);p=re.sub(r' ?— ?','—',p);p=re.sub(r'‘ ','‘',re.sub(r',(?=‘ )',', ',p));return re.sub(' +$','',re.sub(' +',' ',p),flags=re.M)
CID=cid()
def passage(l):      # "OV a ~ b" is verse and "OP a ~ b" is prose, from words a to words b; cuts as in the other books
    v=l[1]=='V';r,*cuts=l[3:].split(' || ');x,_,y=r.partition(' ~ ');f=lambda w:re.escape(w).replace(r'\ ',r'[ \n]')
    i=re.search(f(x),CID);assert i,('from',x);j=re.compile(f(y)).search(CID,i.start());assert j,('to',y);p=CID[i.start():j.end()]
    p=cquotes(re.sub(r'\n(?=[a-z])',' ',re.sub(r'(im|Cham|chain)-\n',r'\1',p)) if v else re.sub(r'(\w)- ?\n',r'\1',p).replace('\n',' '))
    for c in cuts:
        x,_,y=c.partition(' ~ ');k=p.index(x);e=p.index(y,k)+len(y)
        p=p[:k].rstrip()+('\n. . .\n' if v and p[k-1]=='\n' else ' . . .\n' if p[e:e+1]=='\n' else ' . . . ')+p[e:].lstrip()
    if p[-1] not in '.!?’”':p+=' . . .'       # the sentence goes on in the book
    return [int(v),p.split('\n') if v else p]
HEAD=re.compile(r'^\s*(?:[IVXLC]+\.?|[A-Z][A-Z’\' ]+|[* ]+)\s*$')
# "= title" starts a part. "V6088 a ~ b" takes the lines of a poem from the next line that has the words a to the next line that has the words b. "831:313" takes a paragraph of that book. After ||, "a ~ b" is a piece to cut out, from words a to words b, both cut. After ++, "a ~ b" is a piece to keep, and all the rest of that paragraph is cut.
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if not l.strip():continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        if l=='...':S[n].append([0,'. . .']);continue
        if l[0]=='O':S[n].append(passage(l));continue
        if l[0]=='V':
            b,r=l[1:].split(' ',1);T=L[b];x,_,y=r.partition(' ~ ');y=y or x
            a=next((k for k in range(last or 0,len(T)) if x in T[k]),None);assert a is not None,('LINE not found',x)
            z=next((k for k in range(a,len(T)) if y in T[k]),None);assert z is not None and z-a<200,('LAST LINE not found',y)
            if last and any(T[k].strip() and not HEAD.match(T[k]) for k in range(last,a)):S[n].append([0,'. . .'])
            cur=[]
            for k in range(a,z+1):
                t=T[k].strip()
                if not t or HEAD.match(T[k]):
                    if cur:S[n].append([1,cur]);cur=[]
                    continue
                cur.append(t)
            if cur:S[n].append([1,cur])
            last=z+1
            continue
        head,*cuts=l.split(' || ');head,*keep=head.split(' ++ ');b,i=head.strip().split(':');i=int(i);p=clean(b,P[b][i])
        if last and i!=last+1 and not all(len(P[b][j].split())<16 or P[b][j].startswith('CHAPTER') for j in range(last+1,i)):S[n].append([0,'. . .'])
        last=i
        if keep:
            o='';at=0
            for c in keep:
                x,_,y=c.strip().partition(' ~ ');y=y or x;x=quotes(x);y=quotes(y)
                assert x in p[at:],(l[:12],'KEEP not found',x)
                j=p.index(x,at);assert y in p[j:],(l[:12],'KEEP end not found',y)
                e=p.index(y,j)+len(y);o+=(' . . . ' if j>at or (j==at and at) else '')+p[j:e];at=e
            p=(o+(' . . .' if at<len(p) else '')).strip()
        for c in cuts:
            x,_,y=c.strip().partition(' ~ ');y=y or x;x=quotes(x);y=quotes(y)
            assert x in p,(l[:12],'CUT not found',x)
            j=p.index(x);assert y in p[j:],(l[:12],'CUT end not found',y)
            e=p.index(y,j)+len(y);p=(p[:j].rstrip()+' . . . '+p[e:].lstrip()).strip()
        p=re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',p);p=re.sub(r'(?<= )\. \. \. ([,;:”])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p).strip()
        for y in (pieces(p) if b!='66084' else [p]):S[n].append([0,y])
    for k,v in S.items():
        S[k]=v=[x for i,x in enumerate(v) if not(x[1]=='. . .' and i and v[i-1][0]==0 and v[i-1][1].endswith('. . .'))]
        for x in v:
            if x[0]==1:x[1]=quotes('\n'.join(x[1]))
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join(' '.join(W(re.sub(r'\[\d+\]','',v).replace('_',''))) for v in [*RAW.values(),re.sub(r'(\w)- ?\n',r'\1',CID),re.sub(r'\n',' ',CID)])      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:90])
            m=re.search(r'\b(naked|entrails|brain\w*|bowels|guts|mistress|bed|womb|dogs?|devils?|black|lemans?|swoon\w*|Hebrews?|dice|betting|lottery)\b|[_+\[\]"]',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-60):m.end()+50].replace('\n',' / '))
    open('romance.js','w',encoding='utf-8').write('// Chosen parts of the Song of Roland, the Poem of the Cid, Yvain, Sir Gawain and Malory in public domain translations. Made by days/romance.py\nTEXTS.romance='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':main()
'''CUTS
= The council of Charlemagne (The Song of Roland)
V14019 Under a pine is the Emperor gone ~ Avenge the nobles this felon slew."
V14019 The Emperor bent him and mused within, ~ Sit thee down till I summon thee."
V14019 "I," said Roland, "will blithely go." ~ To execute your high command."
V14019 "Unto Saragossa I needs must go;-- ~ Since I command it, thou shalt depart."
V14019 "Gan," said the Emperor, "draw thou near: ~ His royal mace and missive sealed.
= The rear guard (The Song of Roland)
V14019 "Now praise to God," the Emperor said, ~ Karl awoke not--he slept alway.
V14019 The night wore by, the day dawn glowed, ~ While I breathe in life you have nought to dread."
V14019 Count Roland sprang to a hill-top's height, ~ And a thousand Franks around him pressed.
V14019 High were the peaks, and the valleys deep, ~ His peer on earth I shall never find!"
= The horn is refused (The Song of Roland)
V14019 Olivier clomb to a mountain height, ~ No word be said of my stepsire here."
V14019 Sir Olivier to the peak hath clomb, ~ None shall blench from the fear to die."
V14019 "In mighty strength are the heathen crew," ~ And her hilt be red to the golden guard.
V14019 "O Roland, sound on your ivory horn, ~ That with blood encrimsoned shall be the steel.
V14019 "Roland, Roland, yet wind one blast! ~ A thousand strokes and seven hundred more,
V14019 "I deem of neither reproach nor stain. ~ And his warriors hailed him with glad acclaim.
V14019 Said Olivier, "Idle is speech, I trow; ~ Would hold remembrance of chivalry.
= The horn is sounded (The Song of Roland)
V14019 Valiantly Olivier, otherwhere, ~ We will die together, if God so will."
V14019 As Roland gazed on his slaughtered men, ~ Ah! what availeth!--'tis all too late.
V14019 The evening passed into brightening dawn. ~ "Hold me this felon," he said, "in chain."
V14019 Dark, vast, and high the summits soar, ~ Had ever such gallant following.
= Two friends part (The Song of Roland)
V14019 Roland looketh to hill and plain, ~ May the great God save you who cannot lie.
V14019 "Sir, my comrade, anear me ride; ~ So many days and years gone by
V14019 We lived together, thou and I: ~ Nor I to thee, our lifetime long.
= The death of Roland (The Song of Roland)
V14019 To succor Turpin he turned in haste, ~ Bore him back with what strength remained,
V14019 On a buckler laid him, beside the rest, ~ Lord of the March unto Rivier vale.
V14019 The brave in council to guide and cheer,
V14019 Was never on earth such cavalier." ~ So died the soldier of Carlemaine,--
V14019 Roland feeleth his eyesight reft, ~ Such as France the free shall know no more."
V14019 When he failed at the last to break his blade, ~ Fragment of holy Mary's vest.
V14019 That death was on him he knew full well; ~ And they bore it with them to Paradise.
= The emperor comes too late (The Song of Roland)
V14019 Dead is Roland; his soul with God. ~ Fair France's flower they have torn from me."
V14019 From Spain the Emperor made retreat, ~ Such honor Karl to Alda paid.
= The trial of Ganelon (The Song of Roland)
V14019 "Lords, my barons," said Karl the king, ~ A perjured traitor before your face.
V14019 Let kin of his but say I lie, ~ "Well spoken," cry the Franks amain.
V14019 Sir Pinabel stood before Karl in place, ~ But the Emperor said, "In bail to me
V14019 Shall thirty of his kinsmen be; ~ "O God," saith Karl, "Thy judgment show."
V14019 When the Emperor's justice was satisfied, ~ So ends the lay Turoldus sung.
= The closed doors of Burgos (The Poem of the Cid)
OV With tearful eyes ~ King Alfonso's grace.
OP And turning away he spurred ~ his men were refreshed.
= The farewell (The Poem of the Cid)
OP When the good Campeador ~ Cid Campeador from evil.
OV The prayer was said ~ waste or on the wold.'
...
OV And thus an exile ~ Duero passed.
= A faithful friend (The Poem of the Cid)
OP Now was the beard ~ land that we have won.'
...
OP Minaya departed for Castile ~ Counts of Carrion.'
...
OP And Minaya and the ladies departed ~ for a prize so fair.
= The lion gets loose (The Poem of the Cid)
OP My Cid was in Valencia, with ~ grievously insulted.
= The plot against Abengalvon (The Poem of the Cid)
OP With this design they returned ~ towards Molina
= The court at Toledo (The Poem of the Cid)
OP On the fifth day ~ pains me to the heart.'
...
OP When morning came he said ~ no fear.'
...
OP Long was the beard ~ another matter. || But the Crespo ~ party of the Infantes of Carrion.
= The third claim, and the end (The Poem of the Cid)
OV ' So please your Grace ~ sword shall verify.' || treacherous curs? ~ girths and spurs, || To take the daughters ~ casting them aside— || You lie, Ferrando; ~ not of your shame. || We gathered round ~ none could tell him where.
...
OV Diego rose, and spoke ~ maintaining this, to fight.'
...
OV Then spoke the king : 'Enough ~ right.'
OP But lo ! two cavaliers ~ engaged by challenge in the court.'
...
OV And from the field in honour ~ gave the victory.
...
OV But in the lands ~ story of my Cid Campeador.
= A year and a ring (Chrétien, Yvain)
831:306 ++ "What? Will you be one of those," said my lord Gawain ~ and then degenerates! ++ Now ought your fame to be increased! ~ that you are jealous. ++ Have a care that our comradeship ~ you may count on me. ++ Pleasures grow sweeter through postponement; ~ enjoyed at once. ++ One may easily fall into habits ~ which he would not take himself
831:307
831:308 || I do not know whether I ought to tell you how ~ require too much time.
= The broken promise (Chrétien, Yvain)
831:309 || The King may take his body off ~ hour when this hope will play him false, for || and the story tells how ~ in their company. || let her mantle fall, and thus displayed she || Those who love truly do not steal ~ brings it back again. || for when one is in love ~ time and the season.
831:310 ++ Senseless and deprived of speech, ~ whom she leaves in deep distress. ++ He rises from his place among the knights, ~ take his departure alone. ++ Then such a storm broke loose in his brain that he loses his senses; ++ Still fleeing, he rapidly pursued his way ~ anything that he had done. ++ Thus he dwelt in the forest like a madman or a savage, ~ who was at work clearing his ground. ++ So, in fear, he shut himself up ~ dry as bark. ++ For hunger is itself a well mixed ~ kindly treated. ++ So, not a day passed ~ asleep in the forest by two damsels and their mistress,
= The knight and the lion (Chrétien, Yvain)
831:313 || , and then drank its blood still warm || It was near nightfall now, ~ or anything else.
= The voice in the chapel (Chrétien, Yvain)
831:315 ++ "God," said she, "who is that I hear? ~ I cannot fail you in any need. || Thy grief is joy ~ could not carry for anything. || nothing of your affairs." "Pray tell me. ~ never have any rest until he finds her.
= Three against one (Chrétien, Yvain)
831:318 || I should be indeed discourteous, ~ before such threats. || and stripped to her shift, || Then the other responds imprudently ~ he will give no guarantee. || ; for throughout this country ~ delivered her!"
831:319 || that he makes the meshes ~ avenge this blow.
831:320 ++ When my lord Yvain sees his lion wounded, ~ which is in distress. ++ Now he has delivered the damsel ~ the grudge that she bore her. ++ Now Lunete is joyous and glad ~ under lock."
831:321 ++ Then he goes away in great distress, ~ on the inner side of his shield.
= Three hundred workers (Chrétien, Yvain)
831:329 ++ Thus conversing, ~ suffer harm and shame. ++ A lady, who was somewhat advanced in years, ~ stand in thy way. ++ "Upon my word," says she, ~ I shall do what my heart desires."
831:330 || and cried: "It is no use, ~ no question of escaping now." || and their garments were torn about their breasts ~ soiled about their necks. || where there are two sons of the devil ~ cleave him through like a tender lamb. || with the two devils || with these two devils
831:332 ++ But deliver to me now, if you will, ~ on that score.
831:333 ++ Thereupon my lord Yvain turns away ~ He escorted the poor and ill-clad wretches, who were now released from captivity, ++ These maidens feel that now they are rich, ~ from the castle. ++ Now all those people who had insulted him ~ escort him on his way. ++ Then the damsels, after asking his permission, ~ safe and happy." ++ Then they continue their way joyfully; and my lord Yvain departs in the other direction.
= Two friends who did not know each other (Chrétien, Yvain)
831:335 || : then she turned blacker than the earth. || May I burn in evil fire ~ carry out the fight."
831:336 ++ So they talked ~ before he would allow any harm to come to him. ++ In ignorance of each other's identity, ~ rather than sought each other's harm.
831:337 ++ Even the two men themselves, ~ established between them. || and the hot, boiling blood ~ beneath their hauberks
831:338 ++ My brave and courteous lord Yvain ~ it is he who has met defeat. ++ The King says: "Gentlemen, tell us now ~ strife there has been this day?" ++ "My lords," he says, "there is deep affection ~ who has been defeated. ++ "Where is the damsel," he inquires, ~ defended what is wrong. ++ In fear and apprehension, she replied ~ what belongs to her. ++ Then you would have seen people draw aside, ~ we are both companions."
= The Knight with the Lion comes home (Chrétien, Yvain)
831:341 || All clad in his arms, my
831:342
831:343
831:344
831:345
= The green stranger (Sir Gawain and the Green Knight)
66084:27
66084:30
66084:34
66084:36
66084:38
66084:41
66084:42
66084:43
66084:44
66084:46
66084:47
66084:48
66084:50
66084:51
= One blow for another (Sir Gawain and the Green Knight)
66084:52
66084:54
66084:55
66084:56
66084:58
66084:59
66084:60
66084:61
66084:62
66084:63
66084:65 || The sharp edge of the blade ~ bit on the ground, and
66084:67 || The blood spurted forth, ~ green raiment, but || the grim corpse bleeding freely the while,
66084:68
66084:69
66084:70
= The year goes round (Sir Gawain and the Green Knight)
66084:73
66084:75
66084:76
66084:78
66084:79
66084:80
66084:86
66084:87
66084:89
66084:91
66084:92
66084:93
= The castle in the wood (Sir Gawain and the Green Knight)
66084:95
66084:97
66084:98
66084:99
66084:102
66084:103
66084:104
66084:105
66084:110 || What charm lieth in gentle speech ~ cunning speech of love.”
66084:116 || The ancient dame ~ courteous converse.
66084:120
66084:121
66084:122
66084:123
66084:126
66084:128
66084:129
66084:130
= Three days of testing (Sir Gawain and the Green Knight)
66084:157
66084:158
66084:160
66084:161
66084:162
66084:163
66084:186
66084:188
66084:189
66084:190
66084:193
66084:202
66084:210
66084:211
66084:212
66084:214
66084:216
66084:218
= A bargain not quite kept (Sir Gawain and the Green Knight)
66084:219
66084:224
66084:225
66084:226
66084:227
66084:228
66084:232
66084:234
= The road to the Green Chapel (Sir Gawain and the Green Knight)
66084:237
66084:240 ++ And he left not the lace, ~ without question.
66084:242
66084:243
66084:244
66084:246
66084:248
66084:250
66084:251
66084:252
66084:253
66084:254
66084:257
= Three strokes of the axe (Sir Gawain and the Green Knight)
66084:258
66084:260
66084:261
66084:262
66084:263
66084:265
66084:267
66084:268
66084:269
66084:270
66084:271
66084:272
66084:274
66084:276
= The green girdle (Sir Gawain and the Green Knight)
66084:278
66084:279
66084:281
66084:283 || For long time was she the mistress ~ is she called therefore, and
66084:284
66084:286
66084:287
66084:289
66084:291
66084:293
66084:294
= The sword in the stone (Malory, Book 1)
1251:282
1251:283
1251:284
1251:286
1251:287
1251:290 || , and who that holdeth against it, we will slay him || And many complaints ~ gentlemen.
= The oath of the Round Table (Malory, Book 3)
1251:450
= The healing of Sir Urre (Malory, Book 19)
1252:1225
1252:1226
1252:1227 ++ Then King Arthur let call that lady, ~ courage other men of worship to do as I will do.
1252:1229 ++ Then King Arthur looked upon Sir Urre, ~ he assayed and failed;
1252:1235
1252:1236
1252:1237
1252:1238 || And when this was done, ~ how he felt himself.
= Gawaine's letter (Malory, Book 21)
1252:1350
1252:1351 || , and so subscribed with part of my heart’s blood
= The last battle (Malory, Book 21)
1252:1354 ++ And then King Arthur drew him ~ avenged upon Sir Mordred.
1252:1355 || and he fell among the serpents, and every beast took him by a limb;
1252:1356
1252:1358
1252:1359
1252:1360 ++ Then the king gat his spear in both his hands, ~ sword drawn in his hand. ++ And there King Arthur smote Sir Mordred under the shield, ++ And right so he smote his father Arthur, ~ on the side of the head, ++ and therewithal Sir Mordred fell stark dead to the earth; ~ well eased.
= The sword goes back to the water (Malory, Book 21)
1252:1363 ++ Ah Sir Launcelot, said King Arthur, ~ warned in my dream. ++ my time hieth fast, said the king. ~ bring you word again.
1252:1364
1252:1365
1252:1367
1252:1370 ++ Yet some men say in many parts ~ Rexque futurus.
= Two people repent (Malory, Book 21)
1252:1377
1252:1378 || in the visage; || and if I had found you now so disposed ~ mine own realm.
1252:1380 || Wherefore, madam, I pray you kiss me ~ abstain you from such works: and they departed.
1252:1381 ++ And Sir Launcelot awoke, ~ prayers and fastings.
= The end of the book (Malory, Book 21)
1252:1393
1252:1395
'''
