# Makes paradise.js, chosen parts of Dante's Purgatory and Paradise in the English prose of Charles Eliot Norton, from Project Gutenberg plain texts 1996 and 1997:
#   The Divine Comedy of Dante Alighieri, translated by Charles Eliot Norton, volume 2, Purgatory, and volume 3, Paradise (Boston: Houghton Mifflin, 1891 and 1892). Norton died in 1908. The books are in the public domain in the United States.
# python3 paradise.py <folder with 1996.txt and 1997.txt>      This is a selection for readers of 15 and 16. It goes on from inferno.py (volume 1, Hell).
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except the printing slips listed in SLIPS.
# The slips are errors of the Gutenberg text (or missing quotation marks). They were checked against scans of the books of 1891 and 1892 (archive.org, divinecomedyofda02dantiala and divinecomedyofda03dantiala).
# Taken out without a mark: Norton's footnotes and their numbers, and the canto headings. Very long paragraphs and speeches are divided, so that they are easier to read on a screen.
# Left out on purpose: the terrace of lust (Purgatory 25 and 26) and the strange pageants of Purgatory 29 and 32; how the envious have their eyes closed (Purgatory 13); burnt bodies (Purgatory 27); Cato's own death (Purgatory 1);
# lines that blame the Jewish people (Purgatory 21, Paradise 6 and 7); how Marsyas was skinned (Paradise 1); the Sultan's people called "unripe" (Paradise 11) and the crusade (Paradise 15); most of the attacks on popes and cities. The lessons say so where it matters.
import re,json,sys,os
SLIPS6=[('death for her sake was not hitter', 'death for her sake was not bitter'),('on the great day shall he so bright', 'on the great day shall be so bright'),('where the wave heats it', 'where the wave beats it'),('with the quia;;', 'with the quia;'),
  ('for Mary to hear child', 'for Mary to bear child'),('Thus the Master:and that', 'Thus the Master: and that'),('turn and regard howl remain', 'turn and regard how I remain'),('and he may he dear to them', 'and he may be dear to them'),
  ('came a lady, and said, “I am Lucia;', 'came a lady, and said, ‘I am Lucia;'),('I was Italian, and born of a great', 'I was a Latian, and born of a great'),('all my kinsfolk bath she', 'all my kinsfolk hath she'),('must I heap this weight', 'must I bear this weight'),
  ('as much time pass us he lived', 'as much time pass as he lived'),('how has this coining been', 'how has this coming been'),('thou wilt he able to gloss', 'thou wilt be able to gloss'),('Virum non habent', 'Vinum non habent'),
  ('deceive thee, bear if I', 'deceive thee, hear if I'),('down there weighs upon me. And she', 'down there weighs upon me.” And she'),('Only “Agnus Dei', 'Only “Agnus Dei”'),('if God bath so enclosed', 'if God hath so enclosed'),
  ('when thou shalt he above', 'when thou shalt be above'),('not in their charge.’ There', 'not in their charge. There'),('that of one s neighbor', 'that of one’s neighbor'),('I was fatuous enough', 'I was famous enough'),
  ('why aid thy face', 'why did thy face'),('that the bands could spread', 'that the hands could spread'),('with fine own hands', 'with thine own hands'),('nodded his head, amid said', 'nodded his head, and said'),
  ('to see her eyes. A voice', 'to see her eyes.” A voice'),('and they hike shepherds', 'and they like shepherds'),('great Masters already risen. That', 'great Masters already risen. “That'),('had my show steps', 'had my slow steps'),
  ('why I smile mu this', 'why I smile in this'),('your understanding.And thou', 'your understanding. And thou'),('As time blessed at', 'As the blessed at'),('be stronger, hay aside', 'be stronger, lay aside'),
  ('We will head thee', 'We will lead thee'),('unveil to hum thy', 'unveil to him thy'),
  ('wings; then, When he clearly', 'wings; then, when he clearly'),('will seem play to us.', 'will seem play to us.”'),('pressed forward, Gently it said', 'pressed forward. Gently it said'),
  ('confirm thy hope, sweet son.', 'confirm thy hope, sweet son.”'),('thou wast singingthe cruel', 'thou wast singing the cruel')]
