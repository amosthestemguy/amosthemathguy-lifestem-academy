# Makes pilgrims.js, chosen parts of eleven writers for lit11-5, all from books in the public domain in the United States and in countries where rights end seventy years after death.
#   chambers1896: Poems of John Donne, edited by E. K. Chambers (London, 1896), volume 1, a scan at archive.org. Chambers died in 1954.
#   23772 (Project Gutenberg): Donne's Devotions Upon Emergent Occasions, 1624.
#   lps1919: Donne's Sermons, Selected Passages, edited by Logan Pearsall Smith (Oxford, 1919), a scan at archive.org. Smith died in 1946.
#   palmer1parson, palmer2herbert, palmer5, palmer6: The English Works of George Herbert, edited by George Herbert Palmer (Boston, 1905 and 1907), scans at archive.org. Palmer died in 1933.
#   13139 (Project Gutenberg): Izaak Walton's Lives, volume 2.
#   6049 (Project Gutenberg): The Works of John Bunyan, edited by George Offor (1850s). Here are The Heavenly Footman and The Pilgrim's Progress, the Second Part.
#   131 (Project Gutenberg): The Pilgrim's Progress, the First Part. 654 (Project Gutenberg): Grace Abounding and A Relation of my Imprisonment.
#   15042 (Project Gutenberg): A Narrative of the Most Remarkable Particulars in the Life of James Albert Ukawsaw Gronniosaw, about 1772.
#   34632 (Project Gutenberg): Selected Sermons of Jonathan Edwards, edited by H. Norman Gardiner (1904). Gardiner died in 1927.
#   charity1852: Edwards, Charity and Its Fruits, edited by Tryon Edwards (1852), a scan at archive.org. Tryon Edwards died in 1894.
#   edwardsjr: Jonathan Edwards the younger, The Injustice and Impolicy of the Slave Trade, and of the Slavery of the Africans, preached in 1791, an old printing scanned at archive.org.
#   hammon1806: Jupiter Hammon, An Address to the Negroes in the State of New-York (1787; printing of 1806), from Wikisource.
#   652 and 10835 (Project Gutenberg): Johnson's Rasselas and his poems. 1564, 9072, 9180 and 10357 (Project Gutenberg): Boswell's Life of Johnson, edited by George Birkbeck Hill (1887). Hill died in 1903.
# python3 pilgrims.py <folder with those .txt files>      This is a selection for readers of 16 and 17.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that lines or whole paragraphs are left out there. No word is added or changed, except the printing and scanning slips listed in SLIPS.
# Taken out without a mark: line numbers, page headings, footnotes and their numbers, verse references in brackets, paragraph numbers, stage notes in square brackets. Long paragraphs are divided. Italics are not kept. The short name CHRIST. in the Second Part stands for Christiana and is written CHRISTIANA. here.
# Lines with the name "Our summary" are ours. Left out on purpose: Donne's "No man is an island" (read in grade 7); harsh words about other churches; Bunyan's worst fears; the Flatterer, "black of flesh" (read in grade 7); the sentence in which Much-afraid says that she will die with her father; Gronniosaw's attempt to harm himself, his wish to die and the prices paid for him; the lines on hell in the Edwards sermon on heaven.
import re,json,sys,os
SLIPS={'chambers1896':[('circle just. \nAnd','circle just, \nAnd'),('oneer^ierced with those \nholes ?','once, pierced with those holes?'),('Conld I','Could I'),('seat of ail our souis','seat of all our souls'),('look\'st \ntowards me, \n\nSaviour',"look'st towards me,\nO Saviour"),('1 torn my','I turn my'),('Bum off my','Burn off my'),
  ('own lieutenant. Nature, shrink. ','own lieutenant, Nature, shrink,'),('Per /return fcbris','Per fretum febris'),('Whether whore Japhet dwelt, or Cham, or \nShem. 20','Whether where Japhet dwelt, or Cham, or Shem.'),('the Lord throws \ndown." 30','the Lord throws down."'),('East lo','East:'),('one place ;-','one place ;'),
  ('receive me. Lord','receive me, Lord'),('preach\'d Thy word. ','preach\'d Thy word, '),('to die ; lo','to die ;'),('meets me as fast. ','meets me as fast, '),('tempteth me. ','tempteth me, '),('** Now his breath goes,"','"Now his breath goes,"'),("— \\Vhose soul is sense— cannot",'—Whose soul is sense—cannot'),
  ('Our'+' two souls','Our two souls'),('airy thinness beatt','airy thinness beat.'),('the spheres. \nThough','the spheres, \nThough'),('so far refined. ','so far refined, '),('of the mind. \nCare','of the mind, \nCare'),('our antipodes. ','our antipodes, '),('elemented it \n','elemented it. '),('know not what it is. ','know not what it is, '),('in the centre sit. ','in the centre sit, '),('lose their own. ','lose their own, '),('by rising set. ','by rising set, '),('rise and fall. ','rise and fall, '),
  ('by Thy grace. ','by Thy grace, ')],
 'lps1919':[('fanem','panem'),('suflicient','sufficient'),('would be ss ready','would be as ready'),('vnth. making','with making'),('v^ith','with'),('wdth us','with us'),('v^^ill','will'),('great things nothing Imagine','great things nothing. Imagine'),('dehvered','delivered'),('spiritual! things','spirituall things'),('he are his voice','heare his voice'),('hbertie','libertie'),('estabHshe','establish'),('estabHsh','establish'),('Hberty','liberty'),('Christ Jesus^ if','Christ Jesus, if'),('Liber tie','Libertie')],
 'palmer2herbert':[('birth. \nThe soul','birth, \nThe soul'),('pilgrimage. \n','pilgrimage, \n'),('spear. \nThe six','spear, \nThe six'),('blisse. \n','blisse, \n'),('well drest. \n','well drest, \n'),('Paradise. ','Paradise,'),('Church -bels','Church-bels'),('the soul’s \nbloud. ','the soul’s bloud, '),
  ('to be bold. ','to be bold, '),('Who straight. Your suit is granted^ said','Who straight, Your suit is granted, said'),('silent eares. ','silent eares, '),('brittle bow. ','brittle bow, '),('to pleasures go. \nSome','to pleasures go, \nSome'),('they say. \nAs','they say, \nAs'),('may chime. \nAnd','may chime, \nAnd'),('clean forgot. \nLet','clean forgot, \nLet'),('O come / ','O come! '),('to thee. \nAnd then','to thee, \nAnd then'),("My heart '^as in","My heart was in"),('look right. ','look right, '),('heart lesse','heartlesse'),('Deferre no time. ','Deferre no time, '),('my request. ','my request, '),
  ('heav’n and \nearth ','heav’n and earth '),('Mydayes were straw’dwithflow’rs','My dayes were straw’d with flow’rs'),('cv’ry','ev’ry'),('I scarce beleeved. ','I scarce beleeved, '),('all mine age. ','all mine age, '),("ev'ry",'ev’ry'),('I served ? \nWhere joyes my fellows were. ','I served, \nWhere joyes my fellows were? ')],
 'palmer5':[('more doth \nwin; ','more doth win; '),('watrish, bleak, and \nthin. ','watrish, bleak, and thin. '),('Ufe, colours and Hght','life, colours and light'),('flaring thing. ','flaring thing, '),('and draw. \nAnd','and draw, \nAnd'),('every word. \nMe','every word \nMe'),('I STRUCK','I struck'),('sands. \nWhich','sands, \nWhich'),('calling, Childe I ','calling, Childe! '),("reply'd. My","reply'd, My")],
 'palmer6':[('in spring. \nTo which','in spring, \nTo which'),('own demean. \nThe','own demean, \nThe'),('dost turn. \nAnd','dost turn, \nAnd'),('through store. \nForfeit','through store, \nForfeit'),('greennesse ^ It','greennesse? It'),('hard weather. \n','hard weather, \n'),('wonders. Lord','wonders, Lord'),('say amisse. ','say amisse, '),('0 that I once','O that I once'),('straight Kne','straight line'),('mine own. ','mine own, '),('I dechne','I decline'),('things burn. ','things burn, '),('I hve and write; , \n1 once','I live and write; \nI once'),('rehsh versing. O my onely Kght','relish versing. O my onely light'),('that glide. ','that glide, '),('SwelKng','Swelling')],
 'palmer1parson':[('cor- \nPREACHING SI \ndially','cordially'),('Ufting','lifting'),('vi^hich','which'),("treatable'^",'treatable'),('hudhng','hudling'),('slubbering ^','slubbering'),('in the heg inning ^','in the beginning'),('the \nUke in','the \nlike in'),('nobihty','nobility'),('Church-wJardens','Church-wardens'),('obU- \ngation','obligation'),('presented.^','presented.'),('very weU','very well'),('estabhshed','established'),('eamestnesse','earnestnesse'),('genes^','genes'),('Apostrophes to God, as. Oh','Apostrophes to God, as, Oh'),('they answer. As it','they answer, As it')],
 '13139':[('this and the day past," These','this and the day past." These')],
 '6049':[('should he a fool','should be a fool'),("shall he brought low","shall be brought low"),('that can he said','that can be said'),('might he happy','might be happy'),('It would he too','It would be too'),('should he granted','should be granted'),('should I make a will As','should I make a will? As'),('would go with her, father. Then','would go with her father. Then'),('present [and] late','present and late'),('so he did His behaviour at','so he did at'),('where thereis','where there is'),('fought with all at the men','fought with all the men'),('GREAT-HEART, ','GREAT-HEART. ')],
 'charity1852':[('conduct, that, mars','conduct, that mars'),('and motlier','and mother'),('dav, fills','day, fills'),('Eedeemer','Redeemer'),('wortli your wlille','worth your while'),('iniiabi- \ntants','inhabitants'),('w^orld','world'),('the wav to','the way to'),('confirmed hi love','confirmed in love'),('your lieart','your heart'),('E"o string','No string'),('blessed- ness','blessedness'),('liinder','hinder'),('flowij out','flows out')],
 'edwardsjr':[('not as right % — “a 4" for them','not as right for them'),('right in this ease','right in this case'),('eries, “ But','eries, “But') if 0 else ('“ But what','“But what'),('“ The Lord is','“The Lord is'),('otlier','other'),('éerity','terity'),('ifa black','if a black'),('uf it may be','if it may be'),('yourob','you rob'),('him ofa most','him of a most'),('fy this case','In this case'),('; T have paid',"; I have paid"),('hun- 19 ‘ dred','hundred'),("‘There",'There'),("'This brings",'This brings')],
 'hammon1806':[],'34632':[],'15042':[],'654':[],'652':[('as out minds','as our minds')],'10835':[],'23772':[('is metaphorical The institution','is metaphorical. The institution')],'9072':[],'9180':[],'10357':[],'131':[]}
