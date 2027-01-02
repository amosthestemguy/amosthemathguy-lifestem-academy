# Makes milton.js, long selections from Paradise Lost by John Milton, for readers of 16 and 17.
# python3 milton.py <folder with 26.txt>
#   26 Paradise Lost, Project Gutenberg, in twelve books and modern spelling (from the electronic text of Dr. Joseph Raben, 1964-65), in the public domain in the United States. The older ten-book text of 1667 is Gutenberg 20.
# The lines are word for word. The typing slips in SLIPS were mended by comparing every chosen line with Gutenberg 1745, a twelve-book text in the old spelling. Line numbers in this file are the usual ones: 26 has one stray line in Book 3, which is taken out first.
# Every cut is marked: a line with only ". . ." means that lines are left out there.
# Left out on purpose: the birth of Sin and Death in Book 2 (incest and rape in an allegory); the list of idols in Book 1 (child sacrifice, lust, a line on rape); the bodies, kisses and marriage bed of Adam and Eve in Book 4; the "amorous delight" of Book 8; three lines in Book 9 in which the serpent calls death a thing "to be wished"; their lust after the Fall in Book 9, and the words on "the American"; in Book 10 Adam's wish for death, his attack on all women, and Eve's proposal of childlessness or self-killing; "By his own nation" in Book 12 (the words have been used to blame the Jews); one jab at the clergy in Book 4.
# Also shortened: long lists of names, the war in Heaven, the astronomy, most of the history in Books 11 and 12. The lessons say so.
import re,json,sys,os
SLIPS=[('Thy sovran command, that Man should find grace;\nBlind','Blind'),                # a stray line in the blindness passage
 ('Thy sovran command, that Man should find grace;','Thy sovran sentence, that Man should find grace;'),
 ('and never shall my heart thy praise','and never shall my harp thy praise'),('Of Sun! to tell thee','O Sun! to tell thee'),
 ('what burden then\n','what burden then?\n'),('What likelier can ensue\n','What likelier can ensue?\n'),
 ('Forthwith, form every squadron','Forthwith, from every squadron'),
 ('Or racking whirlwinds','Of racking whirlwinds'),('not was Godhead from','nor was Godhead from'),('But keeps the odds','But keep the odds'),
 ('for, inferiour, who is free\n','for, inferiour, who is free?\n'),('What could I more\n','What could I more?\n'),
 ('Of rusling leaves','Of rustling leaves'),
 ('Such place Eternal Justice has prepared','Such place Eternal Justice had prepared'),('to the fierce contentions brought','to the fierce contention brought'),('Though on their names in','Though of their names in'),
 ('Forseeing or','Foreseeing or'),('With naptha','With naphtha'),('and theron\n','and thereon\n'),('sight instead! a croud','sight instead! a crowd'),('Obominable','Abominable'),('He spread for flight, and','He spreads for flight, and'),
 ('With joy and peace triumphing','With joy and love triumphing'),('Eve, easily my faith admit','Eve, easily may faith admit'),('Thy husband; whom to follow','Thy husband; him to follow'),
 ('bring thee thither soon\nLead','bring thee thither soon.\nLead'),('with Taurus rides.\n','with Taurus rides,\n'),
 ('from whence deep thunders roar.\n','from whence deep thunders roar\n'),('Prescrib’d no bars of Hell','Prescrib’d, no bars of Hell'),('Son who art alone.\n','Son who art alone\n'),('Or high foreknowledge they','Or high foreknowledge; they'),
 ('on the throne of Hell.\nWith','on the throne of Hell,\nWith'),('Knowledge forbidden\nSuspicious','Knowledge forbidden?\nSuspicious')]
T=open(os.path.join(sys.argv[1],'26.txt'),encoding='utf-8-sig').read().replace('\r','')
T=T[T.index('\nBook I\n'):T.index('*** END')]
T='\n'.join(l.strip() for l in T.split('\n') if l.strip())
for a,b in SLIPS:
    assert T.count(a)==1,(T.count(a),a);T=T.replace(a,b)
