# Makes prose.js, chosen parts of five Greek and Roman prose writers, from Project Gutenberg plain texts, all in the public domain:
#   2707 and 2456 Herodotus, translated by G. C. Macaulay (1890) | 7142 Thucydides, translated by Richard Crawley (1874)
#   1656 Apology, 1657 Crito, 1497 Republic, 1672 Gorgias: Plato, translated by Benjamin Jowett
#   2808 Cicero, On Friendship, translated by E. S. Shuckburgh | 15877 Thoughts of Marcus Aurelius, translated by George Long (1862)
# python3 prose.py <folder with those .txt files>      This is a selection for readers of 14 and 15.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. No word is added or changed, except one printing slip in Marcus 11, 18 ("nattering", read "flattering", as in the copy of the same translation at classics.mit.edu).
# Taken out without a mark: footnotes and their numbers or letters, section numbers, and marks for doubtful text. Added: the names of the speakers where the book gives none, and the book and section of Marcus Aurelius.
# Left out on purpose: sexual matters, torture, the worst of the plague, and lines that speak of death as better than life. The lessons say so.
import re,json,sys,os
def paras(n):
    t=open(os.path.join(sys.argv[1],n+'.txt'),encoding='utf-8-sig').read().replace('\r','')
    t=t[t.index('*** START'):t.index('*** END')]
    t=t.replace('avoid nattering men','avoid flattering men')
    return [re.sub(r'\s+',' ',x).strip() for x in re.split(r'\n\s*\n',t) if x.strip()]
B={k:paras(k) for k in '2707 2456 7142 1656 1657 1497 1672 2808 15877'.split()}
def marcus():      # (book, section) -> numbers of its paragraphs
    M={};b=0;R={r+'.':i+1 for i,r in enumerate('I II III IV V VI VII VIII IX X XI XII'.split())};P=B['15877']
    for i in range(150,len(P)):
        p=P[i]
        if p in R:b=R[p];s=1;M[b,1]=[];continue
        if b==12 and p.startswith('INDEX'):break
        if re.match(r'\[[A-Z]\]|\[Illus|\[Greek|This in |Among the Quadi|If these words|Antoninus says',p):continue
        m=re.match(r'(\d+)\. ',p)
        if m and int(m[1])==s+1:s+=1;M[b,s]=[]
        M[b,s].append(i)
    return M
M=marcus()
def clean(n,p):
    if n in('2707','2456'):p=re.sub(r'^\d+[.,] ','',p);p=re.sub(r' \d{1,3}(?=[ .,;:)"]|$)','',p);p=p.replace('--','—')
    if n=='15877':p=re.sub(r'^\d+\. ','',p);p=re.sub(r'\[[A-Z]\]','',p);p=re.sub(r' ?\+','',p);p=re.sub(r' \((?:[ivx]+\. ?\d+(?:, \d+)*(?:; )?)+\)','',p)
    if n=='2808':p=re.sub(r'^\d+\. ','',p);p=p.replace('_','')
    if n in('1657','1656','1672'):p=re.sub(r' \((?:compare|Homer, |E\.g\.|Or, I am|Aristoph\.|Probably)[^()]*(?:\([^()]*\)[^()]*)*\)','',p)
    p=p.replace('--','—');p=re.sub(r' ?— ?','—',p)
    if '"' in p or "'" in p:        # straight quotation marks become curly ones
        p=re.sub(r'(^|[\s(—“‘])"',r'\1“',p).replace('"','”');p=re.sub(r"(^|[\s(—“])'",r'\1‘',p).replace("'",'’')
    return re.sub(r'\s+',' ',p.replace('“ the hour','“the hour')).strip()