def raw(n):
    t=open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig',errors='replace').read().replace('\r','')
    for a,b in SLIPS[n]:
        a,b=a.strip(),b.strip()
        a2=re.sub(r'(?:\\?\s)+',r'\\s+',re.escape(a).replace('\\\n','\n').replace('\\ ',' '))
        t,k=re.subn(a2,lambda m:b,t)
        if not k:print('SLIP NOT FOUND',n,repr(a))
    return t
def curl(p):      # straight quotation marks become curly ones, and -- becomes a dash
    p=re.sub(r' ?--+ ?','—',p);p=re.sub(r' ?—+ ?','—',p);p=re.sub(r' +([!?;:,.])(?=[\s"\'”’)*,—]|$)',r'\1',p)
    p=re.sub(r"(^|[\s(—“])'(?=\S)",r'\1‘',p);p=re.sub(r'(^|[\s(—“‘])"\s*(?=\S)',r'\1“',p).replace('"','”').replace("'",'’')
    p=re.sub(r'‘(?=(?:Tis|tis|Twas|twas|tice|Twere|twere|till|em|cause)\b)','’',p)
    p=re.sub(r'^([A-Z])([A-Z]+)(?= [a-z])',lambda m:m[1]+m[2].lower(),re.sub(r'(?<=,’),(?= )','',p))
    return re.sub(r'\s+',' ',p).strip()
