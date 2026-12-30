# Makes romance.js, chosen parts of five medieval romances and songs, from Project Gutenberg plain texts, all in the public domain in the United States:
#   14019 The Song of Roland, translated by John O'Hagan (1880; this text is the Harvard Classics reprint of 1910)
#   6088 The Lay of the Cid, translated by R. Selden Rose and Leonard Bacon (University of California Press, 1919)
#   831 Yvain, from Four Arthurian Romances by Chretien de Troyes, translated by W. W. Comfort (1914)
#   66084 Sir Gawain and the Green Knight, retold in modern prose by Jessie L. Weston (London: David Nutt, 1898)
#   1251 and 1252 Le Morte d'Arthur, volumes 1 and 2, by Sir Thomas Malory (Caxton's text of 1485, spelling modernized)
# python3 romance.py <folder with those .txt files>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that lines or whole paragraphs are left out there. No word is added or changed, except the printing slips listed in SLIPS.
# Taken out without a mark: footnotes and their numbers, verse numbers, stanza numbers and chapter headings. Very long paragraphs of Yvain and Malory are divided, so that they are easier to read on a screen.
# Left out on purpose: the worst wounds, torture and executions; insults to Muslims and to Jews that are not needed for the story; the beating of the Cid's daughters; a sneer at preachers in Yvain; the bedroom scenes in Gawain, except words about honor and courtesy;
# Lancelot's love affair with the queen; lines that make death look better than life. The lessons say so where it matters.
import re,json,sys,os
SLIPS={'14019':[("Chistians'","Christians'")],'6088':[('danghters','daughters'),('that he cloth for them','that he doth for them'),('that we re so','that were so'),('Aengalvon','Avengalvón'),('AIvar','Alvar'),('what e \'er','whate\'er'),('henchmen ~ What','henchmen? What'),
  ('over thee Jalón','over the Jalón'),('heheld','beheld'),("righteous,''",'righteous,"'),("'Yea' or 'Nay'!',","'Yea' or 'Nay'!\""),('two court have','two courts have'),('"Thou wretch','Thou wretch'),('God, what a noble vassal, an he had a worthy lord.','God, what a noble vassal, an he had a worthy lord."')],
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
L={n:RAW[n].split('\n') for n in ('14019','6088')}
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
HEAD=re.compile(r'^\s*(?:[IVXLC]+\.?|[A-Z][A-Z’\' ]+|[* ]+)\s*$')
# "= title" starts a part. "V6088 a ~ b" takes the lines of a poem from the next line that has the words a to the next line that has the words b. "831:313" takes a paragraph of that book. After ||, "a ~ b" is a piece to cut out, from words a to words b, both cut. After ++, "a ~ b" is a piece to keep, and all the rest of that paragraph is cut.
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if not l.strip():continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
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
                if cur and b=='6088' and t[0].islower() and len(t.split())<4:cur[-1]+=' '+t
                else:cur.append(t)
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
    raw=' | '.join(' '.join(W(re.sub(r'\[\d+\]','',v).replace('_',''))) for v in RAW.values())      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:90])
            m=re.search(r'\b(naked|entrails|brain\w*|bowels|guts|mistress|bed|womb|dogs?|devils?|black|lemans?|swoon\w*|Hebrews?|dice|betting|lottery)\b|[_+\[\]"]',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-60):m.end()+50].replace('\n',' / '))
    open('romance.js','w',encoding='utf-8').write('// Chosen parts of the Song of Roland, the Lay of the Cid, Yvain, Sir Gawain and Malory in public domain translations. Made by days/romance.py\nTEXTS.romance='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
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
= The closed doors of Burgos (The Lay of the Cid)
V6088 He turned and looked upon them, ~ Provender for a single day they dared not to him sell.
= The farewell (The Lay of the Cid)
V6088 Martin went back to Burgos but my lord ~ To the Abbey not a groatsworth of damage will I do.
V6088 I leave two daughters with you, but little girls they be. ~ more."
V6088 And the bells are rung for matins ~ And Thou didst rescue Daniel
V6088 And now the prayer is over ~ The God who gave us spirits shall give us aid also."
= A faithful friend (The Lay of the Cid)
V6088 When those tidings the Morisco Avengalvón had heard, ~ They asked for but an hundred; ten score had he forby.
V6088 And when Avengalvón was come, ~ Double will I repay it ere the third morning fall."
V6088 And loyally Avengalvón the Moor has served ~ In the city of Valencia the news thereof they bore.
= The lion gets loose (The Lay of the Cid)
V6088 The Cid lay in Valencia with all his men beside; ~ Sore grieved at what befell them were the Heirs of Carrión.
= The plot against Avengalvón (The Lay of the Cid)
V6088 And now the Heirs of Carrión have fettled them to fare. ~ He returned unto Molína like a man of prudent heart.
= The court at Toledo (The Lay of the Cid)
V6088 The King has ta'en my lord Cid's hand: ~ In this station will I tarry here with these men of mine."
V6088 For shame the Heirs of Carrión his gaze they could not meet. ~ "All of the claim is righteous," so the judges gave accord.
V6088 The swords them let us give him, for so the suit is done; ~ From us no further justice for the Cid Campeador."
V6088 "Thy favor, King Alfonso, our overlord art thou. ~ And his heart laughed within him, he was filled with all delight.
V6088 My lord the Cid the Campeador unto his feet rose he; ~ On others' goods they borrow, for their own will not suffice
= The third claim, and the end (The Lay of the Cid)
V6088 "In what thing I affronted you, ye Heirs of Carrión say, ~ I gave to you my daughters, and besides great wealth and gear.
V6088 Why took ye from Valencia
V6088 Alone in Corpes Forest ye cast ~ Let the Court judge;
V6088 Of kings' and emperors' daughters are we fit to win the hands; ~ Not worse therefor but better,
V6088 To Per Vermudóz Roy Diaz my lord the Cid looked now: ~ Tongue without hands, the manhood to speak where gottest thou?
V6088 For a wicked man and traitor thy person I arraign. ~ Whatever I have uttered shall then be known for true."
V6088 Soon as the suit was finished to the court two horsemen came, ~ I will grant the thing this day:
V6088 On Carrión's Heirs of knavery the three have put the brand, ~ May such a thing befall him,
V6088 His beard their lord Roy Diaz hard in his hand has ta'en: ~ Here takes the book an end.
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