SLIPS7=[('as its proper, abode', 'as its proper abode'),('little smiled- out words', 'little smiled-out words'),('this bow shoot forth. Only the', 'this bow shoot forth only the'),('to see again Your shores', 'to see again your shores'),
  ('if then listenest', 'if thou listenest'),('the fat and the loan', 'the fat and the lean'),('thrown back front all', 'thrown back from all'),('Whereon I to her, In your', 'Whereon I to her, “In your'),
  ('a highher place', 'a higher place'),('even as it happen,', 'even as it happens,'),('high merit in-heaven', 'high merit in heaven'),('But the Provencals', 'But the Provençals'),
  ('speaking thou bast moved', 'speaking thou hast moved'),('which is fore. tasted', 'which is foretasted'),('was appareiit not', 'was apparent not'),('upon the, beautiful', 'upon the beautiful'),
  ('if be would speak', 'if he would speak'),('his bard intention', 'his hard intention'),('received from bim', 'received from him'),('strange food that. it', 'strange food that it'),
  ('sometimes bides himself', 'sometimes hides himself'),('Omother of', 'O mother of'),('true manna, be became', 'true manna, he became'),('arrow of ray intention', 'arrow of my intention'),
  ('such as be sets out', 'such as he sets out'),('a bark ere now ran', 'a bark ere now run'),('But be who takes', 'But he who takes'),('and yet bears.', 'and yet hears.'),
  ('he perceived. his', 'he perceived his'),('the great vouime', 'the great volume'),('I saw Bellineoin Berti', 'I saw Bellincion Berti'),('by him I who designs', 'by him who designs'),
  ('which are bidden behind', 'which are hidden behind'),('that thou bate thy', 'that thou hate thy'),('him who bears rests', 'him who hears rests'),('deluded and illdisposed', 'deluded and ill-disposed'),
  ('and I am be who', 'and I am he who'),('displayed to me,[[how', 'displayed to me, how'),('which up. there', 'which up there'),('the deep aflection', 'the deep affection'),
  ('there in ray sight', 'there in my sight'),('Regina coeli “ so', 'Regina coeli” so'),('and wbence it', 'and whence it'),('many years, sbould', 'many years, should'),
  ('and afterward. Peter', 'and afterward Peter'),('from Egypt be should', 'from Egypt he should'),('to me, but be instilled', 'to me, but he instilled'),('wills that breathe anew', 'wills that I breathe anew'),
  ('which the band of Ananias', 'which the hand of Ananias'),('seest, Pleases me', 'seest, pleases me'),('a thirst, in thee', 'a thirst in thee'),('with aneient and', 'with ancient and'),
  ('the Lovee was', 'the Love was'),('there where everything—@is seen','there where everything is seen'),
  ('or visible or not, go swift, that', 'or visible or not, so swift, that'),('and Singing vanished', 'and singing vanished'),('the remaining, arena', 'the remaining arena')]
def paras(f,slips):
    t=open(os.path.join(sys.argv[1],f),encoding='utf-8-sig').read().replace('\r','')
    t=t[t.index('*** START'):t.index('*** END')]
    P=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]
    for a,b in slips:
        n=[i for i,p in enumerate(P) if a in re.sub(r' ?\[\d+\]','',p) or a in p]
        if len(n)!=1:print('SLIP',a,n,file=sys.stderr);continue
        i=n[0]
        if a not in P[i]:P[i]=re.sub(r' ?\[\d+\]','',P[i])
        P[i]=P[i].replace(a,b)
    return P
BOOK={'6':paras('1996.txt',SLIPS6),'7':paras('1997.txt',SLIPS7)}
def clean(p):
    p=re.sub(r' ?\[\d+\]','',p).replace('_','');p=re.sub(r"(^|[\s(“—])'",r'\1‘',p).replace("'",'’');p=re.sub(r' ?—','—',p)
    assert '"' not in p,p[:60]
    return re.sub(r'\s+',' ',p).strip()
def pieces(p,big=110):      # divides a very long paragraph after a full stop, where no speech is open if possible
    out=[];cur='';o=0
    for s in re.split(r'(?<=[.!?”’]) (?=[A-Z“‘])',p):
        n=len(cur.split())
        if cur and cur[-1] in '.!?”’' and not cur.endswith((',”',' .')) and not s.startswith('. .') and not cur.endswith('St.') and (o==0 and n+len(s.split())>big or n>big+20):out.append(cur);cur=s
        else:cur=(cur+' '+s).strip()
        o+=s.count('“')-s.count('”')
    return out+[cur]