def gut(n):      # a Gutenberg book, one paragraph to a block
    o=[]
    for x in re.split(r'\n\s*\n',raw(n)):
        x=re.sub(r'\s+',' ',x).strip()
        if not x or re.match(r'\[(\d+\] |Sidenote|Picture|Footnote)',x):continue
        x=re.sub(r'\[(Footnote |Sidenote|Picture)[^\]]*\]','',x)
        x=re.sub(r'\{\d+\w?\} ?|\[\d+\]|\[[A-Z]\]','',x);x=re.sub(r'\s?[(\[][^()\[\]]*\d+:\d+[^()\[\]]*[)\]]|\s?\(Psa\. 88\)|\s?\(Song\. ?$','',x);x=re.sub(r'^\d+\. ','',x)
        if n=='131' and re.match(r'Christian.s (love|fears|good)',x) and len(x)<80:continue
        o.append(curl(x.replace('_','').replace(' deg.','')))
    t='\n\n'.join(o)
    return t.replace('CHRIST. ','CHRISTIANA. ') if n=='6049' else t
def scan(n,head):      # a scanned book of prose, page headings out, broken words joined
    t=re.sub(r'\n+ ?(?:'+head+r') ?\n+',' \n',raw(n));t=re.sub(r'(?<=[a-z])- ?\n+ ?(?=[a-z])','',t)
    return curl(re.sub(r'\s+',' ',t))
