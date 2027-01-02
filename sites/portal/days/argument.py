# Makes argument.js, chosen prose of the 1500s to the 1700s: essays, a novel, notes, a speech in print, and satire. (The name prose.js belongs to the Greek and Roman prose of lit9-4.)
#   3600 Montaigne (died 1592), Essays, translated by Charles Cotton (died 1687), edited by W. C. Hazlitt (1877; Hazlitt died 1913)
#   575 Francis Bacon (died 1626), Essays      |      996 Cervantes (died 1616), Don Quixote, translated by John Ormsby (1885; Ormsby died 1895)
#   18269 Pascal (died 1662), Pensées, translated by W. F. Trotter (1908; Trotter died 1945)      |      608 John Milton (died 1674), Areopagitica (1644)
#   1080 Jonathan Swift (died 1745), A Modest Proposal (1729)   |   18250 Swift, Prose Works, volume 7 (1905), for A Short View of the State of Ireland (1728)   |   623 Swift, The Battle of the Books and Other Short Pieces, for An Argument against Abolishing Christianity (1708)
#   letterslateigna01jekygoog Letters of the Late Ignatius Sancho (died 1780), fifth edition, London 1803, a scan from archive.org/details/letterslateigna01jekygoog        The numbers are Project Gutenberg book numbers.
# python3 argument.py <folder with those .txt files>      This is a selection for readers of 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except the slips of the web copies in SLIP below.
# Taken out without a mark: footnotes, their numbers, notes in square brackets, picture captions and chapter headings. Added: the labels in bold.
# The scan of Sancho's letter prints the old long s as f. It is put right in LETTER below, which was read against the page and is tested word by word against the scan.
# Left out on purpose: crude jokes, sexual matters, the worst pictures in A Modest Proposal, insults to peoples, games for money, Latin that is not needed. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
SLIP={'575':[('offer age to scom','offer age to scorn'),('and favor, gathered a force','and favor, gathereth a force')],'3600':[('They do, me, moreover','They do me, moreover'),('been ever been present','been ever present'),('from the the crowd','from the crowd'),('refusç','refuse'),('thinks fit How','thinks fit. How'),('with one sole now','with one sole now'),('In what they, wholly invent','In what they wholly invent'),('illegitimate, and only, forged','illegitimate, and only forged')],'623':[('paxodoxical','paradoxical'),('wit among as,','wit among us,'),('from such promises','from such premises')],'608':[],'18269':[('a hundred time wished','a hundred times wished')]}       # slips of the web copies, none of them changes the sense
B={}
for k in '3600 575 996 18269 608 1080 18250 623'.split():
    B[k]=[flat(x) for x in re.split(r'\n\s*\n',body(k)) if x.strip()]
    for a,b in SLIP.get(k,[]):
        assert any(a in x for x in B[k]),a
        B[k]=[x.replace(a,b) for x in B[k]]
