# Makes inferno.js, chosen parts of Dante's Inferno in the English prose of Charles Eliot Norton, from Project Gutenberg plain text 1995:
#   The Divine Comedy of Dante Alighieri, translated by Charles Eliot Norton, volume 1, Hell (Boston: Houghton Mifflin, 1891). Norton died in 1908. The book is in the public domain in the United States.
# python3 inferno.py <folder with 1995.txt>      This is a selection for readers of 15 and 16.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except the printing slips listed in SLIPS.
# Each slip was checked against a scan of the printed book (archive.org, divinecomedyofda01dantiala: copyright 1891, ninth edition, printed 1897).
# Taken out without a mark: Norton's footnotes and their numbers, and the canto headings. Very long paragraphs and speeches are divided, so that they are easier to read on a screen.
# Left out on purpose: Canto 13 (people who ended their own lives); sexual matters in cantos 5, 11, 12, 15, 16, 18 and 20; the filth of cantos 18, 21 and 22; the wounds and diseases of cantos 28 to 30, with the lines about Muhammad;
# words that shame Muslims, Jews, Africans or Germans (cantos 8, 17, 23, 24, 27, 34); the worst of Ugolino's story in canto 33. The lessons say so where it matters.
import re,json,sys,os
SLIPS=[('approaches near est to','approaches nearest to'),('or Hell envenom.','or Hell envenom.”'),('light of the other poem I may the long seal avail','light of the other poets! may the long zeal avail'),('she makes any veins','she makes my veins'),('hope of the height And such','hope of the height. And such'),
  ('thereafter ascend, then shall','thereafter ascend, there shall'),('who reigneth them above','who reigneth there above'),('He governs and them He reigns','He governs and there He reigns'),('lead me thither whom thou','lead me thither where thou'),
  ('were resounding though the','were resounding through the'),('shall he closed','shall be closed'),('And be, “Behold','And he, “Behold'),('abides not; in continence,','abides not; incontinence,'),('that bestial with which','that bestial wrath which'),
  ('contented look be listened','contented look he listened'),('at which lltanies','at which litanies'),('rests him on the bill','rests him on the hill'),('already waking reply','already making reply'),
  ('if the rating shades','if the raging shades'),('strike the forms that','strike the florins that'),('raised their faces to rue, their','raised their faces to me, their'),('whose provision fails “gets up','whose provision fails, gets up'),('be ye unwilling to deny, the experience','be ye unwilling to deny the experience'),('that she kills him! and she has','that she kills him; and she has'),('and give matetial to','and give material to'),('over those dead hones','over those dead bones'),
  ('said the Master; therefore disburden','said the Master; “therefore disburden')]
def paras():
    t=open(os.path.join(sys.argv[1],'1995.txt'),encoding='utf-8-sig').read().replace('\r','')
    t=t[t.index('*** START'):t.index('*** END')]
    P=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]
    for a,b in SLIPS:
        n=[i for i,p in enumerate(P) if a in p];assert len(n)==1,(a,n);P[n[0]]=P[n[0]].replace(a,b)
    return P
P=paras()
def clean(p):
    p=re.sub(r' ?\[\d+\]','',p).replace('_','').replace("'",'’');p=re.sub(r' ?—','—',p)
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
NOTE=lambda i:P[i].startswith('[') or re.match(r'CANTO [IVXL]+\.$',P[i]) or i in(560,649,654,655,673) or re.match(r'CANTO [IVXL]+\.$',P[i-1])
# "= title" starts a part. A number takes that paragraph of the book. After ||, "a ~ b" is a piece to cut out, from words a to words b, both cut. After ++, "a ~ b" is a piece to keep, and all the rest of that paragraph is cut.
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
        m=re.match(r'(\d+)\s*(.*)$',l);i=int(m[1]);t=clean(P[i]);assert not NOTE(i),i
        if last is not None:
            assert i>last,l
            if any(not NOTE(k) for k in range(last+1,i)):S[n].append([0,'. . .'])
        last=i;rest=m[2]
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
        t=re.sub(r'( \. \. \.)(?: \. \. \.)+',r'\1',re.sub(r'\s+',' ',t)).strip()
        for q in pieces(t):S[n].append([0,q])
    json_=json.dumps(S,ensure_ascii=False,separators=(',',':'))
    open('inferno.js','w',encoding='utf-8').write('// Made by days/inferno.py from Project Gutenberg 1995 (Dante, Hell, translated by Charles Eliot Norton, 1891), public domain in the United States\nTEXTS.inferno='+json_+';\n')
    for k,t in enumerate(N,1):print(f'# part {k} {t}')
    print({k:sum(len(x[1].split()) for x in v) for k,v in S.items()},sum(len(x[1].split()) for v in S.values() for x in v),file=sys.stderr)
