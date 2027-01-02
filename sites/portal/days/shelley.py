# Makes shelley.js, the readings of lit12-2: Frankenstein in long chosen parts, two short works beside it, and Coleridge's poem.
#   84 Mary Shelley (died 1851), Frankenstein, the text of 1831 in 24 chapters. This web copy has no volumes and leaves out her Introduction.
#   42324 the same novel, the edition of 1831, for its Introduction   |   41445 the first edition, 1818, in three volumes (used only to find where the volumes begin)
#   1287 Goethe (died 1832), Poems, translated by Edgar Alfred Bowring (died 1911), for The Pupil in Magic   |   1906 Samuel Butler (died 1902), Erewhon
#   151 Samuel Taylor Coleridge (died 1834), The Rime of the Ancient Mariner        The numbers are Project Gutenberg book numbers.
#   Inside the novel lines by Coleridge and by William Wordsworth (died 1850) are quoted. The lines by Percy Bysshe Shelley in chapter 10 are left out.
# python3 shelley.py <folder with those .txt files> [-p to print the parts]      This is a selection for readers of 17.
# Volume 1 is letters 1-4 and chapters 1-8, volume 2 is chapters 9-17, volume 3 is chapters 18-24 with Walton's last letters (checked against 41445).
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except the slips of the web copies in SLIP below, which were read against 42324.
# Taken out without a mark: chapter headings and the underscores for italics. Added: the labels in bold.
# Left out on purpose: how Victor got what he needed for his work, how people were killed, the scaffold, every speech in which someone wishes to die or plans it, eight lines of verse by P. B. Shelley, insults to peoples and to a church. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
SLIP={'84':[('murder’s finger','murderer’s finger'),('How much more a murdered that','How much more a murderer that'),('home —the','home—the'),('glorious expedition? “And wherefore','glorious expedition? And wherefore'),('[The moon]',''),('is a chimera but these','is a chimera; but these'),('I dared no advance','I dared not advance'),('smiling home all was','smiling home—all was')]}
VERSE={('84',155),('84',523)}
B={}
for k in '84 42324 1906 151'.split():
    R=[x for x in re.split(r'\n\s*\n',body(k)) if x.strip()]
    B[k]=['\n'.join(flat(y) for y in x.strip().split('\n')) if k=='151' or (k,i) in VERSE else flat(x) for i,x in enumerate(R)]
    for a,b in SLIP.get(k,[]):
        assert any(a in x for x in B[k]),a
        B[k]=[x.replace(a,b) for x in B[k]]