LETTER='''REVEREND SIR, It would be an insult on your humanity (or perhaps look like it) to apologize for the liberty I am taking. . . . The first part of my life was rather unlucky, as I was placed in a family who judged ignorance the best and only security for obedience.—A little reading and writing I got by unwearied application.—The latter part of my life has been—thro' God's blessing, truly fortunate, having spent it in the service of one of the best families in the kingdom.—My chief pleasure has been books.—Philanthropy I adore.—How very much, good Sir, am I (amongst millions) indebted to you for the character of your amiable uncle Toby!—I declare, I would walk ten miles in the dog-days, to shake hands with the honest corporal.—Your Sermons have touched me to the heart, and I hope have amended it, which brings me to the point.—In your tenth discourse, page seventy-eight, in the second volume—is this very affecting passage—“Consider how great a part of our species—in all ages down to this—have been trod under the feet of cruel and capricious tyrants, who would neither hear their cries, nor pity their distresses.—Consider slavery—what it is—how bitter a draught—and how many millions are made to drink it!”—Of all my favorite authors, not one has drawn a tear in favor of my miserable black brethren—excepting yourself, and the humane author of Sir George Ellison.—I think you will forgive me;—I am sure you will applaud me for beseeching you to give one half-hour's attention to slavery, as it is at this day practised in our West Indies.—That subject, handled in your striking manner, would ease the yoke (perhaps) of many—but if only of one—Gracious God!—what a feast to a benevolent heart!—and, sure I am, you are an epicurean in acts of charity.—You, who are universally read, and as universally admired—you could not fail—Dear Sir, think in me you behold the uplifted hands of thousands of my brother Moors.—Grief (you pathetically observe) is eloquent;—figure to yourself their attitudes;—hear their supplicating addresses!—alas!—you cannot refuse.—Humanity must comply—in which hope I beg permission to subscribe myself, Reverend Sir, &c. IGN. SANCHO.'''
def clean(n,p):
    p=re.sub(r'\s*-{0,2}\[(?!ball\]|This is)[^\]]*\](?:--)?',lambda m:'—' if m[0].endswith('--') and n=='3600' and not p[m.end():m.end()+1].isspace() and p[m.end():m.end()+1]!='' else '',p) if n in('3600','18250','18269') else p
    if p.count(']')>p.count('['):p=p.replace(']','')
    p=p.replace('[ball]','ball').replace('_','').replace('--','—');p=re.sub(r' ?— ?','—',p) if n!='996' else p
    p=re.sub(r'(^|[\s(—“‘])"\s?',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'(?=[A-Z“])",r'\1‘',p)
    p=re.sub(r"[‘'](?=(?:[Tt]is|[Tt]was|[Tt]wixt|[Tt]will)\b)",'’',p)
    return p.replace("'",'’')
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. "3600:93-100" takes paragraphs. After ||, "a ~ b" is a piece to cut out, both ends cut. "@Label " after the numbers gives a label. "+" at the start of a line: joined to the paragraph before.
def main():
    S={};N=[];n=0;last=None;PIECE=[]
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        if l.startswith('LETTER'):S[n].append([0,LETTER.replace("'",'’')]);continue
        join=l[0]=='+';l=l.lstrip('+');r,*cuts=l.split(' || ');lab=None;used=set()
        if '@' in r:r,lab=r.split(' @')
        k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2])
        if last and last[0]==k and not lab:assert a>last[1],l
        if last and (k,a)!=(last[0],last[1]+1) and not lab and not join:S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            if re.search(r'\.jpg|^Full Size',B[k][i]):continue
            p=clean(k,B[k][i])
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                if x=='^':x=p[:6]
                if y=='$':
                    if x not in p:continue
                    y=p[-6:]
                if x not in p:continue
                j=p.index(x);q=len(p)-len(y) if c.endswith(' $') else p.find(y,j)
                if q<0:continue
                used.add(c);q+=len(y);p=p[:j].rstrip()+' . . . '+p[q:].lstrip()
            p=flat(p);p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p).strip()
            PIECE.append((n,p))
            if join and S[n]:S[n][-1][1]+=' '+p;continue
            S[n].append([0,p]+([lab] if lab and i==a else []))
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:14],c)
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw=' | '.join([' '.join(W(' '.join(clean(k,p) for p in v))) for k,v in B.items()])
    for k,p in PIECE:
        for q in p.split('. . .'):
            if W(q) and ' '.join(W(q)) not in raw:print('NOT IN THE BOOK',k,q[:90])
    # the letter against the scan: every word of ours must stand in the scan in order, once long s is allowed for
    t=rd('letterslateigna01jekygoog');t=t[t.index('first part') if 'first part' in t else t.index('LETTER XXXVI,'):];t=t[t.index('LETTER XXXVI,') if 'LETTER XXXVI,' in t[:9] else 0:]
    f=lambda x:re.sub(r'[^a-z]','',x.lower().replace('f','s'))
    import difflib
    sc=f(re.sub(r'Digitized by V?j?O?O?Q? ?I?C?','',t[:4200]));our=f(LETTER);m=difflib.SequenceMatcher(None,our,sc,False);good=sum(b.size for b in m.get_matching_blocks());print('letter: %d of %d signs found in the scan'%(good,len(our)))
    for i,k in enumerate(S,1):print('# part %d %s | %d words'%(i,N[i-1],sum(len(re.findall(r"[\w’-]+",p[1])) for p in S[k])))
    LOOK=re.compile(r'\b(whor\w*|pimp\w*|bastard\w*|rape\w*|dam?n\w*|breasts?|naked|bowels|dogs?|savages?|barbar\w*|pox|suicid\w*|hang\w*|gam(?:e|es|ing|ester\w*)|stakes?|wager\w*|dice|cards?|breeders?|carcass\w*|flay\w*|Moors?|Papists?|Popish|Popery|Turks?|Jews?|Mahom\w*|negr\w*|negur\w*|bitch|drunk\w*|lust\w*|chast\w*)\b',re.I)
    if '-l' in sys.argv:
        for k in S:
            for p in S[k]:
                for m in LOOK.finditer(p[1]):print(k,p[1][max(0,m.start()-50):m.end()+40])
    if '-p' in sys.argv:
        for k in S:
            print('\n=====',k,N[k-1])
            for p in S[k]:print((('['+p[2]+'] ') if len(p)>2 else '')+p[1]);print()
    open('argument.js','w',encoding='utf-8').write('// Chosen parts of Montaigne, Bacon, Don Quixote, Pascal, Areopagitica, Swift and a letter of Ignatius Sancho, in public domain texts. Made by days/argument.py\nTEXTS.argument='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
'''CUTS
= To the reader; Of idleness; how to learn (Montaigne)
3600:208 @To the Reader || If I had lived ~ quite naked.
3600:331 @Of Idleness || and as we see women ~ another kind of seed:
+3600:334
3600:337 || , for, as it is said
3600:340
+3600:343
3600:807 @Of the Education of Children (parts)
3600:816-817 || ’Tis a sign of crudity ~ $
3600:821
3600:827 || He is not obliged to discover ~ his acquisitions. || ’Tis, says Epicharmus ~ without soul. || A mere bookish learning ~ $
3600:837
3600:843 || : nor yet is arguing a trade ~ $
3600:847-848
= A friend: Estienne de la Boëtie (Montaigne)
3600:994 || In this second part ~ work—namely, || ; and it has since run ~ comparable to him. || , and some observations upon that edict ~ find a place
3600:1016 || He wrote an excellent Latin satire ~ $
3600:1018 || In this noble commerce ~ $
3600:1019 || When the philosopher Diogenes ~ demanded it.
3600:1027 || The ancient Menander ~ good earnest,
+3600:1030
+3600:1033
= Of Liars (Montaigne)
3600:346 || They do me, moreover ~ contrary to my humour.
3600:347 || That, like examples ~ benefit of memory. || : as I have observed ~ $
3600:348-349
3600:350 || If we did but discover ~ increase with them; and || An ancient father says ~ $
3600:353
= What do I know? (Montaigne)
3600:962 @That it is folly to measure truth and error by our own capacity (parts) || By how much ~ on the other hand,
+3600:965
+3600:968
3600:971
3600:976 || , we should observe the rule ~ $
3600:980 || Now, that which seems to me ~ less reverence than the rest.
3600:2304 @Apology for Raimond Sebond (parts) || Plato, in his picture ~ $
3600:2494 || ’Tis what Velleius ~ $
3600:2595 || ^ ~ and yet we are gravelled.
3600:2923 || ^ ~ endless matter:
= Of Truth; Of Adversity (Bacon)
575:17 @Of Truth
575:18 || One of the fathers ~ shadow of a lie. But
575:19
575:33 @Of Adversity || Bona rerum ~ mirabilia. || Vere magnum ~ Dei.
= Of Great Place (Bacon)
575:69 || Cum non sis ~ vivere. || Illi mors ~ sibi. || Et conversus Deus, ~ bona nimis; || Omnium consensu ~ affection.
= Of Friendship (Bacon)
575:167 || such as is found ~ fathers of the church. || The Latin adage ~ magna solitudo; because
575:168 || We know diseases ~ for the brain; but
575:169 || , naming them participes curarum ~ $
575:171 || It is not to be forgotten ~ but true; Cor ne edito; Eat not the heart. || So that it is in truth ~ $
575:172 || It was well said by Themistocles ~ in packs. || In a word, ~ $
575:173 || ; or that a gamester seeth always more than a looker-on || Heraclitus saith ~ certain it is, that
575:174
= Of Discourse; Of Atheism (Bacon)
575:198 @Of Discourse || That is a vein ~ bridled:
575:200 || As we see in beasts ~ the hare.
575:100 @Of Atheism || in the Legend, and the Talmud, and the Alcoran, || Epicurus is charged ~ subtlest philosophers. || ; when it is come to ~ populus ut sacerdos || , or melior natura || As it is in particular persons ~ $
= Don Quixote is made a knight, and meets the traders of Toledo (Part 1, chapters 3 and 4)
996:345 @Chapter 3
996:346 || , among others the Curing-grounds ~ divers other quarters, || , ruining maids and || For in those plains ~ very favourably regarded among knights-errant.
996:347-349
996:352 || and without actually breaking ~ in four. || Still louder shouted ~ insolence will be.”
996:353
996:354 || and the two damsels already mentioned, || Having done this, he directed ~ $
996:355
996:385 @Chapter 4
996:386-390
996:393
= The helmet of Mambrino (Part 1, chapter 21)
996:1019 || and Sancho was for going ~ to right
996:1020 || I say so because if last night ~ darkness of the night. I say this because,
996:1024-1026
996:1030-1032
996:1034-1039
996:1043 || than the Greeks did ~ as she is; || and I know it will never ~ my shoulders.
996:1044-1046
= The galley slaves (Part 1, chapter 22)
996:1075-1083
996:1086-1093
996:1100-1102 || “And I think so too,” ~ then
996:1111-1115
996:1119-1133
996:1134 || this one’s want of courage ~ that one’s
996:1135
996:1136 || Sancho was greatly grieved ~ $
996:1137 || , and had stripped the commissary to the skin
996:1138
996:1139 || “Don son of a bitch, ~ Paropillo, or whatever your name is,
996:1140 || , and they would have stripped off ~ prevented them || the ass with drooping head ~ by a stone;
= Don Quixote hears that he is in a book (Part 2, chapter 3)
996:2412 || though it made him uncomfortable ~ natural impulses.
996:2413 || , for, by the habit ~ first four orders,
996:2414-2421
996:2423-2432
= A letter of Ignatius Sancho to Laurence Sterne (Letter 36)
LETTER
= The adventure of the lions (Part 2, chapter 17)
996:2908-2913
996:2914 || I dare to dirty ~ wont to do.
996:2915-2920
996:2922-2929
996:2932
996:2933 || Sancho was weeping ~ $
996:2934
996:2938-2944
996:2946
996:2948
996:2949 || The first part of his history ~ $
996:2950 || A gallant knight shows ~ midsummer sun, and the bitter inclemency of the winter winds and frosts; || ; and believe me, Señor Don Diego ~ timid and cowardly.’
= The puppet show, and the Knight of the White Moon (Part 2, chapters 26 and 64)
996:3253 @Chapter 26 || ; and there you may see ~ $
996:3257 || Observe, too, how the emperor ~ set out on his journey at once. || Observe, too, a new incident ~ $
996:3259 || whom his wife ~ $
996:3261 || ^ ~ suffice it to observe how || , and without minding ~ style of riding || Go in peace ~ $
996:3263 || There was no want ~ mount, and
996:3264-3266 || and bring them back tied ~ dreadful sight
996:3269 || , knocking over some, decapitating ~ demolishing that || , King Marsilio badly wounded ~ split in two
996:3270 || those dogs ~ outrage upon them
996:3273 || , and above all without my ape ~ caught;
996:3274-3278
996:3292 || Before it was daylight ~ $
996:4584 @Chapter 64
996:4585 || ; and from your conditions I except ~ such as they be.
996:4586 || The viceroy, fancying ~ $
996:4587
996:4588 || ; drive your lance ~ my honour.
996:4589-4590
996:4593
= Man between two infinities (Pascal)
18269:222 || ^ ~ proportion there is....]
18269:223-226
18269:232
18269:236
18269:246 || Modus quo ~ $
18269:620 || Memoria hospitis ~ $
18269:622
18269:1127
18269:1129
18269:1131 || Ego vir videns.
18269:1175
18269:1508 @The way between
= Why we cannot sit still (Pascal)
18269:427 @Diversion || Diversion.—
18269:428-429
18269:430 || and the society of women, || in money won at play, or
18269:434
18269:438
18269:441-443 || and to fill the mind with its poison
18269:445
18269:447-448
18269:467 @Living in the minds of others
18269:522 @We never live, but we hope to live
18269:523
18269:1196 @Where rest is
18269:1346
= Reason, the heart, and the hidden God (Pascal)
18269:556 @To those who doubt || Order.—
18269:557
18269:574-575 || Thus our first interest ~ conduct. Therefore
18269:589 || Thus those who only feign ~ really capable of them.
18269:672
18269:724 || Nemo novit ~ $
18269:725 || So it tells us ~ $
18269:1649
18269:687 @“You must wager” (part of a long note) || Now, I have already shown ~ $
18269:690 || Who then will blame ~ examine this point, and say, || Reason can decide ~ $
18269:692 || Let us weigh the gain ~ these two chances. || —“That is very fine. ~ $
18269:695 || Learn of those who have been bound ~ $
18269:697
18269:699
18269:748 @Reason’s last step
18269:790
18269:792 || Submission.—
18269:802
18269:813
18269:1247
18269:1510
18269:1561-1562 || , of lust,
= Good and evil grow up together (Milton, Areopagitica)
608:4
608:12 || If ye be thus resolved ~ partial to yourselves; || For that part which preserves ~ $
608:42 || And therefore when he himself ~ heartiest feeder thrice as many meals.
608:43
608:44 || ; her whiteness ~ excremental whiteness || Which was the reason why ~ and yet abstain.
608:49 || Besides another inconvenience ~ uncorruptedness? And again,
= Who will license the licensers? (Milton, Areopagitica)
608:53 || And who shall silence ~ in chambers? || ; there are shrewd books ~ Mayors
608:55 || To sequester ~ placed us unavoidably.
608:56
608:57 || Banish all objects ~ managing of this point.
608:58
608:64
608:66 || When every acute reader ~ TIMES.
608:70 || That this is care ~ $
= The body of Truth (Milton, Areopagitica)
608:76
608:77 || as any lay Papist of Loretto
608:83
608:84 || We boast our light ~ evening or morning? || It is not the unfrocking ~ stark blind.
608:87
608:88 || I doubt not, if some great ~ $
608:89
608:96 || The temple of Janus ~ set open. And || would think of other matters ~ casements.
608:97 || , for then she speaks not true ~ $
608:99
608:103 || And were they but as the dust ~ utterly to be cast away.
608:106 || But of these sophisms ~ I skill not.
= A Short View of the State of Ireland (Swift)
18250:427-461 || for fear of my Lord Chief Justice ~ to betray both. || , but especially the women, || , neither succeeding in trees ~ $
18250:463 || Hence our increase of buildings ~ $
18250:465-466
18250:468-469
= A Modest Proposal: the plan (Swift)
1080:2
1080:5-8
1080:10 || I again subtract ~ within the year. || ; except where they are of towardly ~ $
1080:11-12
1080:13 || , whether stewed ~ $
1080:14 || twenty thousand may be reserved ~ females. That || , always advising ~ $
1080:16
1080:18 || ; and I believe no gentleman ~ dine with him || , the mother will have ~ $
1080:21 || ^ ~ be a loss to the publick, because they soon would become breeders themselves: and besides,
1080:23 || , and rotting,
= A Modest Proposal: the reasons, and the other plans (Swift)
1080:24
1080:26-27 || , besides the profit of a new dish ~ refinement in taste
1080:30 || We should soon see ~ $
1080:33 || , and gaming in our women || , wherein we differ even ~ Topinamboo || , nor acting any longer ~ city was taken
1080:34
1080:35 || , and flesh being ~ in salt
1080:36-37
= Against abolishing Christianity (Swift)
623:271 || I remember it was ~ voice of God.
623:272-274
623:275 || ; and would be full as absurd ~ $
623:276-277
623:278 || , that great bulwark ~ severe instance
623:279 || , according to the saying ~ $
623:282
623:283 || What if the men of pleasure ~ dose of physic? || Where are more appointments ~ gallantry?
623:285 || whoring, || pox, || Will not heydukes ~ $
623:287
623:294 || Who would ever have suspected ~ furnished him with readers?
623:297 || This was happily expressed ~ defy the parson.
623:298 || If, upon being rejected ~ $
623:299
'''
if __name__=='__main__':main()