def note(b,i):      # footnotes and canto headings, which are passed over without a mark
    P=BOOK[b];return bool(re.match(r'\[?[\dl]{1,2}\]',P[i]) or re.match(r'CANTO [IVXL]+\.$',P[i]) or re.match(r'CANTO [IVXL]+\.$',P[i-1]))
# "= title" starts a part. "6:40" takes paragraph 40 of text 1996, "7:40" of text 1997. After ||, "a ~ b" is a piece to cut out, from words a to words b, both cut. After ++, "a ~ b" is a piece to keep, and all the rest of that paragraph is cut.
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
def span(t,r,i):
    a,_,b=r.partition(' ~ ');b=b or a
    assert t.count(a)==1,('NOT ONCE',i,a,t.count(a))
    x=t.index(a);y=t.find(b,x);assert y>=0,('NO END',i,b)
    return x,y+len(b)
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if not l.strip():continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        m=re.match(r'([67]):(\d+)\s*(.*)$',l);bk=m[1];i=int(m[2]);t=clean(BOOK[bk][i]);assert not note(bk,i),i
        if last is not None:
            assert i>last,l
            if any(not note(bk,k) for k in range(last+1,i)):S[n].append([0,'. . .'])
        last=i;rest=m[3]
        if rest.startswith('++'):
            out='';e=0
            for r in rest[2:].split(' ++ '):
                x,y=span(t,r.strip(),i);assert x>=e
                out+=(' . . . ' if x>e else '')+t[x:y];e=y
            if e<len(t):out+=' . . .'
            t=out
        elif rest:
            for r in rest.lstrip('| ').split(' || '):
                x,y=span(t,r.strip(),i);t=t[:x].rstrip()+' . . . '+t[y:].lstrip()
        t=re.sub(r'( \. \. \.)(?: \. \. \.)+',r'\1',re.sub(r'\s+',' ',t)).strip().replace('. . . ”','. . .”')
        for q in pieces(t):S[n].append([0,q])
    json_=json.dumps(S,ensure_ascii=False,separators=(',',':'))
    open('paradise.js','w',encoding='utf-8').write('// Made by days/paradise.py from Project Gutenberg 1996 and 1997 (Dante, Purgatory and Paradise, translated by Charles Eliot Norton, 1891 and 1892), public domain in the United States\nTEXTS.paradise='+json_+';\n')
    for k,t in enumerate(N,1):print(f'# part {k} {t}')
    print({k:sum(len(x[1].split()) for x in v) for k,v in S.items()},sum(len(x[1].split()) for v in S.values() for x in v),file=sys.stderr)