'''CUTS
= The dark wood (Canto 1)
80
82
83
86
87 || Many are the animals ~ envy first sent her forth.
90
= Why me? (Canto 2)
93 || Wherefore if the Adversary ~ and of the papal mantle.
95
96
100
= The gate (Canto 3)
103
104
105
106
107
108
109
110
111 || These streaked their faces ~ loathsome worms.
= The river of the dead (Canto 3)
113
114
116
117
118
119
= Those who never knew (Canto 4)
122
123
124
125
126
127
= The noble castle (Canto 4)
129
130
131
132
133
= The storm (Canto 5)
136
137
138
139 || “The first of these ~ Paris, Tristan,—”
140
141
142
143 || But tell me, at the time ~ dubious desires?”
144 || When we read of the longed-for ~ all trembling.
146
= The man in the rain (Canto 6)
149
150 || : he tears the spirits, flays them, and rends them
151
152
154
155
157
158
159
= Why keep? Why throw away? (Canto 7)
165
167
168
169
170
171
172
173
174
= Anger above and below the water (Cantos 7 and 8)
175 || , mangling one another piecemeal with their teeth
177
179
183
184
185
186
= The gate that would not open (Cantos 8 and 9)
187 || And I, “Master, already ~ nether Hell.”
188
189
190
192
193
196
197
200
208
210 || As frogs before ~ on the ground,
211
212
= The man who stood up in his tomb (Cantos 9 and 10)
213
214
215
219
220
221
222
224
226
227
228
231
233
= How Dante's Hell is arranged (Canto 11)
238
239
240
244 || : and therefore the smallest round ~ speaks from his heart
245
247
248
249
= The river of blood (Canto 12)
258
259 || , that was conceived in the false cow
260
261
262
264
265
266
267
268
269
270
272
273
= The man who would not bend (Canto 14)
302 || The woeful wood is a garland ~ foss to that.
303
304
305
306
307
308
= The weeping statue (Canto 14)
309 || As from the Bulicame ~ the sand went along.
312
313
315
316
317
318
= The old teacher (Canto 15)
323
324
326
327
329
331
334
335 ++ Let my Tesoro be commended ~ more I ask not.”
338
= Sudden money (Canto 16)
342
344
345 || As champions naked ~ blows and thrusts, thus,
346 || , and surely my savage wife more than aught else injures
348 || ; but because I should ~ greedy to embrace them
349
351
353
= The beast with an honest face (Cantos 16 and 17)
357
359
360
364
367 || and as yonder, among ~ make his war,
369
371
372 || And as I looking come among them, ~ that licks his nose.
379
= The flight in the dark (Canto 17)
381
382
383
384
385
= The gate-pits, and the price of holy things (Cantos 18 and 19)
388
411 || who, rapacious, do ~ brides of righteousness,
412
414 || They seemed to me not less wide ~ to undeceive all men.
416
418
419
421 || , and then to do her outrage
424
425
430 || Of you shepherds ~ pleased her spouse.
434
= Those who looked too far ahead (Canto 20)
437
439
440 || that the weeping of the eyes ~ along the cleft
441
447 || with her loose tresses ~ hairy skin,
452
453
458
= The bridge of the demons (Canto 21)
462
463
464 || His shoulder, which was sharp ~ to follow a thief.
472
473
475 || , and, “Wilt thou that I touch ~ nick it for him.”
477
479
= The escape (Canto 23)
496 || My thought was turned ~ attentive mind.
498
500
= Cloaks of gold and lead (Canto 23)
501 || , and so heavy that Frederick put them on of straw
503
504 || , and the others of that Council which for the Jews was seed of ill
= Up the broken stones (Canto 24)
511
517
518
= The thief who burned to ash (Canto 24)
519 || for though she brings forth ~ or so evil.
520 || , which fixed through the reins ~ knotted up in front
522 || that transfixed him there ~ to the shoulders
523
524 || Pistoia first strips itself ~ thereby be smitten.
= The last voyage of Ulysses (Canto 26)
549
551
553
558 || Within it they lament for ~ bear the penalty.”
563
564
= The friar and the Pope (Canto 27)
569 || As the Sicilian bull ~ into its language.
573 || The city that made erewhile ~ where they are wont.
580
581 || —and not with Saracens ~ land of the Soldan,—
= The kinsman who would not speak (Cantos 28 and 29)
590
616
617
= The alchemist, the coiner and the liar (Cantos 29 and 30)
620
621 ++ We descended upon the last bank ~ on earth she registers.
625 ++ “I am one that descends ~ show Hell to him.” ++ The good Master inclined himself ~ err, condemned me.”
638 ++ And after the two rabid ones ~ fashion of a lute,
639
643
644
= Towers that were giants (Canto 31)
647
652
657
659 || ; so that the bank, which was an apron ~ buckles his cloak
663
664
666
669
= The lake of ice (Canto 32)
680
681
687
688
695
696
699
= The children in the tower (Canto 33)
714 ++ “When I awoke before the morrow, ~ asking for bread. ++ And I heard the door below ~ out upon the world.
716
= Frozen tears (Canto 33)
719
720
722
= The king of Hell (Canto 34)
731
733
735
736 || , and they were joined together at the place of the crest ~ flows valleyward || , and over three chins trickled ~ stripped of skin
737 || , who has his head within, and plies his legs outside || from the black muzzle
= The way out (Canto 34)
738 || When we were just where the thigh ~ thick of the haunch,
739
740
742
744
746
'''
main()
