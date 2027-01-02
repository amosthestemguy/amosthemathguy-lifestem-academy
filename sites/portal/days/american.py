# Makes american.js, the readings of lit12-4: The Scarlet Letter and Moby-Dick in long chosen parts, and other American voices beside them.
# The numbers are Project Gutenberg book numbers.
#   25344 Nathaniel Hawthorne (died 1864), The Scarlet Letter   |   15 Herman Melville (died 1891), Moby-Dick
#   11030 Harriet Jacobs (died 1897), Incidents in the Life of a Slave Girl, edited in 1861 by Lydia Maria Child (died 1880)
#   12242 Emily Dickinson (died 1886), Poems, as edited in the 1890s by Mabel Loomis Todd (died 1932) and Thomas Wentworth Higginson (died 1911)
#   68129 Thomas Wentworth Higginson, Carlyle's Laugh and Other Surprises, 1909, for Dickinson's letters and his visit to her
#   2944 Ralph Waldo Emerson (died 1882), Self-Reliance
#   202 Frederick Douglass (died 1895), My Bondage and My Freedom   |   71893 the same, Life and Times
#   73923 Booker T. Washington (died 1915), My Larger Education   |   2376 the same, Up from Slavery
#   62940 Sui Sin Far, whose other name was Edith Maude Eaton (died 1914), In the Land of the Free   |   10376 Zitkala-Sa, or Gertrude Simmons Bonnin (died 1938), American Indian Stories
# Two shorter passages stand on E lines in lit12-4.txt: 6854 Anne Bradstreet (died 1672) to her children, as printed by Helen Campbell (died 1918), and 61931 Owen Chase (died 1869), his narrative of the whaleship Essex, 1821.
# python3 american.py <folder with those .txt files> [-p to print the parts]      This is a selection for readers of 17.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed.
# The pieces labelled "Our summary" are our own writing. They tell what happens in the parts left out, so that a student who reads only these pages can follow the whole story.
# Taken out without a mark: chapter headings, the underscores for italics, and the picture captions of these web copies. Added: the labels in bold, and one opening quotation mark that this copy of Moby-Dick lacks in chapter 93 (“Cut?”).
# Left out on purpose: every wish for death, a scourge used in secret, insults to peoples and to churches, a baptism in the devil's name, the worst cruelty of slavery, one slur in Jacobs, oaths, and the coarser jokes. The lessons say so.
import re,json,sys,os
rd=lambda n:open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
def body(n):t=rd(n);return t[t.index('*** START'):t.index('*** END')]
flat=lambda x:re.sub(r'\s+',' ',x).strip()
B={}
for k in '25344 15 11030 12242 68129 2944 202 71893 73923 2376 62940 10376'.split():
    R=[x for x in re.split(r'\n\s*\n',body(k)) if x.strip()]
    B[k]=['\n'.join(flat(y) for y in x.strip().split('\n')) if k=='12242' or (k,i) in {('15',j) for j in range(289,294)} else flat(x) for i,x in enumerate(R)]