'''CUTS
= Dawn on the shore (Purgatory 1)
6:40
6:43
6:46
6:51
6:52 || Thou knowest it, for death ~ shall be so bright. || but I am of the circle ~ incline thyself to us; || Thanks unto thee will I ~ thou deign.
6:54 || Marcia so pleased my eyes ~ I issued forth.
6:56
6:57
6:59
= The ship of souls (Purgatory 2)
6:65
6:66
6:68
6:70
6:71
6:72
6:74
6:78
6:79
6:83
6:84
= Arms that are wide enough: Manfred (Purgatory 3)
6:88
6:93
6:94
6:96
6:97
6:98
= The lazy friend: Belacqua (Purgatory 4)
6:115
6:116 || I first turned my eyes to the low shores, ~ the warm region.
6:122
6:123
6:126
= One little tear: Buonconte and Pia (Purgatory 5)
6:130
6:131
6:132 ++ Never did I see ~ from world to world.”
6:138
6:144
= The bell at evening (Purgatory 8)
6:195
6:200
= The gate and the three steps (Purgatory 9)
6:229 || Not otherwise Achilles ~ withdrew him,—than
6:237
6:240
6:244 || And when the pivots ~ remained lean.
6:249
= Pictures in the rock (Purgatory 10)
6:256
6:259
6:261
6:265
6:269
6:270
6:271
6:272
= The weight of pride (Purgatory 11)
6:275
6:277
6:278
6:280 || , where he was lord when ~ it is prostitute
= Six letters left (Purgatory 12)
6:318
6:319
6:322
6:323
6:325 ++ As we turned our persons thither, ~ fierce lamentings.
6:332
= The people who could not bear another's joy (Purgatory 13)
6:338
6:339
6:343 || ; for a wire of iron ~ stays not quiet
6:346 || that through the horrible ~ their cheeks || Thou wilt see them among ~ stake the most there.
= The good that grows when it is shared (Purgatory 15)
6:394
6:402
6:406
6:408
= In the smoke (Purgatory 16)
6:412
6:414
6:418
6:420 || Not one: because the shepherd ~ and seek no further. || Rome, which made the world good, ~ known by its seed.
= Love is the seed (Purgatory 17)
6:447
6:449
6:452
6:460
= Love and free will (Purgatory 18)
6:466
6:470
6:476 || , and was running counter ~ curve their steps along that circle || I was Abbot of San Zeno ~ who was evil-born.”
= The mountain shakes (Purgatory 21)
6:555
6:560
6:566 || At the time when the good Titus, ~ sold by Judas,
6:570
= The lamp carried behind (Purgatory 22)
6:577 || Thou, therefore, that didst lift ~ Deidamia with her sisters.”
= The wall of fire (Purgatory 27)
6:697 || , and imagining vividly human bodies I had once seen burnt
6:701
6:702
6:703 || As at the name of Thisbe, ~ vermilion, so,
6:704
6:706
6:708
6:709
6:711
6:713
= The garden at the top (Purgatory 28)
6:716
6:718
6:719
6:721 || I do not believe that so great ~ beyond all his custom. || but the Hellespont ~ opened not then.
6:723
6:726
6:727
= Beatrice (Purgatory 30)
6:757
6:762
6:764
6:768
6:769
6:772
= The confession and the river (Purgatory 31)
6:778
6:780 || Never did nature or art present ~ scattered in earth. || , either girl or other vanity of so brief a use
6:783
6:788
6:789
6:796
= New leaves (Purgatory 33)
6:859
6:861
6:864
= Rising (Paradise 1)
7:40
7:42 || Enter into my breast, ~ the sheath of his limbs. || So rarely, Father, ~ any one to long for it.
7:47 || The lamp of the world rises ~ the other part black,
7:52
7:57
7:59
= The marks on the Moon (Paradise 2)
7:69
7:71
7:75
7:78
7:80 || The eighth sphere displays ~ would be destroyed. Further,
= His will is our peace: Piccarda (Paradise 3)
7:98
7:99
7:101
7:107
7:108
7:114
= The good man who was not thanked: Romeo (Paradise 6)
7:161 ++ Caesar I was, ~ superfluous and vain. ++ Soon as with the Church ~ take repose.
7:183
7:186
= Why are children not copies of their parents? (Paradise 8)
7:217
7:220 ++ After my eyes had offered ~ far more than the leaves.
7:232 || The Good which turns and contents ~ Whereupon he again, “
= The ring of wise souls in the Sun (Paradise 10)
7:292
7:299
7:301
7:304
7:306
7:322
= Francis and Lady Poverty (Paradise 11)
7:326
7:328
7:330
7:334 || and because he found the people ~ not to stay in vain,
7:358
= The second ring: Dominic (Paradise 12)
7:364
7:371
7:374
7:384
7:400
= Lead on your feet (Paradise 13)
7:430
= The bodies they are waiting for (Paradise 14)
7:447
= The cross of light on Mars (Paradise 14)
7:450
7:451
7:452
7:456
7:458
= The old man from old Florence (Paradise 15)
7:465
7:469
7:471 ++ I turned me to Beatrice, ~ sober and modest peace. ++ I saw Bellincion Berti ~ the spindle and the distaff. ++ One over the cradle ~ and of Rome.
= The bread of exile (Paradise 17)
7:549
7:550
7:554
7:558
= The golden ladder: Benedict (Paradise 21 and 22)
7:649
7:667 || But heavy usury ~ another more vile.
= The little threshing-floor (Paradise 22)
7:673
7:675
7:677
7:681
= The garden under the light of Christ (Paradise 23)
7:684
7:687
7:691
7:692
7:693
7:694
7:695
7:698
7:700
7:702
= The first question: faith (Paradise 24)
7:711
7:714
7:715
7:723
7:725
= The second question: hope (Paradise 25)
7:728
7:735
7:737
7:742
= The third question: love (Paradise 26)
7:756
7:762
7:764
7:765
= The river of light (Paradise 30)
7:852
7:855
7:856
7:860
7:862
7:863
7:866
7:867
7:868
= The white rose (Paradise 31)
7:876
7:878
7:879
7:882
7:884
7:885
= Bernard's prayer (Paradise 33)
7:916
7:918
= The love which moves the sun (Paradise 33)
7:919
7:921
7:927
7:928
7:929
7:930
7:931
7:934
7:935
7:936
7:938
7:939
7:940
'''
main()
