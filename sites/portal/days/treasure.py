# Makes treasure.js, chosen parts of Treasure Island (1883) by Robert Louis Stevenson, from the plain text of https://www.gutenberg.org/ebooks/120
# python3 treasure.py pg120.txt    The book is in the public domain. This is a selection for readers of 13 and 14, about two fifths of the book.
# Every cut inside a part is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed.
# The source types a dash as two hyphens, and prints ship names and stressed words in capitals. Here they are set as a dash and in ordinary letters.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
t=t[t.index('PART ONE--The Old'):t.index('*** END OF')]
def clean(x):
    x=re.sub(r'\s+',' ',x.replace('_','')).strip()
    for a in('HISPANIOLA','WALRUS','LAMBS','ARE','ME','SO','THEM','YOUR','OUR','HIS','AND'):x=re.sub(rf'\b{a}\b',a.capitalize() if a in('HISPANIOLA','WALRUS') else a.lower(),x)
    x=re.sub(r"(“)HE’LL",r'\1He’ll',x).replace('HE’LL','he’ll').replace('I’LL','I’ll').replace('WE’RE','we’re').replace('CACHE','cache')
    return re.sub(r'--+','—',x)
B=[clean(x) for x in re.split(r'\n\s*\n',t) if x.strip()]
# "= title" starts a part. "7" or "7-12" takes paragraphs of the book, counted from 0. After ||, "a ~ b" is a piece to cut out of that paragraph, from words a to words b, both cut.
CUT='''= The old sea-dog
2-5
8 || What you mought ~ at—there || “You can tell me when I’ve ~ commander.
10 || Mostly he would ~ let him be. || At first we thought ~ avoid them. || When a seaman did put ~ was present.
11
= The doctor and the knife
12-13
14 || I have seen him wringing ~ unhappy death.
16 || and I remember observing ~ arms on the table
17
18 || At first I had supposed ~ rheumatics. In the meantime
19-24
= Black Dog
27 || I remember his breath ~ Livesey.
28 || I had always my eye ~ about him too.
32-34
39-47
49 || and sitting sideways ~ his retreat
51
53 || and the former ~ shoulder || which would certainly ~ this day.
55
57
58 || I ran to ~ my own way, || Between us we ~ horrible colour.
62 || For my part ~ basin.
68-70
72
= The black spot
76
77
79 || ; “and that doctor ~ with curses.
81-82
91 || He’s a bad ~ put him on. || —you can, can’t you? ~ you get on a horse || —well, yes, I will! || , when he lay ~ you see
92-93
94 || He wandered ~ make an end of me. || Our natural ~ afraid of him.
96 || , who has lost ~ King George!—
97-105
106 || He made a movement ~ in his body.
107-113
= The sea-chest
115 || The captain’s order ~ for terror.
117 || but that, as it proved, ~ in that quarter || The name of Captain ~ to death.
118-119
121-125
126 || A few small coins, ~ all that they contained, and
127
128 || At this triumph ~ his arrival.
130
131 || Under that, ~ hunted life.
132 || In the meantime, ~ harbour-bar.
133
134 || The guineas, too, ~ her count.
135 || It drew nearer and ~ breath.
136 || for I was sure ~ blind man
137-139
140 || The fog was ~ Nor was this all, for
141
142 || How I cursed ~ weakness! || , and I am afraid ~ do more than crawl below it
= The last of the blind man
144 || , whence, sheltering ~ our door
145
148
150
151 || Promptly ~ below him.
152-160
163 || I had thought ~ approaching danger.
164-165
167
170
172 || Almost at the same time ~ hedge side.
173-175
176 || Some news ~ preservation from death.
= The captain’s papers
178 || Mr. Dance could make ~ the scene.
179-183
195
198 || Long before it was done ~ black poll.
201-202
209-215
216-217
218 || for Dr. Livesey ~ sport of the search || I could not help ~ as not.
220 || , as “Offe Caraccas ~ 40″.”
221
223 || , and where he feared ~ something clearer. ‘Offe Caraccas,’ now; you see, here was
227
228 || The paper had been ~ pocket.
230
231
232
235-240
= A letter from Bristol
243 || I brooded ~ dangerous animals that hunted us
246-247
248
249
255
256 || , under the immortal Hawke
257
264 || and if ever I ~ grumble.
266
267 || One of my last ~ telescope.
271 || Mr. Trelawney had taken ~ now to walk, || In one, sailors ~ a spider’s. || I saw the most ~ over the ocean. || and if I had seen ~ delighted
272
= At the sign of the Spy-glass
278
281-283
285-290
293-299
306
308 || , slapping tables ~ runner
309 || Here I have this confounded ~ blessed deadlights!
310-313
317
321-322
= Captain Smollett speaks his mind
330-332
337-338
340
343-344
349-352
354
356-358
362
363 || As for Mr. Arrow, ~ for what I know.
367
= Barbecue
385 || , and boatfuls ~ dog-tired when,
386-392
395
396 || Watch him ~ but water.
397-398
401 || He had a line ~ another man could walk.
402-405
408
412 || it is my ~ to sea
413-415
= What I heard in the apple barrel
417
418
420 || The same broadside ~ fit to sink with gold.
421-422
425-426
435 || But on this ~ the party.
437 || And he turned ~ spat. || , I do. I want their pickles and wines, and that
438-439
440 || sons of double Dutchmen
444
447-452
453 || and the voice of Hands ~ of the rum.”
455
458
= Council of war
460
461
470-474
483 || , a bottle ~ before them, || and the doctor ~ agitated
484-486
488-490
493
501-503
= My shore adventure
508
516-517
518-519
522
524
526-527
530-534
538 || Here and there ~ rattle.
540-541
546
= The first blow
547-553
554
555-557
558
559 || Whether he were ~ on the spot. || , agile as a monkey even without leg or crutch, || and had twice buried ~ the blows
560
561 || , cleansing his ~ grass
563
= The man of the island
568
569 || And immediately ~ those I knew not.
570
571 || I began to recall ~ calling for help.
572-575
576 || he was a white man like myself and that || even his lips ~ gaskin.
577-580
583-589
590
592-597
601 || and by way of answer
602
= Flint’s six men
609 || They was ashore ~ mortal white he looked about the cutwater.
610
616-618
620
621
624
= Silver’s embassy
793
796-798
802-803
805
806-807
810 || What with the ~ a ship in stays.
811-813
819
820
829 || Or if that ~ pick you up. || And I hope ~ all.
830-831
833
834-839
840
= I cut the ship adrift
905 || , with my clothes ~ strong as fear
909
911
920 || There was one thwart ~ propulsion.
922
929 || First she loomed ~ of the ebb), I was
930
933 || Then I lay ~ breath of wind.
935
936 || I had heard ~ these words:
947
948 || , when I was ~ course. The || in the meantime
952-953
= The captain of the Hispaniola
971
982-983
987
989 || with his arms ~ open lips
992
995-996
1006 || As for that ~ anyhow.
1007
1009-1010
1018 || with good hopes ~ to land
1021 || something both of ~ besides that,
= Israel Hands
1026 || There’s a power ~ ain’t he?
1027
1028 || And now, you’ve ~ for my head.
1034 || , discoloured to the hilt with blood
1040-1042
1044
1051
1053 || I cursed myself ~ butcher. || Just forward ~ stopped,
1057 || , the dead red-cap ~ after us || Blow and all, ~ upon the instant, for
1058-1059
1061
1063
1064
1076 || , leaving the ~ pines
= In the enemy’s camp
1088 || , and I have often ~ other times,
1092
1094
1095 || It was she ~ human being, who thus
1096
1098-1099
1102
1110 || Cap’n Smollett’s a fine ~ clear of the cap’n.
1115
1123-1125
1127
1129-1130
1131 || Cross me, ~ may lay to that
1137 || Well, you’re a gay ~ obey, and you may lay to it!
1142
1143 || But, you mark, ~ into the bargain.
1146-1149
= The black spot again
1167-1171
1184 || You say this cruise ~ why I made a bargain
1185
1186
1191-1192
1197-1198
1200
= My word of honour
1202-1203
1204
1226 || We’re all humbly ~ suit all.
1227-1228
1234 || and were deposed ~ lay to that || —playing chuck-farthing with the last breath in his body, like—
1236-1237
1239-1244
1245
1246
1247 || That would be a poor ~ in person.
1248-1249
1251 || But I’ll go ~ mistaken!
1254
= The treasure-hunt
1256
1265 || Silver had two guns ~ sea-talk. || , now in his free ~ teeth
1277 || Indeed, as ~ different.
1280 || But for some ~ remains)
1282-1283
1303 || Ever since ~ wood.
1304
1308
1310
1314
1316 || When did ever ~ dead too?
1323
1334-1335
1337-1341
= The fall of a chieftain
1343-1347
1348
1352-1353
1355 || one’s the old cripple ~ heart of
1356 || Merry tumbled ~ twitching; and
1357 || into the struggling ~ last agony
1358
1364-1366
1368
1369 || , for Ben Gunn’s cave ~ by himself
1372-1373
1379
1382 || How many it had cost in ~ alive could tell.
1384-1385
1386 || and some delicacies ~ Hispaniola
= And last
1390 || , like Billy Bones’s ~ sorting them || , strange Oriental ~ your neck
1392-1395
1398 || with a sneer || and so my feelings ~ Silver.
1399
1401
1403-1405
1407 || and were immediately ~ on the island
1408 || , with wonderful contortions, || The maroon ~ aboard.”
1409
1410-1411
1412
1413 || old Negress'''
def main():
    S={};N=[];n=0;at=0;H=set()
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);first=1;continue
        r,*cuts=l.split(' || ');a,z=map(int,(r.split('-')*2)[:2])
        assert a>at,l
        if not first and a!=at+1:S[n].append([0,'. . .'])
        first=0;at=z
        for i in range(a,z+1):
            p=B[i]
            assert not re.match(r'[IVXL]+ [A-Z“][a-z]',p) or p.startswith('I ') or 0,p[:60]
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                assert x in p,(i,'not found',x);j=p.index(x);assert y in p[j:],(i,'not found',y)
                k=p.index(y,j)+len(y);p=p[:j].rstrip()+' . . . '+p[k:].lstrip()
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘—]) \. \. \.',r'\1. . .',p).strip()
            S[n].append([1 if re.match(r'“?(Fifteen men|Yo-ho-ho|With one man)',p) and len(p)<190 else 0,p])
    for v in S.values():
        for x in v:
            if x[0]:x[1]=re.sub(r' (?=(Yo-ho-ho, and|Drink and the|What put)\b)',r'\n',x[1])
    W=lambda x:re.findall(r'\w+',x);raw=' '.join(W(' '.join(B)))              # check: every piece between two marks is in the book, word for word
    for k,v in S.items():
        for x in v:
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:80])
            m=re.search(r'negr|half-blood|irelander|dutchm|cripple|idiot|savage|odious French|woman of colour|\bdamn|----',x[1],re.I);assert not m,(k,m[0])
    open('treasure.js','w',encoding='utf-8').write('// Chosen parts of Treasure Island, by Robert Louis Stevenson (1883). Public domain. Made by days/treasure.py\nTEXTS.treasure='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
    print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
    return S
if __name__=='__main__':main()