B['12242']=[re.sub(r'\n[IVXLC]+\.$','',x) for x in B['12242']]
B['15']=[x.replace('interrogatively, Cut?”','interrogatively, “Cut?”') for x in B['15']]
B['25344']=[x for x in B['25344'] if not x.startswith('[Illustration')]
def clean(k,p):
    p=p.replace('_','').replace('--','—')
    p=re.sub(r'(^|[\s(—“‘])"',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'(?=(?!T(?:was|is)?\b)[A-Z“])",r'\1‘',p)
    return p.replace("'",'’')
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. "15:93-100" takes paragraphs. After ||, "a ~ b" is a piece to cut out, both ends cut; ^ is the start and $ the end of a paragraph. "@Label" after the numbers gives a label. "+" at the start of a line: joined to the paragraph before. "> " starts a summary of our own.
# headings of the old book, which may be left out without a mark
HEAD=re.compile(r'(?:[IVXL]+\.?|CHAPTER [IVXLC]+\.?|[A-Z][A-Z ’\',.;—-]+|\* .*\*|EPILOGUE\.|—+)$')
def main():
    S={};N=[];n=0;last=None;PIECE=[]
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        if l[:2]=='> ':S[n].append([0,l[2:],'Our summary']);last=None;continue
        join=l[0]=='+';l=l.lstrip('+');r,*cuts=l.split(' || ');lab=None;used=set()
        if '@' in r:r,lab=r.split(' @')
        k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2])
        if last and last[0]==k and k!='12242':assert a>last[1],l
        gap=last and not join and last[0]==k and k!='12242' and any(not HEAD.match(B[k][i]) for i in range(last[1]+1,a))
        if gap:S[n].append([0,'. . .'])
        last=(k,z)
        for i in range(a,z+1):
            if HEAD.match(B[k][i]):continue
            p=clean(k,B[k][i]);v=int(k=='12242' or '\n' in p)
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
    LOOK=re.compile(r'\b(corpses?|scourge|suicid\w*|Popish|Papist\w*|savages?|pagans?|heathen\w*|barbar\w*|Turk\w*|damn\w*|negro\w*|nigg\w*|squaws?|Chinam[ae]n|cannibals?|idiot\w*|slaves?|to die|wish(?:ed)? (?:to|for) d\w+|bosoms?|lust|mongrel|dead-eyed|yellow|tawny|swarthy|Indians?)\b',re.I)
    for k in S:
        h={m[0].lower() for p in S[k] for m in LOOK.finditer(p[1])}
        if h:print('LOOK',k,sorted(h))
    if '-p' in sys.argv:
        pick=[int(x) for x in sys.argv[sys.argv.index('-p')+1:]] or list(S)
        for k in pick:
            print('\n=====',k,N[k-1])
            for p in S[k]:print(('[%s] '%p[2] if len(p)>2 else '')+p[1]+'\n')
    here=os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here,'american.js'),'w',encoding='utf-8').write('// Chosen parts of The Scarlet Letter, Moby-Dick and other American books, in public domain texts. Made by days/american.py\nTEXTS.american='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
'''CUTS
= The Scarlet Letter, chapters 1 and 2: the prison door
25344:137-139 @Chapter 1. The Prison-Door || The founders of a new colony ~ Certain it is, that,
25344:142 @Chapter 2. The Market-Place || Amongst any other population ~ an inference of this kind could not so indubitably be drawn. || It might be that a sluggish ~ to die upon the gallows. In either case, || Meagre, indeed, ~ $
25344:144-150 || ^ ~ whom he thus drew forward;
25344:151
25344:152 || Those who had before known ~ exquisitely painful in it.
25344:153
25344:158-159 || A crowd of eager ~ on her breast. || , which now, for two or three ~ terrorists of France || There can be no outrage ~ ugly engine.
25344:161 || The witnesses of Hester ~ meeting-house, looking down upon the platform. || When such personages ~ effectual meaning.
25344:162 || Reminiscences ~ $
25344:163 || Next rose before her ~ crumbling wall.
25344:164
= The Scarlet Letter, chapter 3: the scaffold
25344:167 @Chapter 3. The Recognition || ; but the red men ~ from her mind || of civilized and savage costume
25344:168 || Although, by a seemingly ~ abate the peculiarity,
25344:169-171
25344:172 || and his savage companion
25344:173 || among the heathen-folk,
25344:174-180
25344:181 || Such an interview, perhaps, ~ matronly veil, at church.
25344:182
25344:183 || It was the place whence ~ in those days. || , with four sergeants ~ guard of honor || He wore a dark feather ~ hoped so little.
25344:184 || He looked like the darkly ~ $
25344:185-187
25344:188 || His eloquence ~ in his profession. || Therefore, so far ~ $
25344:189-193 || So powerful seemed ~ $
25344:194-199
25344:200 || So forcibly ~ infernal pit. || In this state, ~ with its trouble.
= The Scarlet Letter, chapters 4 and 5: the physician and the needle
> At the prison that evening Hester is ill with misery, and her baby cries in pain. The jailer brings a doctor. He is the stranger from the crowd, who now calls himself Roger Chillingworth. He is Hester’s own husband.
25344:207 @Chapter 4. The Interview || Nor did his demeanor ~ himself and her.
25344:208-213 || The physician, as he had ~ another draught.
25344:214
> She asks him, in fear, whether the cup is poison. It is not.
25344:216
25344:218 || I might have known that, as ~ $
25344:219-235
25344:239 @Chapter 5. Hester at Her Needle || Then, she was supported ~ ordeal of her ignominy. || But now, with this unattended walk ~ through the present grief. || The days of the far-off ~ $
25344:241 || Over and over again ~ bar it in its dungeon.
25344:242 || It had been built ~ of the emigrants. || A clump of scrubby ~ to be, concealed.
> Hester earns her bread by sewing. Her work is so fine that the Governor himself wears it. But no one ever asks her to sew a white veil for a bride.
25344:245 || The child’s attire, ~ of it hereafter. || She had in her nature ~ rejected it as sin.
25344:246 || With her native energy ~ brow of Cain. || Every gesture ~ human kind. || These emotions, ~ tenderest spot. || Dames of elevated ~ ulcerated wound.
25344:247 || Therefore, first allowing her ~ babbled it unconsciously. || It seemed to argue ~ shrieked it aloud! || Its cool stare ~ $
25344:248
25344:249 || What were they? ~ so distinct—as truth? || Her imagination ~ of her life. || It perplexed ~ $
= The Scarlet Letter, chapters 6 to 10: Pearl, the minister and the leech
25344:253 @Chapter 6. Pearl || Yet these thoughts ~ would be good. || How strange it seemed ~ features of this child! || , whose innocent life ~ guilty passion || —For so had Hester ~ by the comparison. || Day after day ~ $
> Pearl grows up quick, lovely and wild. Her mother dresses her in crimson and gold, so that she looks like the scarlet letter come to life.
25344:264 || But, whether from pride ~ wild eyes. || At last, her shot ~ $
25344:265-266
25344:271-276 || ; for it was often ~ deepest suffering
> When Pearl is three, Hester hears that the leaders of the town mean to take the child away from her. She goes to the Governor’s hall to plead. The Governor is there with old Mr. Wilson, the young minister Mr. Dimmesdale, and Roger Chillingworth.
25344:317-320 @Chapter 8. The Elf-Child and the Minister || Were it not, thinkest ~ truths of heaven and earth?
> The Governor asks old Mr. Wilson to test the child. “Who made thee?” he asks her. Pearl knows the right answer, but she will not give it. She says that her mother plucked her off the bush of wild roses by the prison door. The Governor is shocked, and Hester takes hold of the child.
25344:329
25344:331 || Thou wast my pastor ~ which these men lack!—
25344:332 || He looked now more ~ $
25344:333-335 || God gave her the child, ~ mortal being can possess. || , and made of no account ~ holy love || It was meant, doubtless ~ $
25344:337-338 || to be trained up ~ Creator’s sacred pledge,
25344:340 || Care must be had ~ $
25344:341 || ; while the shadow ~ vehemence of his appeal || ; a caress so tender ~ gentleness as now || —for, save the long-sought ~ to be loved,—the minister || Little Pearl’s unwonted ~ $
> The minister’s health grows worse. The good people of the town are glad when Roger Chillingworth, that clever doctor, moves into the same house to take care of him. An old word for a doctor is a leech.
25344:373 @Chapter 10. The Leech and His Patient || ; or, rather, like a sexton ~ mortality and corruption || He had begun ~ on himself.
25344:379-382 || —for it was ~ or inanimate,—
25344:383 || The heart, making ~ $
25344:384-385
25344:386-388 || If they would serve ~ penitential self-abasement! || Their love for man ~ breed within them.
25344:390 || ; until, coming to ~ dance upon it || Pearl looked as beautiful ~ human contact.
25344:394 || Detecting his emotion ~ ecstasy.
25344:396-397
> The doctor now says that the minister’s sickness is a strange one, and hard to name.
25344:403-409 || —but standing up, ~ misshapen figure,— || You, Sir, of all men ~ $
> Some days later the minister falls asleep in his chair at noon. The doctor comes in softly and opens the front of the sleeping man’s robe.
25344:415-416 || With what a ghastly ~ upon the floor!
= The Scarlet Letter, chapters 11 and 12: the minister alone
25344:423 @Chapter 11. The Interior of a Heart || His intellectual gifts, ~ his daily life. || There were scholars ~ $
25344:424 || ^ ~ doom to totter. || The virgins of his church ~ $
25344:425-426 || Could there be plainer ~ which he defiled? Not so, indeed!
25344:427 || ^ ~ as an act of penance. || In these lengthened vigils ~ pitying glance towards her son!
25344:429
25344:432-433 @Chapter 12. The Minister’s Vigil || If the same multitude ~ peril of discovery. || , without other risk ~ prayer and sermon || in his closet, wielding the bloody scourge || Poor, miserable man! ~ $
25344:434-435 || On that spot ~ bodily pain. || , and was beaten ~ to and fro
25344:436 || The shriek had perhaps ~ through the air. || At one of the chamber-windows ~ $
25344:438 || The Reverend Mr. Dimmesdale noted ~ which he now heard || It threw a gleam ~ for the doorstep. || ; and that the gleam ~ long-hidden secret || And now, surrounded ~ $
25344:439-441 || When the light ~ $
25344:443-459
25344:461 || The wooden houses ~ ever borne before.
25344:464-465 || or it might well be ~ upon his victim. Certainly, || So vivid was the expression ~ $
25344:466-479 || At all events, if it involved ~ bewilderment of his mind. || Aha! see now, ~ grow upon you.
25344:480-483
= The Scarlet Letter, chapters 13 and 14: Able, and the leech
25344:487 @Chapter 13. Another View of Hester || As is apt to be the case ~ original feeling of hostility. || Then, also, the blameless ~ $
25344:488 || It had even thrown ~ could reach him. || In such emergencies, ~ looked forward to this result.
25344:490 || ^ ~ public morals. || Then, it is true, ~ $
25344:492 || It was an age ~ knocking at her door.
25344:495
25344:496 || It was impossible ~ delicate springs of Mr. Dimmesdale’s nature. || Her only justification ~ it might yet be possible.
25344:497
25344:501-505 @Chapter 14. Hester and the Physician
25344:506 || It was not so much ~ alertness. || It seemed to be ~ $
25344:507-511
25344:512 || Yet it was not ~ keep your counsel.
25344:513-514
25344:515 || But for my aid, ~ I could reveal a goodly secret!
25344:517 || Better had he died at once! || With the superstition ~ beyond the grave.
25344:518 || It was one of those ~ $
25344:519-520 || But all my life ~ benefits conferred.
25344:521-527
25344:528 || So far as concerns ~ implore thy mercy.
25344:529-532
= The Scarlet Letter, chapters 17 to 19: the forest
> Hester waits for the minister on a path in the forest, where he will pass on his way home from visiting the sick. Pearl plays by a brook. The minister comes slowly along the path, alone, with his hand on his heart.
25344:607-609 @Chapter 17. The Pastor and His Parishioner
25344:611-613
25344:614 || So strangely ~ passing moment. || They now felt ~ $
25344:616-621
25344:622 || Canst thou deem it ~ what they idolize?
25344:623-624 || Had I one friend, ~ $
> Then Hester tells him that he has an enemy, and that the enemy lives in his own house.
25344:631
25344:632 || —intermixed, ~ softer qualities— || But his character ~ temporary struggle.
25344:633-634
25344:637-639
25344:640 || ; it was the point ~ as it stole along;— || The forest was obscure ~ $
25344:643
25344:647
25344:650-652
25344:653 || Deeper it goes, ~ There thou art free!
25344:655-656 || And what hast thou ~ too long already!
25344:657 || It shall not cumber ~ cross the sea. || Be, if thy spirit ~ lie down and die! || Why shouldst thou ~ powerless even to repent!
25344:658 || I must die here!
25344:661-663
25344:668 @Chapter 18. A Flood of Sunshine || At the head of ~ hemmed him in.
25344:669 || ^ ~ which he was now expiating. And be || It may be watched ~ $
25344:670-672 || But now,—since ~ before his execution? || Or, if this be ~ by pursuing it!
25344:674-675
25344:676 || With a hand’s breadth ~ $
25344:677 || By another impulse, ~ long so pale. || All at once, as with ~ $
25344:680-682 || Thou hast seen her, ~ how to deal with her.
> Pearl comes to the edge of the brook. She sees her mother without the scarlet letter, and she will not cross. She points and cries out until Hester picks up the letter and puts it on again.
25344:716-717 @Chapter 19. The Child at the Brook-Side
25344:720-725
25344:726 || It was only by ~ each and all. || , until the unwelcome kiss ~ $
> She washes off the minister’s kiss in the water of the brook. Then she stands apart and watches them while they make their plans.
= The Scarlet Letter, chapters 22 and 23: the holiday
> The minister and Hester plan to sail for England with Pearl in four days. The minister goes home strangely changed and full of life. He is glad of one thing: he will still be there to preach the great sermon on Election Day, when the colony gets a new Governor. On the holiday Hester stands in the market-place, near the scaffold. The captain of the ship tells her that a doctor named Roger Chillingworth has paid to sail with them. She looks up. The old man is smiling at her across the crowd. Then the procession comes by, with music, soldiers, rulers and the minister. He walks with new strength and does not look at her. The people go into the church, and there is no room for Hester inside.
25344:806 @Chapter 22. The Procession || It was in sufficient ~ $
25344:807 || ^ ~ of plaintiveness. || But even when ~ cry of pain. || It was this profound ~ $
25344:808 || If the minister’s ~ $
25344:816 || Unscrupulous as it was, ~ among her people. || (their own interest ~ others feel) || Hester saw and ~ $
25344:817
25344:820 @Chapter 23. The Revelation of the Scarlet Letter || There was a momentary ~ $
25344:821 || The street and ~ tell or hear. || Its influence could ~ $
25344:822 || He stood, ~ Election Sermon.
> The procession forms again to go to a great dinner. The people shout for joy when they see the minister.
25344:826 || The shout died ~ glimpse of him. || The glow, ~ late-decaying embers.
25344:827 || He still walked onward, ~ tempt him forward. || , where, long since, ~ ignominious stare
25344:829-835 || , with the bird-like ~ characteristics, || Be that as it might, ~ $
25344:836 || , and so perplexed ~ or to imagine any other, || Old Roger Chillingworth ~ $
25344:837-840 || Yet he trembled, ~ upon his lips.
25344:841 || ; so we may both die ~ $
25344:842-843 || , as knowing that ~ laid open to them || The sun, ~ $
25344:844-846 || Wherever her walk ~ round about her. || It seemed, at ~ striving for the mastery with him.
25344:847-856
= The Scarlet Letter, chapter 24: the end
25344:860 @Chapter 24. Conclusion || Some affirmed that ~ torture on himself. || Others contended ~ poisonous drugs. || The reader may ~ $
25344:861 || It was to teach them, ~ look aspiringly upward.
25344:862 || ^ ~ foregoing pages.
25344:863 || But, to all these ~ $
25344:864 || , of which Governor ~ executors,
25344:865 || Not improbably, ~ devoutest Puritan among them all. || For many years, ~ grew into a legend.
25344:866
25344:867 || None knew ~ of a woman’s gentle happiness. || In the cottage ~ $
25344:869-871
= Moby-Dick, chapters 1 and 13: Ishmael and Queequeg
> A young man who has taught in a country school is telling his own story. “Call me Ishmael,” he says. When his heart is heavy and his purse is empty, he goes to sea. He thinks that all men feel something of the same pull toward water.
15:126-128 @Chapter 1. Loomings
15:129 || There stand his trees, ~ water there! || Why did the poor poet ~ Rockaway Beach?
15:131
15:132 || Who aint a slave? Tell me that.
15:137 || , and land on barbarous coasts || Not ignoring ~ $
15:138
> On a freezing night in New Bedford the inn has one bed left, and Ishmael must share it with a harpooner from a far island in the South Seas. The man comes in late, tall and tattooed, with a small wooden idol. Ishmael is badly frightened. Then he looks again, thinks better of the stranger, and sleeps as well as he ever did. The man’s name is Queequeg. In a few days the two are fast friends, and they set out together for Nantucket.
15:344 @Chapter 13. Wheelbarrow
15:347 || ^ ~ young colt his snortings.
15:348 || His dusky nostrils ~ pointed teeth. || as a slave before the Sultan || ; as though a white man ~ whitewashed negro || the brawny savage
15:350-353
15:355-356
= Moby-Dick, chapters 7 to 9: the chapel and Father Mapple’s sermon
15:262 @Chapter 7. The Chapel
15:263 || ^ ~ stubborn storm.
15:264
15:266
15:269 || This savage was the only ~ on the wall. || Whether any of ~ I knew not;
15:270 || As well might ~ $
15:273 || ^ ~ immortal by brevet. || And therefore three cheers ~ $
> The chaplain, Father Mapple, was once a sailor and a harpooner. His pulpit is shaped like the bow of a ship. He climbs up to it by a rope ladder and pulls the ladder up after him.
15:285-287 @Chapter 9. The Sermon
15:289-293
15:294
15:295 || How billow-like ~ is about us!
15:296 || There lurks, perhaps, ~ Straits of Gibraltar. || In their gamesome ~ missing murderers from Sodom.’ || So disordered, ~ stranger’s evil eye. || Jonah sees this; ~ $
15:298 || Then the Captain knows ~ $
15:299
15:301 || He sees no black sky ~ fast asleep. || But at that moment he is ~ $
15:302 || The eager mariners ~ $
15:303 || Straightway, he ~ still are pitiful. || , since he but too well ~ his deserts,—
15:304 || He goes down in ~ upon his prison.
15:308 || How being an anointed ~ world of woe bowled over him. || Then God spake unto ~ dry land;’
15:309-311
= Moby-Dick, chapters 16, 19, 26 and 28: the ship and her captain
> At Nantucket, Ishmael chooses a ship for them both. She is the Pequod, an old whaler with whale teeth set along her rails. Captain Peleg, one of her owners, takes him on.
15:400-402 @Chapter 16. The Ship
15:459 || ^ ~ into his hands.
15:460-461
15:462 || , as well as ’mong the cannibals
15:463
15:464 || ’Twas a foolish, ~ tell thee the same. || and savage sometimes
15:465 || ^ ~ painfulness concerning him. || And yet I also felt ~ $
15:529 @Chapter 19. The Prophet
15:530 || A confluent ~ $
15:531-537
15:538-539
15:541-547
15:548-550
15:551-555
15:559-561
15:677 @Chapter 26. Knights and Squires || His pure tight skin ~ in all climates. || Yet, for all his ~ inward presentiments were his. || And if at times ~ perilous vicissitudes of the fishery.
15:679 || Wherefore he had no fancy ~ persisted in fighting him.
15:680 || ^ ~ all his courage up.
15:681 || ^ ~ all his fellows should run to throw their costliest robes. || That immaculate ~ permitting stars.
15:696 @Chapter 28. Ahab
15:697 || Every time I ascended ~ Cape man. || Now, it being ~ weather behind us.
15:698 || But once Tashtego’s ~ $
15:699 || barbaric || ^ ~ hardly noted that || “Aye, he was ~ $
15:700
15:702
= Moby-Dick, chapter 36: the quarter-deck
15:819-820 @Chapter 36. The Quarter-Deck || Did you fixedly ~ $
15:821
15:823-825
15:826 || With bent head ~ this did not last long.
15:827-836
15:838-840
15:842-846
15:847 || Death and devils! men,
15:848-855
15:856 || Look! see yonder Turkish cheeks ~ torrid life they feel! || But not my master, ~ doltish stare! || See yonder Chilian! ~ thy one tost sapling cannot, Starbuck!
15:857-858
15:859-860 || But those wild eyes ~ $
15:861 || It spiralizes in ye; ~ this way it comes. || Hand it me—here’s ~ $
15:863-864 || Perchance, too, ~ need it not. || my three pagan kinsmen there—yon || What, when the great Pope ~ bend ye to it.
15:865-867
= Moby-Dick, chapter 41: the white whale
15:987 @Chapter 41. Moby Dick
15:1005 || , as an Arkansas duellist at his foe, || No turbaned Turk, ~ seeming malice.
15:1006 || Human madness ~ Highland gorge. || That before living agent, ~ its own mad mark;
15:1008
15:1009 || Nor is it so very ~ to the attack.
15:1010 || , too, chiefly made up of mongrel renegades, and castaways, and cannibals
= Moby-Dick, chapters 60, 72 and 87: a line, a rope and a calm
15:1418 @Chapter 60. The Line
15:1421 || Towards the stern ~ axis of the cheese. || Some harpooneers ~ $
15:1424 || From the chocks ~ $
15:1425 || ; so that to the timid eye ~ festooning their limbs || , when thus hung in hangman’s nooses || , with a halter around every neck, as you may say
15:1426-1427 || ; and only by a certain ~ pierce you out || And if you be ~ $
15:1614 @Chapter 72. The Monkey-Rope || ^ ~ in that hole? || But in very many ~ tread-mill beneath him.
15:1615 || Being the savage’s bowsman, ~ in his boat (the second one from forward), || You have seen Italian ~ long cord.
15:1616-1617 || Therefore, I saw ~ jam him—still further pondering, I say, || [15]
15:1619
15:1621 || But poor Queequeg, I suppose, ~ $
15:1622
15:1888 @Chapter 87. The Grand Armada || One of these little ~ $
15:1894 || ; yea, serenely revelled in dalliance and delight
= Moby-Dick, chapters 93 and 96: Pip, and the fire
> Pip is a Black boy, small, bright and merry, who loves to play his tambourine. His work is to keep the ship while the others are out in the boats. Then one of Stubb’s oarsmen is hurt, and Pip has to take his place.
15:2024-2025 @Chapter 93. The Castaway
15:2026 || He hated Pip for a poltroon.
15:2027 || Damn him,
15:2028 || the poor little negro was assailed by yells and execrations from the crew. || Tranquilly permitting ~ wholesome advice. || Now, in general, ~ for the future;
15:2029 || Bobbing up and down ~ head of cloves.
15:2030
15:2031 || the poor little negro || ; though, indeed, such ~ $
15:2032 || ; but from that hour ~ they said he was || ; and among the joyous, ~ colossal orbs
15:2063 @Chapter 96. The Try-Works || So the pitch and ~ $
15:2064 || Standing on this were ~ sullen heaps. || Their tawny features, ~ emblazonings of the works. || as their uncivilized laughter ~ forks and dippers; || savages, and laden with || , and burning a corpse,
15:2065-2067
15:2068 || calls Cowper, ~ therefore jolly;—
15:2069
= Moby-Dick, chapters 99 and 109: the gold coin and the leaking oil
15:2088 @Chapter 99. The Doubloon || , except to sell ~ $
15:2089 || , raked somewhere ~ Pactolus flows || Nor, though placed ~ left it last.
15:2091-2094 || ; and it had been cast ~ no autumn || ; while arching over ~ at Libra || Born in throes, ~ pangs! So be it, then!
15:2096
15:2283 @Chapter 109. Ahab and Starbuck in the Cabin || [21]
15:2286-2302 || , with a daring so ~ distrustful of itself
= Moby-Dick, chapters 113 to 123: the forge, the storm and the musket
> The ship’s blacksmith is old Perth. He lost his home and family through drink, and he went to sea with a broken heart. Ahab comes to him at the forge.
15:2342 @Chapter 113. The Forge || , with one hand holding ~ forge’s lungs, || ; till at last, Perth, ~ $
15:2346-2350
15:2351 || if thou could’st, ~ between my eyes. 
15:2352-2354
15:2355 || like glue from the melted bones of murderers
15:2356
15:2359-2365
> Ahab will not cool the barbs in water. He has them cooled in blood, and he calls on the devil to bless the harpoon.
15:2374 @Chapter 114. The Gilder || ; and the distant ship ~ $
15:2376-2377 || Our souls are like ~ $
> Then a typhoon strikes the ship. It tears her sails to rags and breaks the stern of Ahab’s own boat.
15:2447 @Chapter 119. The Candles || Now jump ~ $
15:2449 || , heedless of ~ $
15:2454-2457
15:2466
15:2468 || , whom on these seas ~ bear the scar; I now know thee, thou clear spirit, || No fearless fool ~ $
15:2471-2475
> The storm passes in the night and the wind turns fair. Starbuck goes down to tell the captain, who is asleep in his cabin. The muskets stand in a rack by the door.
15:2504 @Chapter 123. The Musket || The cabin lamp ~ roar of the elements.
15:2505 || Does he not say he ~ no lightning-rods? || Yes, it would make him ~ would not be his. || Not reasoning; ~ Great God forbid!— || What! hope to wrest ~ long intolerable voyage. || Is heaven a murderer ~ skin together?—
15:2506-2510 || The wind has gone ~ heads her course.
= Moby-Dick, chapters 110 to 126: a coffin and a hand
15:2306 @Chapter 110. Queequeg in His Coffin || poor pagan companion, and
> He had been working for days in the cold and wet at the bottom of the ship.
15:2308 || ^ ~ sill of the door of death. || by the side of this waning savage || , and saw as strange ~ Zoroaster died || So that—let us say it again—
15:2309 || ; and upon inquiry, ~ milky way || No: he desired ~ $
15:2310 || There was some heathenish, ~ to be made. || , regularly chalking ~ rule
15:2311
15:2315 || He lay without moving ~ composed countenance in view.
15:2316
15:2317 || But if the currents ~ water-lilies, will ye || Now, Queequeg, die; ~ $
15:2318
15:2320-2321
15:2323 || And this tattooing, ~ $
> Some time later an old sailor is hauling in a line that measures the ship’s speed. Pip runs up and talks wildly to him.
15:2555 @Chapter 125. The Log and Line || A hatchet! ~ in no cowards here.
15:2556 || , thou crazy loon
15:2557 || “The greater idiot ever scolds the lesser,”
15:2558-2562 || One hundred pounds ~ known by that!
15:2563 || Lo! ye believers ~ love and gratitude.
> A sailor falls from the mast and is lost, and the ship’s life-buoy sinks after him. Queequeg points to his coffin.
15:2577-2584 @Chapter 126. The Life-Buoy
= Moby-Dick, chapters 128 to 132: the Rachel, and a tear
15:2613 @Chapter 128. The Pequod Meets the Rachel || At the time ~ $
15:2615-2616
15:2617 || and would then ~ descending her side. || A few keen pulls, ~ $
15:2618
15:2619 || After a keen sail ~ often happens. || There was some ~ increase her distance from it. || But the rest of ~ aboard, || —stunsail on stunsail— || But though when ~ till day light;
15:2620
15:2622-2623
15:2625 || Nor does it ~ $ || ; as that for a time, ~ majority first
15:2626-2631
15:2635-2636 @Chapter 129. The Cabin
15:2637 || and a black! and crazy!—
15:2638 || , for all the blackness of his living skin
15:2639-2641
15:2677 @Chapter 132. The Symphony
15:2683
15:2684-2687
15:2688 || Guinea-coast slavery of solitary command!— || , leaving but one ~ marriage pillow || —more a demon than a man!— || Locks so grey ~ out some ashes! || crack my heart!—stave my brain!— || Aye, I widowed ~ aye, aye! what
15:2689-2692
15:2693 || Look! see yon Albicore! ~ dragged to the bar? || But it is a mild, ~ $
15:2694 || to a corpse’s hue
= Moby-Dick, chapters 133 and 134: the chase, first and second day
> One more thing must be told. Ahab has a boat’s crew of his own, whom he hid on the ship at first. Their chief is Fedallah, a silent old man who is called the Parsee. He has made Ahab a strange promise. Before Ahab can die, Fedallah must die first. Ahab must see two hearses on the sea, one not made by human hands, and one made of American wood. And only a rope can kill him. So Ahab believes that he is safe.
15:2700 @Chapter 133. The Chase. First Day
15:2705
15:2707-2709 || “He’s going to sound! ~ $
15:2713 || But these were broken ~ $ || and on either hand ~ by his side.
15:2714 || Not the white bull ~ in Crete;
15:2716
15:2718
15:2719
15:2720 || ^ ~ in the sea. || Then, calling ~ $
15:2722 || With unastonished eyes ~ $
15:2723 || And now, while ~ impossible to withstand, then it was that || These floated aside, ~ $
15:2724
15:2727 || The sight of the ~ Maccabees. || From the boat’s fragmentary ~ $
15:2728-2730 || Far inland, ~ $
15:2732-2736
15:2738
15:2741-2742
15:2761 @Chapter 134. The Chase. Second Day
15:2769 || But ere that close ~ $
> The whale tangles the three boats in their own lines. He smashes Stubb’s boat against Flask’s. Then he comes up under Ahab’s boat and throws it into the air.
15:2775-2776
15:2785-2786
15:2790
15:2791 || What death-knell ~ belfry.
15:2792 || Shall we be towed ~ infernal world?
15:2793 || , of late I’ve ~ one another’s eyes. But || ’Tis Ahab—his body’s ~ $
= Moby-Dick, chapter 135 and the Epilogue: the chase, third day
15:2800 @Chapter 135. The Chase. Third Day
15:2806
15:2810 || On deck there!— ~ I must down. || What’s this?—green? ~ pilot; and yet || But where? ~ $
15:2812-2822
15:2824-2825
15:2827 || Oh! my God! ~ dim. || Strangest problems ~ $
15:2830-2831
> The whale turns, and all the men cry out. The body of Fedallah is tied to its side by the tangled lines. This is the first hearse, not made by human hands.
15:2834 || Down, men! ~ $
15:2836
15:2837 || One after the other, ~ new irons and lances. || And now marking ~ $
15:2842 || , which, thrown off ~ Monadnock hump
15:2843
15:2845-2848
15:2850
15:2851 || Up helm, I say— ~ Steady! helmsman, steady. || Oh, all ye sweet ~ fainting fit.
15:2854 || ^ ~ darted from their various employments; || Like dislodged ~ necks.
15:2855-2856
15:2857 || thou damned whale! || Oh! ye three ~ haughty helm, and || Ho, ho! from all ~ of my death!
15:2858 || and voicelessly as Turkish mutes bowstring their victim,
15:2859-2865 || pagan || savage beneath
= Harriet Jacobs: seven years under a roof
11030:10-12 || I have concealed ~ $ || This has not left me much leisure ~ $ || When I first arrived ~ presumptuous. || Only by experience ~ $
> Harriet Jacobs, who calls herself Linda in this book, was held as a slave in Edenton, North Carolina. Her master, whom she calls Dr. Flint, pursued her from her girlhood. She had two children, Benny and Ellen, whose father was another white man. The doctor would not sell her, and he used the children to hold her. In 1835 she ran away and hid. Then her family made a place for her at her grandmother’s house. Her uncle and her grandmother were free.
11030:503-504 || He had been doing this ~ swamp. || A bed had been spread ~ roof. || and it was so compared ~ compelled to lead such a life! || But of course this was not safe ~ darkness. || I had a shuddering, ~ passed by.
11030:507 || Often I was obliged ~ $
11030:510-511 || Were it not that ~ poor slaves.
> She lay in that place for almost seven years. She sewed, read her Bible, and watched her children through the hole. Ellen was sent to the North. At last a boat was found for Linda too, and on the last evening she let her son see her.
11030:625-626
11030:627 || Such prudence ~ $ || I now recollected ~ for his actions.
11030:629 || Its desolate appearance ~ desolate heart.
11030:632 || My brain was ~ under me. || I clasped the hand ~ $
> She reached the North. Benny came to her later, as he had promised. Some years after, Ellen was going away to school, and her mother knew that she must first tell her something hard: who her father was, and that he had never been her mother’s husband.
11030:730 || At the end of that time, ~ her departure. || Now that she was going ~ $
11030:732-734 || She hugged me closer ~ $
= Emily Dickinson: poems of the soul and the conscience
12242:23-25
12242:29-31
12242:71
12242:76-78
12242:126
12242:741-743
12242:1275-1279
12242:737-738
12242:116-117
12242:1375
= Emily Dickinson: letters to a stranger, and his visit
68129:501-508 || Yet it was not ~ noun substantive. || Inclosed with ~ $
68129:516-523
68129:526-529
68129:541 @Higginson writes || There is something startling ~ $
68129:545-548 || I have no Saxon now:—
68129:550
68129:552
68129:558-561
68129:621-628
68129:657-660 || the face without a single good feature, but ~ guest leaves in the glass,” || and with smooth bands ~ blue net worsted shawl. || , la vieille roche ~ lest he should hear of it. || Interspersed with ~ in the morning?”
= Emily Dickinson: poems of God, sorrow and the life to come
12242:248-250
12242:691
12242:793-794
12242:1164-1165
12242:796-799
12242:1780
12242:1467-1475 || I wonder if it hurts to live, ~ $
12242:539-540
12242:468-469
12242:489-493
12242:418-420
12242:101-102
= Ralph Waldo Emerson: from Self-Reliance
2944:65-67 || I read the other day ~ they may contain. || Great works of art have ~ $ || that imitation is suicide;
2944:71 || Absolve you to yourself, ~ the world. || A man is to carry himself ~ $
2944:78 || adored by little ~ divines.
2944:100 || 1. || Caratach, ~ $
2944:115 || So use all ~ Do not believe it.
= Frederick Douglass: Father Lawson, and the Fourth of July
202:228-232 || These meetings with Uncle Lawson ~ $ || In view of the cares ~ exhort and pray.
202:664-668 @July 5, 1852, Rochester, New York || And let me warn you ~ ruin! || If I do not remember thee, ~ my mouth.” || Whether we turn ~ to the future.
= Frederick Douglass: at Captain Auld’s bed
71893:978
71893:980-982 || I told him I had always been curious ~ $
= Booker T. Washington: a hard school, and Frederick Douglass
73923:58-59
73923:61 || It has come home to me ~ $
73923:77-80 || More than that, as I reflected ~ $
73923:91-92
73923:290 @On Frederick Douglass
73923:306-310 || In the course of time ~ $
2376:444 @From Up from Slavery, chapter 14 || Mr. Cleveland has ~ too great for that.
2376:449 || The change ~ progress of the race.
2376:459
2376:461-462 || In my opinion, ~ $
= Sui Sin Far: In the Land of the Free
62940:946-949
62940:951-981 || , and even after that ~ wife and child || felt of his little body and limbs,
62940:983-999 || The star had faded ~ parents. || The box of presents ~ $
62940:1001-1007 || Then apostrophizing herself: 
62940:1009-1019 || White women were ~ contented.
62940:1020-1071 || The young man felt ~ mother.
62940:1073-1082
= Zitkala-Sa: the school in the land of apples
10376:139-146
10376:148-150
10376:155
10376:161-167
10376:171-177 || The small girls ~ into my chair again.
10376:209-212
> She went back to her mother for four summers, and belonged in neither place. Then she returned to the East, and against her mother’s will she went to college. There she entered a speech contest, and won it.
10376:245-253 || by a “squaw.”
'''
if __name__=='__main__':main()