NAMES='SOCRATES CRITO POLUS Laelius Loelius Laclius Fannius Scaevola Athenians Melians'.split()
# "= title" starts a part. "7142:194-200" takes paragraphs of that book; "15877@4:7" takes section 7 of Book 4 of Marcus. After ||, "a ~ b" is a piece to cut out, from words a to words b, both cut.
CUT=open(__file__,encoding='utf-8').read().split("\n'''CUTS\n")[1].split("\n'''")[0]
def main():
    S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if l[:2]=='= ':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        r,*cuts=l.split(' || ');used=set()
        if '@' in r:
            k,r=r.split('@');b,s=r.split(':');a,z=map(int,(s.split('-')*2)[:2])
            items=[(i,f'Book {b}, {s}') for s in range(a,z+1) for i in M[int(b),s]]
        else:
            k,r=r.split(':');a,z=map(int,(r.split('-')*2)[:2]);items=[(i,None) for i in range(a,z+1)]
        i0=items[0][0]
        if last and last[0]==k:assert i0>last[1],l
        if last and k!='15877' and (k,i0)!=(last[0],last[1]+1):S[n].append([0,'. . .'])
        last=(k,items[-1][0])
        for i,who in items:
            p=clean(k,B[k][i])
            m=re.match(r'([A-Za-z]+)[.:] ',p)
            if m and m[1] in NAMES and k!='1656' and k!='1497':who={'SOCRATES':'Socrates','CRITO':'Crito','POLUS':'Polus','Loelius':'Laelius','Laclius':'Laelius'}.get(m[1],m[1]);p=p[m.end():]
            if k=='1656':
                if 49<=i<=89:who='Meletus' if len(p.split())<21 and i in MEL else 'Socrates'
            for c in cuts:
                x,_,y=c.partition(' ~ ');y=y or x
                if x not in p:continue
                j=p.index(x);assert y in p[j:],(k,i,'not found',y)
                used.add(c);q=p.index(y,j)+len(y);p=p[:j].rstrip()+' . . . '+p[q:].lstrip()
            p=re.sub(r'(?<= )\. \. \. ([,;:])',r'. . .\1',p);p=re.sub(r'(?: \. \. \.){2,}',' . . .',p)
            p=re.sub(r'\. \. \. ([”’?!)])',r'. . .\1',p);p=re.sub(r'(?<= )\. \. \. \.(?! \.)','. . .',p);p=re.sub(r'([“‘]) ?\. \. \.',r'\1. . .',p).strip()
            if k=='1672' and not who:who='Socrates'
            if k=='2808' and not who and (not S[n] or S[n][-1][1]=='. . .'):who='Laelius'
            S[n].append([0,p]+([who] if who else []))
        for c in cuts:
            if c not in used:print('CUT NOT USED',l[:14],c)
    W=lambda x:re.findall(r'[a-zà-ÿæœ]+',x.lower())
    raw={k:' '.join(W(' '.join(clean(k,p) for p in v))) for k,v in B.items()};raw=' | '.join(raw.values())      # check: every piece between two marks is in a book, word for word
    for k,v in S.items():
        for x in v:
            for y in re.split(r'\. \. \.',x[1]):assert ' '.join(W(y)) in raw,(k,y[:90])
            m=re.search(r'\b(lie with|naked|seduced|concubine|suicide|impaled|illegitimate|bowels|privy|womanish|effeminate|dice)\b|\d|[_+\[\]"]',x[1]);m and print('LOOK',k,m[0],x[1][max(0,m.start()-50):m.end()+40])
    open('prose.js','w',encoding='utf-8').write('// Chosen parts of Herodotus, Thucydides, Plato, Cicero and Marcus Aurelius in public domain translations. Made by days/prose.py\nTEXTS.prose='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len((x[1]+' '+(x[2] if len(x)>2 else '')).split()) for x in v) for k,v in S.items()}
    print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1],'|',c[k])