# Goethe's poem: this web copy breaks the stanzas with empty lines. Each stanza is eight lines and a refrain of six.
g=body('1287');g=g[g.index('\nTHE PUPIL IN MAGIC.')+21:]
g=[flat(x) for x in g[:g.index('1797')].split('\n') if x.strip()]
assert len(g)==98,len(g)
B['1287']=['\n'.join(g[14*s+a:14*s+b]) for s in range(7) for a,b in((0,8),(8,14))]
B['1287']=[x.replace('grows the hail','grows the hall') for x in B['1287']] # Goethe wrote Saal, a hall
def clean(k,p):
    p=p.replace('_','').replace('--','—')
    p=re.sub(r'(^|[\s(—“‘])"',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'(?=(?!T(?:was|is)\b)[A-Z“])",r'\1‘',p)
    return p.replace("'",'’')
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. "84:93-100" takes paragraphs. After ||, "a ~ b" is a piece to cut out, both ends cut; ^ is the start and $ the end of a paragraph. "@Label" after the numbers gives a label. "+" at the start of a line: joined to the paragraph before.
# headings of the old book, which may be left out without a mark
HEAD=re.compile(r'(?:Chapter \d+|Letter \d+|_?To Mrs\. Saville.*|(?:St\. Petersburgh|Archangel).{0,30}|(?:July|August|September) \d+\w*(?:, 17—)?\.?|_?Walton, _?in continuation.*|PART THE .*)$',re.I)
def main():
    S={};N=[];n=0;last=None;PIECE=[]
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);continue
        join=l[0]=='+';l=l.lstrip('+');r,*cuts=l.split(' || ');lab=None;used=set()
        if '@' in r:r,lab=r.split(' @')
        k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2])
        if last and last[0]==k:assert a>last[1],l
        gap=last and not join and (last[0]!=k or any(not HEAD.match(B[k][i]) for i in range(last[1]+1,a)))
        if gap and (last[0]==k or S[n]):S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            p=clean(k,B[k][i]);v=int(k in('151','1287') or (k,i) in VERSE)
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
            if p.endswith(' . . .') and clean(k,B[k][i]).endswith('”') and p.count('“')>p.count('”'):p+='”' # the speech ends there in the book too
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'^\. \. \.(?: \. \. \.)+','. . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p).strip()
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
        if p.count('“')<p.count('”') or re.search(r'\w \. \. \.[a-z]',p):print('LOOK AT QUOTES',k,p[:70])
    for i,k in enumerate(S,1):print('# part %d %s | %d words'%(i,N[i-1],sum(len(re.findall(r"[\w’-]+",p[1])) for p in S[k])))
    LOOK=re.compile(r'\b(corpses?|strangl\w*|scaffold|grave|charnel|slaughter\w*|suicid\w*|destroy myself|worms?|Turk\w*|Mahome\w*|Arab\w*|Asiatic\w*|priest|confessor|abortion|hang\w*|poison\w*|laudanum|wish(?:ed)? (?:to|for) d\w+|to die|savages?|dagger|pistols?|throat|dark-eyed|damn\w*|devil\w*|hell\w*)\b',re.I)
    for k in S:
        h={m[0].lower() for p in S[k] for m in LOOK.finditer(p[1])}
        if h:print('LOOK',k,sorted(h))
    if '-p' in sys.argv:
        pick=[int(x) for x in sys.argv[sys.argv.index('-p')+1:]] or list(S)
        for k in pick:
            print('\n=====',k,N[k-1])
            for p in S[k]:print(('[%s] '%p[2] if len(p)>2 else '')+p[1]+'\n')
    here=os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here,'shelley.js'),'w',encoding='utf-8').write('// Chosen parts of Mary Shelley, Frankenstein, with Goethe, Samuel Butler and Coleridge, in public domain texts. Made by days/shelley.py\nTEXTS.shelley='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
'''CUTS
= Mary Shelley looks back: a child who made stories
42324:11-13
= The summer of 1816, in her own words
42324:14
42324:15 || There was the History ~ snapt upon the stalk. || I have not seen these stories ~ $
42324:16 || Poor Polidori ~ was fitted.
42324:17-18
42324:19 || They talked of the experiments ~ would life be given. || Perhaps a corpse would be re-animated;
42324:20 || ; that this thing ~ cradle of life
42324:21-24
= Letters 1 to 3: Robert Walton sets out for the North
84:9-10 @Letter 1. To Mrs. Saville, England. St. Petersburgh, Dec. 11th, 17—
84:11 || You may remember ~ Thomas’ library.
84:12-13
84:16-17
84:23-24 @Letter 2. Archangel, 28th March, 17— || At that age I became ~ schoolboys of fifteen.
84:25 || He is an Englishman ~ in my enterprise.
84:27-29
84:35 @Letter 3. July 7th, 17—
84:37-39
= Letter 4: the stranger on the ice
84:44-48 @Letter 4. August 5th, 17—
84:49 || He was not, as ~ a European.
84:50
84:51 || and to whom I should ~ the earth can afford
84:52-59
84:62-65
84:68 @August 13th, 17—
84:69
84:71-72
84:77 @August 19th, 17—
84:78
84:80 || This manuscript ~ $
= Chapters 1 to 3: a happy child and a thirst to know
84:82 @Chapter 1 || He passed his younger ~ $
84:88
84:89 || One day, when my father ~ visited this abode. She found || The four others were ~ very fair. || and her lips ~ $
84:91-92
84:94 @Chapter 2
84:95 || On the birth ~ in general; but || He tried to make ~ $
84:97
84:100
84:101 || It is even possible ~ $
84:104
84:106 || When we visited it ~ $
84:107 || Before this I was ~ of electricity. || It seemed to me as if ~ $
84:109
84:111-112 @Chapter 3
84:113 || It is so long ~ not banished.
84:117
84:120-121
84:125 || He appeared about fifty ~ ever heard. || He then took ~ elementary terms.
84:126-127
84:129
84:131
= Chapters 4 and 5: the secret work and the dreary night
84:133 @Chapter 4 || , and I found even in M. Krempe ~ less valuable || In a thousand ways ~ my apprehension.
84:134 || None but those ~ any of the professors at Ingolstadt, my residence there being no longer conducive to my improvements,
84:135 || Unless I had been ~ eye and brain.
84:136
84:138
84:139 || , yet to prepare a frame ~ and labour || The materials at present ~ creation of a human being. || After having formed ~ $
84:140 || Pursuing these reflections ~ $
84:141 || Who shall conceive ~ lifeless clay? || I collected bones ~ human frame. || ; my eyeballs were ~ my employment || The dissecting room ~ from my occupation, whilst,
84:142
84:144 || If this rule ~ $
84:146 || Winter, spring ~ favourite employment.
84:148-149 @Chapter 5
84:150 || I thought I saw Elizabeth ~ of the flannel. || He might have spoken, but I did not hear; || , listening attentively ~ $
84:152
84:153 || Morning, dismal ~ my asylum, and
84:155
84:157 || As it drew nearer ~ door being opened,
84:158 || Clerval continued ~ $
84:160-162
84:164-165
84:167 || He knew that ~ $
84:169-170
= Chapters 6 and 7: letters from home, and a storm
84:178-179 @Chapter 6. Elizabeth’s letter || I figure to myself ~ Yet that is over now:
84:180 || He is desirous ~ $
84:181 || My trifling occupations ~ faces around me. || The republican institutions ~ $
84:182 || , for the same reason ~ hearted and happy || : I do not mean that she ~ protectress || Although her disposition ~ of my aunt.
84:184 || The conscience of ~ Accordingly, || The poor woman was ~ $
84:185 || He has already ~ $
84:187-188
84:191 || One of my first ~ had sustained. || He had also changed ~ $
84:197 || We passed a fortnight ~ my friend. || When happy, inanimate ~ $
84:201-206 @Chapter 7. His father’s letter
84:207 || , stretched on the grass ~ $
84:209 @Of Elizabeth || She fainted ~ extreme difficulty.
84:210-213
84:216-217
84:227 || As I could not ~ $
84:229 || , this thy dirge || I thought of pursuing ~ $
84:230 || I revolved in my mind ~ its departure.
84:231
84:232 || I remembered also ~ utterly improbable. || Besides, the strange ~ Mont Salêve?
84:234 || It was an historical ~ of pity.
84:236-242
84:245-247
84:248 || Time had altered ~ intellect.
84:249
= Chapter 8: the trial of Justine
84:253 @Chapter 8 || : one a smiling babe ~ the cause!
84:254 || Yet she appeared ~ appearance of courage.
84:255-256
84:257-259
84:261-263
84:264 || The ballots ~ all black, and
84:265 || I had before ~ endured.
84:267-270
84:271-273
84:274 || Ever since I was condemned ~ if I continued obdurate.
84:275
84:276 || You shall not die! ~ $
84:277 || I do not fear ~ past.
84:278
84:281 || Anguish and despair ~ could extinguish. || “I wish,” ~ $
84:282
84:283 || She perished ~ $
84:284 || Ye weep ~ $
84:285
= Chapters 9 and 10: the meeting on the ice
84:287 @Chapter 9 || , which hurried me away ~ $
84:289
84:292 || When I reflected on ~ $
84:294 @Elizabeth speaks
84:295 || There is an expression ~ tremble.
84:298 || My wanderings were ~ $
84:304 @Chapter 10 || In some degree, also ~ $
84:305 || Still I would ~ storm to me?
84:308 || ; I exclaimed ~ $
84:309
84:310-313
84:314-315
84:316-317
84:318-320
= Chapters 11 and 12: the creature's own story
84:322 @Chapter 11. The creature speaks || Before, dark and opaque ~ $
84:323
84:324 || No distinct ideas ~ $
84:327
84:329 || When I found this, ~ satisfied. || I gave several ~ setting sun.
84:330
84:331 || The vegetables in the gardens ~ my appetite. || My place of refuge ~ $
84:332 || It was situated ~ $
84:334 || It was indeed ~ dank earth. || The girl was young ~ yet sad. || Uttering a few sounds ~ $
84:335 || On examining ~ furniture. In one corner, || , which employed her hands
84:338
84:341 @Chapter 12 || I remembered too well ~ $
84:343-344
84:345-349
84:351 || In the day, I believe ~ with him.
84:352 || I improved, however, ~ $
84:353
84:356 || My mode of life ~ observing my friends.
84:357 || When I slept ~ future destiny.
84:359
= Chapters 13 to 15: what the creature learned from books
84:361 @Chapter 13
84:363-364 || Her hair of a shining ~ $
84:365 || Some conversation ~ $
84:366
84:372-373
84:374 || the slothful Asiatics, of || He had chosen ~ authors.
84:375-377
84:379 || I wished sometimes ~ did not understand.
84:380-382
84:407 @Chapter 15
84:408 || In the Sorrows of Werter ~ $
84:409 || ‘The path of my departure ~ my annihilation.
84:410 || The patriarchal ~ $
84:411-412
84:413 || I postponed ~ $
84:415
= Chapters 15 and 16: at the blind man's door, and after
84:417 @Chapter 15, continued || I had sagacity ~ $
84:418
84:419 || The servants ~ in and around the cottage; || Again I rose ~ my retreat.
84:420-432
84:435-442
84:445 @Chapter 16 || I was like ~ swiftness. || , wished to tear ~ $
84:446
84:448 || I had certainly ~ my approach.
84:450
84:453-454
84:455 || As night advanced ~ $
84:458 || Among the lessons ~ countries of the earth.
84:459 || But how was I ~ but that of hatred.
84:461-463
84:466
84:468-469
84:472-473
84:474 || ; I grasped ~ $
84:475
84:476 || In spite of my ~ $
84:478 || ; she was young ~ $
84:479 || The sleeper stirred ~ hers the punishment! || She moved ~ $
84:480 || , sometimes resolved ~ for ever
= Chapter 17: the creature asks for a companion
84:482-483 @Chapter 17
84:485-486
84:488-489
84:490 || We shall make ~ and cruelty.
84:491-499
84:502 || Yet even thus ~ $
= Chapters 18 and 19: a promise put off, and a hidden island
84:504 @Chapter 18 || At these moments ~ $
84:505-507
84:508 || But so blind ~ $
84:509
84:510 || Tell me, therefore ~ $
84:511
84:512 || I must absent ~ $
84:513 || After so long ~ $
84:514 || One paternal ~ $
84:516-517
84:519 || , during which I ~ leagues || And you, my friend ~ $
84:521 || “I have seen,” ~ $
84:522-523
84:529
84:533 @Chapter 19 || His design was ~ his plan. || I now also ~ $
84:535 || In this expedition ~ of July.
84:545
84:546-548
84:549 || The thatch ~ $
84:550 || Its hills are ~ $
84:551 || It was, indeed ~ was engaged.
84:552-553
= Chapter 20: he breaks his promise
84:555 @Chapter 20 || They might even hate ~ $
84:556-559
84:560 || A few fishing ~ $
84:562-569
84:571
84:572 || Why had I not ~ mortal strife? || In that hour I should die ~ $
84:575 || He could not any longer ~ southwards together.
84:577
84:579 || ; it was to be my grave || I might be driven ~ around me.
84:580-581
84:582 || I constructed ~ my dress and || As I was in a ~ money with me.
84:583-591
= Chapters 21 and 22: accused, set free, and married
84:593 @Chapter 21
84:594 || Their first supposition ~ $
84:595 || ^ ~ least interest me, but || when the mark of the fingers was mentioned
84:596
84:600 || This idea was probably ~ described. || I could not help ~ of the affair.
84:601
84:603 || Sometimes I entreated ~ $
84:605 || But I was doomed ~ of a dungeon.
84:612 || It is true ~ $
84:620 || But you are ill ~ $
84:621-622
84:627
84:629-631
84:634
84:636 || Mr. Kirwin charged ~ defence.
84:639 || , that if any chance ~ more monstrous
84:643 @Chapter 22 || He wished me to seek ~ $
84:645
84:646 || My father had often ~ convalescence.
84:647-649
84:653 @Elizabeth’s letter || This winter ~ $
84:656
84:657 || You have travelled ~ false reasoning. || I, who have ~ $
84:661 || Well, be it so ~ $
84:663-664
84:667-669
84:670 || And when time ~ $
84:672
84:676-677
84:679-680
84:683
= Chapters 23 and 24: the wedding night, and the long pursuit
84:685 @Chapter 23
84:687-690
84:691
84:692 || Why did I not then expire! || She was there, lifeless ~ most hated.
84:693 || She had been moved ~ from her lips. || , so lately living ~ so worthy
84:694 || A grin was ~ corpse of my wife.
84:695
84:697 || There were women ~ $
84:700 || Cursed, cursed ~ in wretchedness!
84:702
84:703-704
84:705 || My manner ~ $
84:707
84:708 || ^ ~ incredulity returned. || Besides, some months ~ $
84:711
84:713
84:716 @Chapter 24
84:719 || But my plan ~ should pursue. || The spirits ~ $
84:720 || By the sacred earth ~ that I feel, || and by thee, O Night ~ over thee, || For this purpose ~ $
84:722 || Surely in that moment ~ reserved for vengeance.
84:723-724
84:725 || I was cursed ~ $
84:728
84:731
84:732 || Oh! How unlike ~ $
84:733 || A gigantic monster ~ $
84:735
84:737 || Despair had ~ this misery. || Oh! With what ~ $
84:738-739
84:740 || I had determined ~ $
84:741 || Oh! When will ~ If I do, || Yet, when I am dead ~ $
= Walton’s last letters: the captain turns back
84:744 @August 26th, 17— || Sometimes he commanded ~ $
84:745
84:746
84:749
84:750 || This sentiment ~ to my fellow creatures. || My imagination was ~ creation of a man. || Despondency rarely ~ $
84:751 || I would reconcile ~ $
84:755 @September 2d
84:757
84:760 @September 5th
84:761-764
84:766
84:768 @September 7th
84:770 @September 12th
84:771-774
84:776 || When actuated ~ $
84:777
84:778 || That he should live ~ I hasten to their arms.
84:779-780
= The creature’s last words
84:781-783
84:785-787
84:788 || He,” he continued, ~ of its execution.
84:789 || Yet when she died! ~ of my despair. || The completion of ~ $
84:790
84:791 || ; when I die, ~ load my memory
84:792 || am an abortion,
84:793 || I have murdered ~ living thing. || There he lies, white ~ $
84:794 || My work is nearly ~ $
84:797
= The Pupil in Magic, by Goethe
1287:0-13
= The Book of the Machines, from Erewhon, by Samuel Butler
1906:495 @The writer who fears the machines || The largest of them ~ $
1906:497 || No class of beings ~ movement forward.
1906:498
1906:499 || It is possible ~ is not probable;
1906:503 || This is the green ~ $
1906:504 || Who shall say ~ ant-heap after all.
1906:507
1906:508 || If all machines ~ $
1906:549 || Among themselves ~ $
1906:551 @The writer who answered him || Man, he said ~ hundreds of miles away. || We do not use ~ $
1906:552 || The handle ~ $
= The Rime of the Ancient Mariner, parts 1 and 2
151:6-25 @Part the First
151:27-40 @Part the Second
= The Rime of the Ancient Mariner, parts 3 and 4
151:42-59 @Part the Third
151:61-75 @Part the Fourth
= The Rime of the Ancient Mariner, parts 5 to 7
151:77-102 @Part the Fifth
151:104-133 @Part the Sixth
151:135-159 @Part the Seventh
'''
if __name__=='__main__':main()