def verse(n):      # lines of a scanned or printed poem
    t=raw(n);o=[]
    for l in t.split('\n'):
        l=re.sub(r'\s+(?:\d{1,2}|lo)$','',l.strip())
        if l:o.append(re.sub(r'\[\w+\]|\((?:Phil|Heb)\. [\d:, ]+\)','',curl(l)))
    return '\n'.join(o)
B={'C':lambda:verse('chambers1896'),'H':lambda:verse('palmer2herbert'),'W':lambda:verse('palmer5'),'F':lambda:verse('palmer6'),'J':lambda:verse('10835'),'Y':lambda:verse('6049'),'Z':lambda:verse('13139'),
 'D':lambda:gut('23772'),'L':lambda:scan('lps1919',r"\d* ?(?:God.s Mercies|The Virginian Plantation|I am Not all Here|Powers and Principalities|The Voice of God)\. ?\d*|[A-Z] \d"),
 'P':lambda:scan('palmer1parson',r'\d* ?(?:THE COUNTRY PARSON|PRAYING|PREACHING)(?: \w+)?'),'I':lambda:gut('13139'),
 'B':lambda:gut('6049'),'1':lambda:gut('131'),'G':lambda:gut('654'),'U':lambda:gut('15042'),'E':lambda:gut('34632'),
 'X':lambda:scan('charity1852',r'\d* ?(?:HEAVEN, A WORLD OF|IIEAYEN, A WORLD OF|CHARITY OR LOVE\.)(?: CHARITY OR LOVE\.)? ?\d*'),'Q':lambda:scan('edwardsjr',r'\d+(?: ‘)?'),'M':lambda:scan('hammon1806','ZZZ').replace('\u200b',''),
 'R':lambda:gut('652'),'2':lambda:gut('9072'),'3':lambda:gut('9180'),'4':lambda:gut('10357')}