BOOK=[None]+[p.split('\n') for p in re.split(r'(?:^|\n)Book [IVX]+\n',T)[1:]]
# "= book title" starts a part. Then pieces, with ; between: "a-b" lines a to b; "a~words" begins at those words in line a; "b^words" stops before those words in line b; "@Name" says who speaks from here, "@" nobody.
PARTS='''= 1 “Sing, Heavenly Muse”
1-26
= 3 “Hail, holy Light”
1-55
= 7 “fallen on evil days”
1-39
= 9 a new kind of hero
5~I now must change-47
= 1 the fall into the dark
27-83
= 1 Satan’s first speech
@Satan;84-124;@;125-127;@Beelzebub;128-155
= 1 “to do ill our sole delight”
@;156;@Satan;157-191
= 1 “The mind is its own place”
@;192-208;209-241;@Satan;242-243^Said then;@;243~Said then-243^“this the;@Satan;243~“this the-270
= 1 “Awake, arise”
@;271-272^“Leader;@Beelzebub;272~“Leader-282;@;283-315^“Princes;@Satan;315~“Princes-330
= 1 the ruined army
@;331-337;356-363;522-530;544-562^And now;589-621
= 1 “Who overcomes by force”
@Satan;622-662;@;663-669
= 1 Mammon finds gold
@;670-699
= 1 the palace of all devils
@;700-717^Not Babylon;722~Th’ ascending-751;752-762;767~Thick swarmed-798
= 2 Satan opens the debate
@;1-10;@Satan;11-42
= 2 Moloch: open war
@;43-50;@Moloch;51-97^—happier;99-105
= 2 Belial: wait and see
@;106-118;@Belial;119-186
= 2 Belial’s hope
@Belial;187-225;@;226-228
= 2 Mammon: build here
@Mammon;229-283;@;284-298
= 2 Beelzebub: a small new world
@;299-309;@Beelzebub;310-378^Thus Beelzebub;@;378~Thus Beelzebub-389
= 2 who will go?
@Beelzebub;402~But, first,-416;@;417-429;@Satan;430-466^Thus saying;@;466~Thus saying-485
= 2 “O shame to men!”
@;486-505
= 2 what fallen minds do
@;521-532^:;546~Others, more mild-569;614~Thus roving-628
= 2 the gates of Hell
@;629-635;643~At last-648^Before;879~On a sudden-897
= 2 into the wild Abyss
@;910~Into this-920^Nor was;927~At last his-950
= 2 Chaos and old Night
@;951-963;@Satan;968~“Ye Powers-987;@;988-990^“I know;@Chaos;990~“I know-1009
= 2 a small bright world
@;1010-1022;1034-1055
= 3 the Father looks down
@;56-79;@God the Father;80-134
= 3 “that be far from thee”
@;135-143;@The Son;144-166
= 3 grace for all who will
@;167;@God the Father;168-202
= 3 silence in Heaven
@God the Father;203-216;@;217-226
= 3 “Behold me then”
@The Son;227-265;@;266-273
= 3 “heavenly love shall outdo hellish hate”
@God the Father;274-343
= 3 all Heaven sings
@;344-371;410~O unexampled-417
= 3 a stranger asks the way
@;630-653^him Satan;653~him Satan-653;@Satan;654-680;@;681-693
= 3 Uriel answers
@Uriel;694-721;733-735;@;736-742
= 4 Satan and his conscience
@;1-31
= 4 “O Sun!”
@Satan;32-78
= 4 “Evil, be thou my good”
@Satan;79-113;@;114-130
= 4 over the wall
@;131-153^And of;178-192;194-204
= 4 the garden
@;205-222;236-268^Not that
= 4 two of far nobler shape
@;285~where the Fiend-299;321;323-324;340~About them-355
= 4 pity, and an excuse
@;356-357;@Satan;358-392;@;393-394
= 4 one easy rule
@;408~when, Adam-410;@Adam;411-439
= 4 the first morning of Eve
@Eve;440~O thou-471^and thy soft;474~and thence-491
= 4 “Knowledge forbidden”
@Satan;512-535
= 4 evening in Eden
@;598-609;610^Fair;@Adam;610~Fair-614^; and;@Eve;635-658
= 4 the last prayer of the day
@Adam;674-688;@;720-735
= 4 the spear of Ithuriel
@;797-804^might taint;807-813;819-822;@Ithuriel and Zephon;823-826;@Satan;827-833;@Zephon;835-843;@;844-851^If I must;@Satan;851~If I must-854^Thy fear;@Zephon;854~Thy fear-856;@;857-861^Now drew
= 5 Satan stirs up the angels
@Satan;772-802
= 5 Abdiel stands alone
@;803-808;@Abdiel;809-848;@;849-852;@Satan;853-871;@;872-876;@Abdiel;877-895;@;896-907
= 5 Raphael’s warning
@Raphael;520-543
= 8 Adam alone
@Adam;357-366;379-391^wherein;@God;437-451
= 8 Adam and Eve meet
@Adam;460-470;478-499
= 9 Satan comes back by night
@Satan;114-134;163-178
= 9 Eve’s plan
@;192-204;@Eve;205-225;@;226;@Adam;227-269
= 9 the argument
@;270-272;@Eve;273-289;@;290;@Adam;291-317;@;318-321;@Eve;322-341
= 9 “God left free the will”
@;342;@Adam;343-375;@;376-377;@Eve;378-384;@;385-386^, like;397-411
= 9 “Stupidly good”
@;412-433;455-456;459-472;@Satan;473-482;@;494-503;510~With tract-512;523-531
= 9 praise with a hook in it
@Satan;532-548;@;549-552;@Eve;553-566;@;567;@Satan;568-573;575-612
= 9 at the foot of the tree
@;613-614;@Eve;615-624;@;625;@Satan;626-630;@;631-633^Hope;643-646;@Eve;647-654;@;655;@Satan;656-658;@;659^Of the;@Eve;659~Of the-663;@;664-678
= 9 “ye shall not die”
@Satan;679-712;716-732
= 9 Eve thinks aloud
@;733-744;@Eve;745-779;@;780-792^Satiate
= 9 “I perhaps am secret”
@Eve;795-833;@;834-837^sciential;838~Adam the-855
= 9 two speeches at the gate
@Eve;856-885;@;886-895;@Adam;896-916
= 9 “not deceived”
@;917-920;@Adam;921-959;@;960;@Eve;961-972;977-989;@;990-993;997~he scrupled-1004^: while
= 9 their eyes were opened
@;1052~each the other-1057^, naked;1062~They destitute-1066;@Adam;1067-1077;1080~How shall-1090
= 9 “mutual accusation”
@;1121-1133;@Adam;1134-1142;@;1143;@Eve;1144-1161;@;1162;@Adam;1163-1182^Thus it;@;1187-1189
= 10 Heaven hears the news
@God the Father;34-62
= 10 “Where art thou, Adam?”
@;92-102;@The Son;103-108;@;109-115;@Adam;116-117^To whom;@;117~To whom-118;@The Son;119-123;@;124;@Adam;125-143
= 10 the sentence and the promise
@;144;@The Son;145-156;@;157;@The Son;158;@;159-161;@Eve;162;@;163-164^on the;174;@The Son;175-181;@;182-192;@The Son;193-196;@;197;@The Son;198-208;@;209-223
= 10 the hiss
@;504-523^head;536-547^There stood
= 10 Adam in the dark
@Adam;720-725^!—Yet;743-746^As my;755~yet to say-770;828~Him, after-833
= 10 “Forsake me not”
@;863-866;@Adam;867-874^; had not;@;909-913;@Eve;914-936;@;937-946;@Adam;958-961^, in our
= 10 hope says no to despair
@;1010-1012;@Adam;1028~Then let us-1036^which;1041-1042^; and wilful;1043-1048^; we expected;1054~with labour-1063;1086-1096;@;1097-1104
= 11 a prayer goes up
@;1-8^: Yet;14~To Heaven-21;@The Son;22-44
= 11 a gentler morning
@;136~when Adam-140;@Adam;141-161;@;162;@Eve;163-180
= 11 the news from Michael
@Michael;251-262;@;263-267;@Eve;268-285;@Michael;287-292
= 11 God outside the garden
@Adam;315-333;@Michael;335-338;349-354
= 11 the rainbow
@Adam;870-878;@Michael;884~Dextrously-901
= 12 the promise explained
@Michael;358~that the true-371;@;372-374;@Adam;375-385;@;386^Dream;@Michael;386~Dream-413;415-435
= 12 “O Goodness infinite”
@Michael;451-465;@;466-468;@Adam;469-478
= 12 “A Paradise within thee”
@;552;@Adam;553-573;@;574;@Michael;575-605
= 12 hand in hand
@;606-609;@Eve;610-623;@;624-649'''
ROM=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve']
def end(s):
    m=re.match(r'(\d+)(?:([~^])(.*))?$',s,re.S);return int(m[1]),m[2],m[3]