MEL={50,52,54,56,58,60,62,64,66,69,71,73,76,78,80,82,86,88}
if __name__=='__main__':main()
'''CUTS
= Solon and Croesus (Herodotus, Book 1)
2707:56-60 || when these, I say, ~ Lydian dominions, || and in this the deity ~ continue to live. || and these seventy years give ~ go to the seventy years,
2707:61 || First there came ~ fall down upon his son.
2707:123-125
= Xerxes counts his army (Herodotus, Book 7)
2456:584-590 || He then made answer and said: “To another ~ full of jealousy.” || For first we march ~ nomad tribes.
2456:640-644 || and yet if your State ~ an empty vaunt. || Then after he had conversed ~ invade Hellas.
= Thermopylae (Herodotus, Book 7)
2456:753-758 || Afterwards from fear ~ by the Lacedemonians.
2456:760-764 || This path of which we speak ~ narrowest part. || In this part of the mountain ~ their own offer. || by this time the Barbarians were close upon them. These, ~ in order for battle. || for an oracle had been given ~ it ran thus:
2456:768-772 || Of these the Thebans ~ as hostages; but || The commander of these was ~ Diadromes. || for thus it had been enjoined ~ and the ascent. || Moreover of the Persians there fell ~ his only child. || now this hillock is ~ for Leonidas.
2456:774-777
2456:781 || , suffering extremely
2456:783
= The funeral speech, first half (Thucydides, Book 2)
7142:194-200
= The funeral speech, second half (Thucydides, Book 2)
7142:201-207
= The plague at Athens (Thucydides, Book 2)
7142:210
7142:214-216 || The bodies of dying men ~ just as they were; for || Many from want ~ went off.
7142:224 || He accordingly came forward and spoke as follows:
= The Melian debate (Thucydides, Book 5)
7142:688-710 || The next summer Alcibiades ~ of their empire. || with thirty ships ~ and the islanders
7142:716-719 || You will surely not be caught ~ guard against; and
7142:721 || Summer was now over. ~ escaped them. About the same time
= The oldest charge (Plato, Apology)
1656:37-40 || And hardest of all, ~ a Comic poet.
1656:42-47 || I will tell you the tale ~ oracle irrefutable.
= Socrates questions Meletus (Plato, Apology)
1656:48-90 || For if the demigods ~ of horses and asses.
= The gadfly (Plato, Apology)
1656:91-98 || (or if not that ~ prosecuted at all) || There is Crito, who ~ forgotten—I will make way for him.
= The verdict and the last words (Plato, Apology)
1656:99-111 || and I think that such are ~ no better than women. || And I may say, I think, ~ thousand drachmae. || Reflecting that I was really ~ all his actions. || For I am in want, ~ in the Prytaneum is the just return. || And why should I live in prison ~ and cannot pay. || I suppose that these things ~ they are well. || You are my friends, and I should ~ happened to me. || Now if you suppose that there is no consciousness ~ only a single night. || Nay, if this be true, let me die again and again. || What do I take to be ~ to evil and not to good. || But I see clearly ~ gave no sign.
= Before dawn in the prison (Plato, Crito)
1657:20-52
= Never do wrong in return (Plato, Crito)
1657:53-70 || Shall I return to your old argument ~ allowed by me or disallowed.
1657:75-106 || And will life be worth having, ~ depraved by injustice?
= The Laws speak (Plato, Crito)
1657:107-119 || Your father married your mother by our aid and begat you. || None, I should reply. ~ Right, I should reply. || and here in this city ~ of your satisfaction. || set off with ludicrous ~ manner is of runaways; || and is existence worth having on these terms?
= The ring of Gyges (Plato, Republic, Book 2)
1497:909-914 || he seduced the queen, and with her help || or go into houses and lie with any one at his pleasure,
= The cave (Plato, Republic, Book 7)
1497:3176-3213
= Back into the cave (Plato, Republic, Book 7)
1497:3214-3227
1497:3232-3245
= The man, the lion, and the beast (Plato, Republic, Book 9)
1497:4344-4377 || Eriphyle took ~ a worse ruin.
1497:4380-4389
1497:4392-4400
= A friend is dead (Cicero, On Friendship)
2808:17-18 || The same mark of respect ~ critics. || on the Nones of this month, when we augurs met ~ for consultation,
2808:20
2808:23-26
= What a friend is (Cicero, On Friendship)
2808:27-28 || I do not, however, press ~ as the phrase is.
2808:30 || Then there are those ~ cannot possibly exist.
2808:32-34 || To begin with, how can life ~ good-will of a friend? || They say that a certain philosopher ~ practically attests by experience.
2808:41-42 || The Latin word ~ mutual affection. || and next, when the passion of love ~ light of virtue. || Who, for instance, fails ~ always will detest. || And if any one thinks ~ far from noble. || If this had been the case ~ own resources. Whereas the truth is quite the other way.
2808:76 || And so on with the rest; ~ venom of his bitter temper.
= Should you do wrong for a friend? (Cicero, On Friendship)
2808:47-49 || to pander to a man’s unholy desires or || The wickedness of such ~ as it was deserved. || For, seeing that a belief ~ most eager of them all.
2808:50 || For things have come ~ stop them. What is the point of these remarks? This: || Both of them accordingly committed suicide.
2808:52
2808:54-55
2808:57-59 || They, of course, can count ~ possibility of friendship.
= Choosing, testing, and telling the truth (Cicero, On Friendship)
2808:60-63 || We submit to make requests ~ those of our friends. || He could not be induced ~ his own supremacy. || Why, it will follow ~ fortune of his friends.
2808:65-66 || And to say nothing of that, ~ bring himself to do that.
2808:68 || Novelty, indeed, ~ mountainous and covered with forest. || For it often happens ~ equal. || You know the legends ~ nearest and dearest.
2808:71 || unless, indeed, the injurious ~ rectitude || Again, if a change ~ rancour.
2808:74 || Those who enjoy ~ grave disaster forces them to make trial of them.
2808:77-79
2808:86-87 || When Virtue has reared ~ what is to us the goal. || and ever wilt live || And it is not my eyes only, ~ before his eyes. || We had one house, ~ gaze of the world?
= What I learned, and from whom (Marcus Aurelius, Book 1)
15877@1:1-3
15877@1:5 || nor a partisan either ~ gladiators’ fights;
15877@1:7-8
15877@1:13 || ; and to be ready to speak ~ Athenodotus
15877@1:14-17 || I learned to know Thrasea, ~ from him || And I observed that he had overcome all passion for boys; and || and he released his friends ~ always found him the same || And the things which conduce ~ did not want them. || No one could ever say ~ easily led by them. || He took a reasonable care ~ external applications. || Further, he was not fond ~ usual occupations. || His secrets were not many, ~ slaves. || His dress came ~ all his behavior. || And that might be applied ~ illness of Maximus. || Further, I am thankful ~ deferred the time; || that my children have not been stupid ~ still young; || that I never touched ~ I was cured, and, || and that remedies have been ~ gods and fortune.
= The morning and the mind (Marcus Aurelius, Books 2, 4, and 5)
15877@2:1
15877@2:4-5
15877@2:7-8
15877@4:3 || —But perhaps thou art dissatisfied with that ~ they who will praise thee. || But among the things readiest ~ life is opinion.
15877@4:17-18
15877@4:24
15877@4:31
15877@4:49 || Why then is that rather ~ thou knowest the will of nature.
15877@5:1
15877@5:5-6 || —Must a man then be ~ omit any social act.
15877@5:16
15877@5:20
= A ruler and a neighbor (Marcus Aurelius, Books 6 to 8)
15877@6:2 || ; and whether dying ~ what we have in hand
15877@6:20-21
15877@6:26
15877@6:30 || , not even requiring ~ usual hour
15877@6:39
15877@6:44 || If the gods have determined ~ is conformable to his own constitution and nature. But
15877@6:48
15877@6:53-54
15877@7:59
15877@7:61
15877@8:16
15877@8:34 || or a head,
= When someone wrongs you (Marcus Aurelius, Books 4 to 12)
15877@4:7-8
15877@6:6
15877@7:15
15877@7:22 || , and that soon both of you will die
15877@7:26
15877@7:65
15877@8:51 || Neither in thy actions ~ no leisure. || kill thee, cut thee in pieces,
15877@8:59
15877@9:4-5
15877@9:11
15877@10:4
15877@10:16
15877@10:30
15877@11:8-9
15877@11:13
15877@11:18 || and in another respect ~ over the herd || Second, consider what kind ~ what they do. || Sixth, consider ~ laid out dead.
15877@12:17 || [For let thy efforts be—]
= To do wrong or to suffer it (Plato, Gorgias)
1672:496-502
1672:520-533
1672:534 || for he had no title ~ and had been killed.
1672:535-557 || you may, if you will, summon ~ whom you choose;— || For, indeed, we are at issue ~ disgraceful than this?
1672:563-576 || O Polus, I am not a public man, ~ the company now; but || his suffrage I know how ~ to them.
1672:587-588
1672:593-618
1672:1250
'''