VERSE='CHWFJYZ'
def pieces(p,big=130):      # divides a very long paragraph after a full stop where no quotation is open
    out=[];cur='';o=0
    for s in re.split(r'(?<=[.!?”’])(?<!Mr\.)(?<!Mrs\.)(?<! \d\.)(?<!^Wom\.) (?=(?!Heb\. )[A-Z“‘])',p):
        if cur and o<=0 and len(cur.split())+len(s.split())>big:out.append(cur);cur=s
        else:cur=(cur+' '+s).strip()
        o=max(0,o+len(re.findall(r'(?:^|[\s(—“])‘',' '+s))-len(re.findall(r'’(?=[\s.,;:!?)”]|$)',s)))
    return out+[cur]
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
# "= title" starts a part. A letter names the book (see B). "D a ~ b" takes the text from the words a to the words b. After ||, "a ~ b" is a piece to cut out, both ends cut.
# For verse, numbers before the text are the lines of each stanza, and "++" joins pieces from different pages. "S" is our own summary.
def main():
    X={k:f() for k,f in B.items()};S={};N=[];n=0;last={};bad=0;poem=False
    for l in CUT.split('\n'):
        if not l.strip():continue
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last={};poem=False;continue
        c,r=l[0],l[2:];t=None if c=='S' else X[c]
        if c=='S':S[n].append([0,curl(r),'Our summary']);last={};continue
        if c in VERSE:
            sz,r=re.match(r'([\d,]+) (.*)',r).groups();ls=[]
            for g in r.split(' ++ '):
                x,_,y=g.partition(' ~ ');y=y or x;x,y=curl(x),curl(y);s=t.find(x);e=t.find(y,s)
                if s<0 or e<0 or e-s>3000:print('VERSE NOT FOUND',N[-1],x,'|',y,s,e);bad+=1;break
                ls+=t[s:e+len(y)].split('\n')
            z=[int(i) for i in sz.split(',')]
            if sum(z)!=len(ls):print('STANZAS',N[-1],sum(z),len(ls));print('\n'.join(ls));bad+=1
            for i in z:S[n].append([1,'\n'.join(ls[:i])]);ls=ls[i:]
            poem=True
            continue
        head,*cuts=r.split(' || ');x,_,y=head.partition(' ~ ');y=y or x;x,y=curl(x),curl(y);s=t.find(x,last.get(c,0))
        if s<0:print('NOT FOUND',N[-1],c,x);bad+=1;continue
        e=t.find(y,s)
        if e<0 or e-s>17000:print('END NOT FOUND',N[-1],y,e-s);bad+=1;continue
        e+=len(y);p=t[s:e];gap=t[last[c]:s].strip() if c in last else ''
        if not poem and gap and len(re.findall(r'\w+',gap))>3 and S[n][-1][1]!='. . .':S[n].append([0,'. . .'])
        last[c]=e;poem=False
        for k in cuts:
            x,_,y=k.strip().partition(' ~ ');y=y or x;x,y=curl(x),curl(y);j=p.find(x)
            if j<0 or y not in p[j:]:print('CUT NOT FOUND',N[-1],'|',x,'|',y);bad+=1;continue
            q=p.index(y,j)+len(y);p=p[:j].rstrip(' ')+' . . . '+p[q:].lstrip(' ')
        for q in p.split('\n\n'):
            q=re.sub(r'\s+',' ',re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',q)).strip();q=q.replace(' . . . .',' . . .').replace(' . . . ,',' . . .')
            if c in '24':q=q.lstrip('‘')
            if q:S[n]+=[[0,z] for z in pieces(q)]
    assert not bad
    for k,v in S.items():S[k]=[x for i,x in enumerate(v) if not(x[1]=='. . .' and i and v[i-1][1].endswith('. . .'))]
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    al=' | '.join(' '.join(W(t)) for t in X.values())      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            if len(x)>2:continue
            for y in re.split(r'\. \. \.',x[1]):
                if x[0]:
                    for z in y.split('\n'):assert ' '.join(W(z)) in al,(k,z)
                else:assert ' '.join(W(y)) in al,(k,y[:90])
            for m in re.finditer(r"\b(naked|womb|bed|mistress|whore\w*|lust\w*|Jews?|wager|gamester|breast\w*|devil\w*|blood\w*|dung\w*|hell|damn\w*|kill\w*|heathen\w*|papist\w*|popery|bowels)\b|[_+\[\]\"*^\d{}]|\s'|‘\s|\s’\s|- |[A-Za-z]\s[;:!?]",x[1]):print('LOOK',k,m[0],'|',x[1][max(0,m.start()-45):m.end()+40].replace('\n',' / '))
    open('pilgrims.js','w',encoding='utf-8').write('// Chosen parts of Donne, Herbert, Bunyan, Gronniosaw, Edwards, Hammon and Johnson, all in the public domain. Made by days/pilgrims.py\nTEXTS.pilgrims='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
if __name__=='__main__':main()
'''CUTS
= Riding the wrong way (Donne, Good-Friday, 1613)
C 14,8,10,10 Let man's soul be a sphere ~ pierced with those holes? ++ Could I behold that endless height, ~ I'll turn my face.
= Thou hast made me (Donne, Holy Sonnet)
C 8,6 Thou hast made me, and shall Thy work decay ~ draw mine iron heart.
= A goodbye with a compass (Donne, A Valediction Forbidding Mourning)
C 4,4,4,4,4,4,4,4,4 As virtuous men pass mildly away ~ is innocent. ++ Dull sublunary lovers' love ~ end where I begun.
= One chapter, a better language (Donne, Devotions, Meditation 17)
D Perchance he for whom this bell tolls ~ united to God.
D Neither can we call this a begging of misery ~ who is our only security.
= A God of pictures (Donne, Devotions, Expostulation 19)
D My God, my God, thou art a direct God ~ a real, a literal? || , as all profane authors seem ~ the Dove that flies || ; for there are places that thy servants Hierom ~ these or those places
= The tuned instrument (Donne, Hymn to God, my God, in my Sickness)
C 5,5,5,5,5,5 Since I am coming to that Holy room, ~ think here before ; ++ Whilst my physicians ~ the Lord throws down."
= A fly, a door and the sun at noon (Donne, two sermons)
L I throw my selfe downe in my Chamber ~ perfect in this world.
L God made Sun and Moon to distinguish seasons ~ all times are his seasons.
= A sermon to the Virginia Company, 1622 (Donne)
L To be a King signifies ~ and not till then
= The young man's happy bargain (Herbert, Affliction)
H 6,6,6,6,6,6,6,6,6,6,6 When first thou didst entice ~ world of mirth. ++ What pleasures could I want ~ that I lived. ++ When I got health ~ nor persevere. ++ Yet lest perchance ~ if I love thee not.
= Something understood (Herbert, Prayer)
H 4,4,4,2 Prayer the Churches banquet ~ something understood.
= A tenant looks for his Lord (Herbert, Redemption)
H 4,4,4,2 Having been tenant long ~ said, and died.
= No hearing (Herbert, Deniall)
H 5,5,5,5,5,5 When my devotions could not pierce ~ But no hearing. ++ O that thou shouldst give dust ~ mend my ryme.
= I will abroad (Herbert, The Collar)
W 9,7,10,6,4 I struck the board ~ All wasted ? ++ Not so, my heart! ~ My Lord.
= After so many deaths I live and write (Herbert, The Flower)
F 7,7,7,7,7,7,7 How fresh, O Lord ~ if we could spell. ++ O that I once past changing were ~ by their pride.
= A brittle window (Herbert, The Windows)
W 5,5,5 Lord, how can man preach ~ conscience ring.
= The parson praying and preaching (Herbert, The Country Parson)
P THE Countrey Parson, when he is to read divine services ~ he performes his duty.
P THE Countrey Parson preacheth constantly ~ every word is hart-deep. || Herein also he serves himselfe ~ even over their heads. || , especially with Countrey people ~ fire to kindle them
= A little book, and a last song (Walton, Life of Herbert)
I Mr. Herbert spoke to this purpose: ~ less than the least of God's mercies."
I And this ought to be noted, ~ I license the whole book."
I "I now look back upon the pleasures ~ enjoyment of Heaven before he enjoyed it.
I The Sunday before his death, ~ and said,
Z 4 My God, my God, ~ attribute to sing.
I And having tuned it, he played and sung:
Z 7 The Sundays of man's life, ~ More plentiful than hope.
I Thus he sung on earth ~ now sing in Heaven.
= The sermon behind the story (Bunyan, The Heavenly Footman)
B The doctrine is this: THEY THAT WILL HAVE HEAVEN, ~ And LET US RUN, saith he.
B Third—CONTINUING ~ that ye may obtain.'
B Third, Because the way is long ~ land of promise.
B The First Direction. If thou wouldst so run ~ way that leads to it.
B If thou now say, Which is the way? ~ he saveth thy soul.
B The Third Direction. Not only thus, ~ Thou must SO RUN. || Men that run for a wager ~ in their running.
B The Seventh Direction. In the next place, ~ SO RUN.
B The Eighth Direction. Take heed ~ follow me' || If thou art in the way ~ turn thee back again.
= One hour to run away (Bunyan, A Relation of my Imprisonment)
G Upon the 12th of this instant, November 1660, ~ persecutors, etc.
= Only promise (Bunyan, A Relation of my Imprisonment)
G Well, when I came to the justice again, ~ which God had called me to. || with such seeming affection ~ Beware of men, etc. || Fost. He told me that I was the nearest ~ babes and sucklings.
= Elizabeth Bunyan before the judges (Bunyan, A Relation of my Imprisonment)
G Now, at that assizes, because I would not leave ~ whether it be bad.
= Fingers in his ears, and Charity's question (The Pilgrim's Progress, Part 1)
1 So I saw in my dream that the man began to run. ~ middle of the plain.
1 Then said Charity to Christian, Have you a family? ~ why they came not?
1 CHR. Why, my wife ~ wander in this manner alone.
= Ignorance at the gate (The Pilgrim's Progress, Part 1)
1 Now while I was gazing ~ it was a dream.
= Christiana opens the door (The Pilgrim's Progress, Part 2)
B Then said she to her children, Sons, ~ thy Father's threshold.
B Christiana at this was greatly abashed ~ further gate.
S Christiana tells her four sons, and they weep for joy. Then two neighbors knock. One is Mrs. Timorous. The other is a young woman named Mercy.
B Tim. Prithee, what new knowledge ~ not to disquiet me farther. || , to which the best palaces ~ dunghill
B MERCY. Neighbour, I did, indeed, ~ kept that to herself.
S The neighbors laugh at Christiana behind her back. She has already started on the road.
B By this time, Christiana was got on her way, ~ salvation.
Y 8 Let the Most Blessed be my guide ~ Whate'er shall me betide.
= A rake, a spider and a hen (The Pilgrim's Progress, Part 2)
B This done, and after these things ~ too true.
B When the Interpreter had shown them this, ~ bowed before the Interpreter.
B He had them then into another room, ~ seeth the enemy come.
B After this He led them into His garden, ~ quarrel not with one another.
= The shepherd boy's valley (The Pilgrim's Progress, Part 2)
B We need not to be so afraid of this Valley, ~ evil spirit; when, alas! it is for the fruit of their doing, that such things do befall them there.
B But we will come again to this Valley ~ So they hearkened, and he said—
Y 4,4,4 He that is down needs fear no fall; ~ Is best from age to age.
B Then said the guide, Do you hear him? ~ words of life
B MERCY. Then said Mercy, I think I am as well ~ whence he came, what he has done, and to what the King has called him; here one may think, and break at heart, and melt in one's spirit
= Mr. Fearing (The Pilgrim's Progress, Part 2)
B Why, he was always afraid ~ sigh aloud.
B Only he seemed glad when he saw the Cross ~ acceptance at last.
B When we went also from the House Beautiful, ~ no fear of God.
= Valiant-for-truth, and his song (The Pilgrim's Progress, Part 2)
B VALIANT. I am of Dark-land; ~ far and near.
S Great-heart asks what his father and mother said. They told him about giants, lions, nets and dark valleys. They said many pilgrims had turned back, and that Christian himself had drowned.
B GREAT-HEART. And did none of these things ~ come to this place.
Y 8,8,8 Who would true valour see, ~ He'll labour night and day ++ To be a pilgrim.
= Christiana crosses the river (The Pilgrim's Progress, Part 2)
B there was a post come from the Celestial City, ~ respective places. || But she gave Mr. Stand-fast a ring.
= Crutches, a song, and all the trumpets (The Pilgrim's Progress, Part 2)
B In process of time there came a post ~ on the other side. || Now, Mr. Despondency's daughter, ~ go with her father.
= The river has been a terror to many (The Pilgrim's Progress, Part 2)
B Then there came forth a summons for Mr. Stand-fast ~ my reader ADIEU. || Then he called unto him Mr. Great-heart, ~ they may prevail.
= Praise from the neighbors (Grace Abounding)
G But how it came to pass, I know not; I did from this time ~ sports and plays.
G Wherefore I fell to some outward reformation ~ any man in England.
G But, I say, my neighbours were amazed ~ for about a twelvemonth, or more. || ; and truly, so they well might; ~ become a sober man
= Three or four poor women in the sun (Grace Abounding)
G But upon a day, the good providence of God ~ found a new world || They also discoursed of their own ~ any good.
G Thus, therefore, when I had heard ~ such a one.
G About this time, the state and happiness ~ body and soul and sin.
= Arms of grace so wide (Grace Abounding)
G My grace is sufficient. ~ such as I besides.
G Wherefore, one day, when I was in a meeting ~ bigger than others be. || ; for my fears again ~ sad and fearful
G But one day, as I was passing in the field, ~ all my redemption.
= A stone room, and a blind child (Grace Abounding)
G and there have lain now complete twelve years, ~ imprisoned condition.
G But notwithstanding these helps, ~ I must do it, I must do it || Thou must be beaten, ~ wind should blow upon thee.
G I had also this consideration, ~ the way of God.
G Now was my heart full of comfort; ~ teaching I have had by it.
= The boy who asked questions (Gronniosaw)
U I was born in the city Bournou; ~ thankfulness.
U My dear mother says I, pray tell me who is ~ dejected and melancholy.
U About this time there came a merchant ~ I must go.
S His mother rode with him on a camel for more than three hundred miles. The merchant's promise was false. At the Gold Coast a king ordered his death, and then spared him and had him sold as a slave. A Dutch captain bought him.
U He used to read prayers in public ~ because I was black.
= My father lived at Bournou (Gronniosaw)
S The captain sold him in Barbados. A family in New York bought him. Then a minister bought him. The book calls the minister “Mr. Freelandhouse.”
U He took me home with him, and made me kneel down, ~ made by Him.
S At school he learned to read. He heard sermons on judgment and fell into deep sadness. His mistress gave him a book by Bunyan, The Holy War.
U I found his experience similar to my own, ~ answer with my own.
S A long, dark time followed. He was ill and very sad.
U The last night that I continued in this place, ~ benefited by his discourse. || a poor heathen
U About a quarter of a mile from my Master's house ~ I experienced there. || I now began to relish the book ~ delight in it.
= Four carrots (Gronniosaw)
S The minister died and left him his freedom. James Albert, as he was now called, worked, went to sea and came to England. He thought all the people there would be holy. Some of them stole his money. He married Betty, a weaver. They moved to find work.
U I cannot but admire the footsteps of Providence; ~ a pilgrim here
U My dear wife and I were now both unemployed, ~ comfortable meal.—We did not forget to thank the LORD for all his goodness to us.
U As Pilgrims, and very poor Pilgrims, ~ AMEN.
= Honey (Edwards, A Divine and Supernatural Light)
E That there is such a thing as a Spiritual and Divine Light, ~ natural means.
E It is no impression upon the mind, ~ different thing from it.
E This spiritual light is not the suggesting ~ taught in the word of God.
E He that is spiritually enlightened truly apprehends ~ divine attribute.
E Thus there is a difference between having an opinion ~ that it is excellent.
E This is the most excellent and divine wisdom ~ in divinity without grace.
E This spiritual light is the dawning ~ stormy and dark world.
E This light, and this only, has its fruit ~ that obey him.
= The door flung open (Edwards, Enfield, 1741)
E The God that holds you over the pit of hell, ~ dreadfully provoked
E and yet it is nothing but his hand ~ every moment.
E And now you have an extraordinary opportunity, ~ hope of the glory of God. || that were very likely ~ now a happy state,
= Heaven is a world of love (Edwards, Charity and Its Fruits)
X Heaven is a part of creation that God has built ~ his abode for ever
X God is the fountain of love, as the sun is the fountain of light. ~ fountain of love.
X There dwells God the Father, who is the father of mercies, ~ purchased
X There, in heaven, this infinite fountain ~ deluged with love
X There are many things in this world that in the general ~ perfectly lovely in heaven.
X Every gem which death rudely tears away ~ never end.
X They shall have no fear that the declarations ~ really and truly felt.
X There shall be no wall of separation in heaven ~ Father's house.
= The way up the hill (Edwards, Charity and Its Fruits)
X Be content to pass through all difficulties ~ be at rest.
X If you would be in the way to the world of love, ~ rest, and joy.
= What the son saw (Jonathan Edwards the younger, 1791)
Q Should we be willing, that the Africans ~ where shall it end ?
Q It is unjust in itself. ~ rob, or to murder them.
Q Perhaps, though this truth be clearly ~ mercy to the poor || as Abraham, Jacob, ~ concubinage was wrong.
Q But methinks I hear some say, ~ manumitting thy slave.
Q You may plead, that you use your slave well ~ still a robber
= Learn to read (Jupiter Hammon)
M Now I acknowledge that liberty is a great thing, ~ hope in his mercy.
M Those of you who can read, I must beg you ~ book of no worth.
M If we should ever get to heaven, ~ being slaves.
= A wise man, for one day (Rasselas, chapters 11 and 18)
R “The Europeans,” answered Imlac, “are less unhappy ~ little to be enjoyed.”
R AS he was one day walking ~ studied sentences. || is no more emaciated by envy, ~ depressed by grief;
= The hermit packs his bag (Rasselas, chapters 21 and 22)
R THEY came on the third day, ~ gazed with rapture.
R “When I find young men so humble ~ present system.
= The choice of eternity (Rasselas, chapters 45, 48 and 49)
R “Praise,” said the sage with a sigh, ~ I have not attained.”
R “Let us return,” said Rasselas, “from this scene ~ choice of eternity.”
R IT was now the time of the inundation ~ return to Abyssinia.
= Petitions yet remain (Johnson, The Vanity of Human Wishes)
J 26 Where then shall hope and fear ~ does not find.
= The single talent (Johnson, On the Death of Mr. Robert Levet)
J 4,4,4,4,4,4,4,4,4 Condemn'd to hope's delusive mine, ~ the nearest way.
= Two letters and a last prayer (Johnson)
S To Francis Barber, at school in Hertfordshire, May 1768.
2 I have been very much out of order. ~ Be a good boy.
S To the same, at the same school, September 1770.
2 I am at last sat down to write to you, ~ no encouragement
S A prayer before he took Communion for the last time, December 1784.
4 Almighty and most merciful Father, I am now as to human eyes, ~ JESUS CHRIST. Amen.
= No man is by nature the property of another (Johnson, 1777)
3 It must be agreed that in most ages ~ declare him free.
'''