def piece(b,p):
    m=re.match(r'(\d+(?:[~][^\d]*?)?)-(\d+(?:\^.*)?)$',p)
    x,y=(m[1],m[2]) if m else (p,p)
    n,k,w=end(x);q,j,v=end(y);L=BOOK[b][n-1:q]
    if j=='^':assert L[-1].count(v)==1,(b,p,L[-1]);L[-1]=L[-1][:L[-1].index(v)].rstrip()
    if k=='~':
        assert L[0].count(w)==1,(b,p,L[0]);L[0]=L[0][L[0].index(w):]
    elif not m:
        q=n
    return n,k=='~',q,j=='^',[l for l in L if l]
def main():
    S={};N={};k=0;raw=re.sub(r'[^a-z]+',' ',T.lower())
    for l in PARTS.split('\n'):
        if l[:2]=='= ':
            b,t=l[2:].split(' ',1);b=int(b);k+=1;N[k]=f'Book {ROM[b]}: {t}';S[k]=[];continue
        who='';last=None
        for p in l.split(';'):pass
        for p in re.split(r';(?=@|\d)',l):
            if p[:1]=='@':who=p[1:];continue
            n,a,q,z,L=piece(b,p)
            if last and not(n==last+1 and not a and not lz or n==last and a and lz):S[k].append([0,'. . .'])
            S[k].append([1,'\n'.join(L)]+([who] if who else []));last=q;lz=z
    for k,v in S.items():
        for x in v:
            if x[1]!='. . .':
                assert re.sub(r'[^a-z]+',' ',x[1].lower()).strip() in raw,(k,x[1][:80])
                m=re.search(r'\b(breast|naked|nuptial|embraces|kiss|rape|lust|womb|belly|harlot|Jew|amorous|dalliance|concupiscence|loins)\w*|[_@"]',x[1]);m and print('LOOK',k,m[0],'|',x[1][max(0,m.start()-40):m.end()+30].replace('\n',' / '))
    open('milton.js','w',encoding='utf-8').write('// Long selections from Paradise Lost by John Milton, in the public domain modern-spelling text of Project Gutenberg 26. Made by days/milton.py\nTEXTS.milton='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k],'|',c[k])
if __name__=='__main__':main()
