# Makes iliad.js, chosen parts of the Iliad of Homer in the prose translation of Samuel Butler (1898), from the plain text of https://www.gutenberg.org/ebooks/2199
# python3 iliad.py 2199.txt    The translation is in the public domain. This is a selection for readers of 14 and 15, about a third of the poem.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed.
# Left out on purpose: scenes of the marriage bed, the worst wounds, and the killing of captives at the funeral of Patroclus. The lessons say so.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
t=t[t.index('*** START'):t.index('*** END')]
B={};b=0
for x in re.split(r'\n\s*\n',t):
    x=re.sub(r'\s+',' ',x.replace('_','')).strip()
    if re.fullmatch(r'BOOK [IVXL]+\.?',x):b+=1;B[b]=[]
    elif b and x:B[b].append(x)
assert len(B)==24
# "= title" starts a part. "9:18" or "9:18-21" takes paragraphs of Book 9 (paragraph 0 is the translator's summary). After ||, "a ~ b" is a piece to cut out of that paragraph, from words a to words b, both cut.
CUT='''= The quarrel (Book 1)
1:1-22 || and visiting my couch || for I love her better even ~ understanding and accomplishments
= Achilles asks for honor (Book 1)
1:24 || Never again can I behold ~ persuaded by them.
1:26
1:29-32
1:35 || Ofttimes in my father’s house ~ did not bind him.
1:36
1:41-53
= The army is tested (Book 2)
2:1
2:4
2:9-12
2:14-20 || and with fair women, ~ the pick of them || or is it some young girl to hide and lie with? || strip you stark naked, and
2:25
= Paris, Menelaus, and a broken promise (Books 3 and 4)
3:3-6 || Did you not, such as you are, get your following together and sail beyond the seas?
3:9-15 || Bring, then, two lambs ~ in vain.
3:21
3:28-32 || On this he laid ~ first. Meanwhile || Great Hector now turned ~ flew out first. || First he greaved ~ his hands.
3:40 || Thus they laid themselves on the bed together; but
4:5
4:7-9 || This bow was made ~ tips of gold. || She turned it from ~ sleeping sweetly;
4:11-12 || We shall leave Priam ~ swallow me.
= Men fight gods, and two enemies shake hands (Books 5 and 6)
5:1
5:13-14
5:29-32
5:36
6:12-13 || for even valiant Lycurgus ~ blessed gods; || If, then, you would learn ~ convoyed him safely.
6:16-17
= Hector goes home (Book 6)
6:18-20 || In it there were fifty ~ with their wives.
6:23-35
= The duel at sunset and the watchfires (Books 7 and 8)
7:8-9
7:16-21
7:24-28
8:40-41 || He grasped a spear ~ he spoke. || Moreover let the heralds ~ instruct you further. || I shall then know ~ round him.
= The offer (Book 9)
9:8-17 || Lesbians, whom I chose ~ surpassing beauty. || and I swear a great oath ~ men and women. || furthermore let him take twenty Trojan women, the loveliest after Helen herself. || He will give you seven tripods ~ comfortable ordinances.
= The answer (Book 9)
9:18-23 || let him keep her and sleep with her || of fair women, and of iron || I will not marry his daughter ~ father Peleus. || As for Phoenix, let him ~ by force. || I was then flying the anger ~ inner court at the doors of the room wherein I lay; but when || I broke through ~ women servants. || Many a time have you slobbered ~ over my shirt;
9:27-29
9:32-33
= A friend is sent to ask (Book 11)
11:41
11:44
11:47-48 || would that I were still young ~ than his full share.
11:51-55 || The old knight Peleus was in the outer court ~ meat and drink,
= The wall is broken (Book 12)
12:8-9
12:12-13
12:20-21
= The kings lose heart (Books 13, 14, and 15)
13:3
14:3 || The stretch of the shore ~ formed it.
14:5-6
14:8 || I am by lineage ~ ignoble birth.
15:4
= Fire at the ships (Book 15)
15:46 || Or as a savage lion ~ afraid of Hector.
15:48
15:50
15:52-54
= “Send me” (Book 16)
16:1-6
16:10
16:12-13 || —if you heard me ~ further prayer || lord of Dodona ~ upon the ground
= The death of Patroclus (Book 16)
16:16-17
16:26-30
16:32 || just where the midriff ~ beating heart || moaning and clutching ~ hand of Patroclus.
16:42-44 || He led the way ~ to the Trojans. || for when the son of Saturn ~ above him.
16:46
16:50-53 || This man as soon as ever ~ arts of war— || in the lower part of the belly || driving the bronze point right through it, || till you have rent ~ about his body
= The fight for the body (Book 17)
17:1
17:7-8 || away to cut off his head ~ dogs of Troy.
17:26-27
17:42-49
= “I will go” (Book 18)
18:1-9 || about his naked body || for he feared that ~ own throat || There were Glauce ~ depths of the sea. || when they laid you in the couch of a mortal man
18:13 || he is for cutting ~ of the wall.
18:17-20
= A bad vote and a bright shield (Book 18)
18:22-25 || He laid his murderous hands ~ mad with rage—even so || Twelve noble sons ~ night and day.
18:33-48 || and killed the shepherds || With them were Strife ~ one another’s dead. || the lions tore through ~ harm’s way.
= The anger is put away, and another takes its place (Book 19)
19:1-2 || but I much fear ~ will rot.
19:5-8 || I will expound ~ mark me well.
19:12
19:15-16 || all hacked and hewn, with his feet to the door,
19:21-22 || tearing her breast ~ both her hands
19:24
19:28-31
= At the river, and at the gate (Books 21 and 22)
21:2-3 || Their dying groans ~ red with blood. || he it was whom ~ house of Hades sorely against his will.
21:5-7 || Short of life indeed ~ delivered me over to you. || and struck him by ~ earth was soaked. || who will lick ~ gloat over it; || There shall the fishes ~ dark ripple of the waters—
21:10-11 || With this he drew ~ Ophelestes, and
21:13
22:3 || Monster that he is; ~ hands of Achilles. || after I have seen ~ hide for shame.
22:6
= The death of Hector (Book 22)
22:7-25 || —a tripod or woman— || He eyed his fair flesh ~ deadly place: || and the point of his spear went ~ still speak. || would that I could be as sure ~ as I am that
= Grief on both sides (Books 22, 23, and 24)
22:28-29 || he pierced the sinews ~ he had made: || letting the head trail upon the ground
22:31-32 || She tore the attiring ~ for her sake. || for she was fain to die in her distraction; || The wriggling writhing worms ~ men and women.
23:5-9 || what time Menoetius ~ over the dice.
24:1
24:3
24:5
24:9-10 || nor of woman’s embraces; and yet these too were well,
= The race that ended well (Book 23)
23:27-29
23:42-44
= Priam and Achilles (Book 24)
24:13-15 || in the house of that terrible man ~ Trojan women.
24:26
24:35-47 || The bringer of good luck then sprang ~ draw it by himself. || nineteen of them were ~ women of my household. || They say that in wealth ~ great Hellespont; but || Even lovely Niobe ~ hand of heaven. || , with fair Briseis by his side
= The last day (Book 24)
24:49-56 || Or, may be, some Achaean ~ no light one.'''
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        r,*cuts=l.split(' || ');b,r=r.split(':');b=int(b);a,z=map(int,(r.split('-')*2)[:2]);used=set()
        assert last is None or (b,a)>last,l
        if last and (b,a)!=(last[0],last[1]+1):S[n].append([0,'. . .'])
        last=(b,z)
        for i in range(a,z+1):
            p=B[b][i]
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                if x not in p:continue
                j=p.index(x);assert y in p[j:],(b,i,'not found',y)
                used.add(c);k=p.index(y,j)+len(y);p=p[:j].rstrip()+' . . . '+p[k:].lstrip()
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘—]) \. \. \.',r'\1. . .',p).strip()
            S[n].append([0,p])
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:12],c)
    W=lambda x:re.findall(r'\w+',x);raw=' '.join(W(' '.join(' '.join(v) for v in B.values())))      # check: every piece between two marks is in the book, word for word
    for k,v in S.items():
        for x in v:
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:80])
            m=re.search(r'\b(lie with|sleep with|naked|bowels|dice|Lesbian|nipple|belly|concubine|her couch|collar-bone)\b',x[1]);m and print('LOOK',k,m[0],x[1][max(0,m.start()-60):m.end()+40])
    open('iliad.js','w',encoding='utf-8').write('// Chosen parts of the Iliad of Homer, translated by Samuel Butler (1898). Public domain. Made by days/iliad.py\nTEXTS.iliad='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()}
    print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
    return S
if __name__=='__main__':main()
