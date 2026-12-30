# Makes macbeth.js, nearly all of Macbeth by William Shakespeare, for readers of 16 and 17.
# python3 macbeth.py <folder with 1533.txt>
#   1533 Macbeth, Project Gutenberg (the PG Shakespeare Team): a modern-spelling text in the public domain in the United States. The oldest text is the First Folio of 1623 (Gutenberg 2264).
# Every cut inside a speech is marked " . . . ". A line with only ". . ." means that whole speeches are left out there. No word is added or changed, except the two typing slips in SLIPS, mended from the Folio, and one missing capital letter.
# Left out on purpose: the Porter's jokes about lust, drink, a suicide and a tailor; the gore of Act 1, Scene 2 and of the last scene; Lady Macbeth's words about killing her own baby; the witches' lines that insult Jews, Turks and Tartars, and the child's finger beside them;
#   blood and body parts in the brew; Malcolm's talk of lust; "The devil damn thee black"; "Be not a niggard of your speech" (the word means a miser, but it sounds like a slur); Macbeth's words about dying on his own sword, and the lines on how the queen died; most of Act 4, Scene 2.
# Also left out: Act 3, Scene 5 and Hecate's entrance in Act 4, Scene 1, which many scholars give to Thomas Middleton, and the passage on the healing touch of King Edward in Act 4, Scene 3. The lessons say so.
import re,json,sys,os
SLIPS=[('Thou are too like the spirit','Thou art too like the spirit'),('Thing’s have been strangely borne','Things have been strangely borne'),('\nhath made his pendant bed','\nHath made his pendant bed')]
T=open(os.path.join(sys.argv[1],'1533.txt'),encoding='utf-8-sig').read().replace('\r','')
for a,b in SLIPS:
    assert T.count(a)==1,a;T=T.replace(a,b)
T=T[T.rindex('\nACT I\n'):T.index('*** END')]
# "= act.scene title" starts a part. "a ~ b" is a piece to cut, from the words a to the words b, both cut. "* a ~ b" keeps only that piece of the scene. A bar | in a or b is a line end.
CUTS='''= 1.1 three voices in a storm
= 1.2 news from the battle
And Fortune, on his damned quarrel smiling, ~ Show’d like a rebel’s whore.
Till he unseam’d him ~ upon our battlements.
= 1.3 the meeting on the heath
= 1.4 a king gives his thanks
= 1.5 a letter comes home
= 1.6 a guest at the gate
= 1.7 “If it were done”
I would, while it was smiling ~ Have done to this.
= 2.1 the dagger
= 2.2 “I have done the deed”
= 2.3 knocking at the gate
Here’s a farmer ~ here you’ll sweat for’t.
Faith,|here’s an English tailor ~ roast your goose.
; and drink, sir, is ~ I made a shift to cast him.
their daggers|Unmannerly ~ breech’d with gore.
= 2.4 the day after
= 3.1 two men with a grievance
= 3.2 husband and wife
= 3.3 a torch goes out
= 3.4 the empty chair
With twenty trenched ~ death to nature.
That, when the brains ~ there an end;
= 3.6 what people dare to say
= 4.1 the cauldron and the kings
In the poison’d ~ entrails throw.—
Liver of blaspheming ~ by a drab,
SECOND WITCH.|Cool it with ~ [_Exit Hecate._]
FIRST WITCH.|Pour in sow’s ~ Into the flame.
= 4.2 a mother and her son
* LADY MACDUFF.|Sirrah, your father’s dead. ~ To say I have done no harm?
= 4.3 a test, and terrible news
but there’s no bottom ~ Finding it so inclin’d.
Than summer-seeming ~ lust;
 Enter a Doctor. ~ speak him full of grace.
Be not a niggard ~ of your speech:
= 5.1 the queen walks in her sleep
= 5.2 four lords on the road
= 5.3 the yellow leaf
The devil damn ~ thee black,
= 5.4 a wood gets ready to walk
= 5.5 “Tomorrow, and tomorrow”
= 5.6 throw down the branches
= 5.7 young Siward
= 5.8 the last fight
MACBETH.|Why should I play ~ Do better upon them.
Behold, where stands|Th’ usurper’s ~ cursed head:
 with Macbeth’s ~ head.
Who, as ’tis thought, ~ Took off her life;—'''
ROM=['','I','II','III','IV','V','VI','VII','VIII']
def scene(a,s):
    t=T[T.index(f'\nACT {ROM[a]}\n'):];n=f'\nACT {ROM[a+1]}\n';t=t[:t.index(n)] if n in t else t
    t=t[t.index(f'\nSCENE {ROM[s]}. '):].split('\n',2)
    b=t[2];m=b.find('\nSCENE ');return t[1].split('. ',1)[1],(b[:m] if m>0 else b)
NAME=re.compile(r"^(?:[A-Z][A-Z ]+(?:, [A-Z]+)?)\.$")
nice=lambda w:w.title().rstrip('.')
def parse(where,b,talk=0):       # talk=1: Act 5, Scene 1, where all but the doctor's last speech is prose
    out=[[0,'['+where+']']];last=None
    for blk in re.split(r'\n\s*\n',b):
        L=[l for l in blk.split('\n') if l.strip()]
        if not L:continue
        if L[0]=='@@':out.append([0,'. . .']);continue
        who=None
        if NAME.match(L[0]):who=last=nice(L.pop(0))
        elif L[0][0] not in ' @':who=last          # the same person speaks on after a stage direction
        cur=[]
        def flush():
            nonlocal cur
            if cur:
                y=[re.sub(r'\[.*?\]','',z).strip() for z in cur]
                caps=sum(not re.match('[a-z]',z) for z in y[1:])       # a new line of verse begins with a capital, a wrapped line of prose mostly does not
                prose=max(map(len,y))>61 and not(len(y)>3 and caps>.8*(len(y)-1)) or talk and len(y)<4
                x=(' ' if prose else '\n').join(cur);out.append([0 if prose else 1,x]+([who] if who else []));cur=[]
        dr=''
        for l in L:
            if l=='@@':flush();out.append([0,'. . .']);continue
            if l[0]==' ' and not dr:            # a stage direction stands alone
                flush();dr=l.strip()
            elif dr:dr+=' '+l.strip()
            else:cur.append(l.rstrip());continue
            if not(dr[0]=='[' and ']' not in dr):
                nxt=L[L.index(l)+1] if L.index(l)+1<len(L) else ''
                if nxt[:1]==' ' and nxt.strip()[:1]!='[' and not nxt.strip().startswith(('Enter','Thunder','Alarum')):continue
                x=re.sub(r'\s+',' ',dr);out.append([0,x if x[0]=='[' else '['+x+']']);dr=''
        flush()
    return out
def tidy(x):
    x=x.replace('_','');x=re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',x)
    x=re.sub(r' ?\n ?',lambda m:'\n',x);return re.sub(r'  +',' ',x).strip()
def main():
    S={};N={};k=0;raw=re.sub(r'[^a-zæ]+',' ',T.replace('_','').lower());cuts=0
    for l in CUTS.split('\n'):
        if l[:2]=='= ':
            k+=1;n,t=l[2:].split(' ',1);a,s=map(int,n.split('.'));w,b=scene(a,s);S[k]=[w,b];N[k]=f'Act {a}, Scene {s}: {t}';continue
        b=S[k][1];keep=l[:2]=='* ';x,y=[z.replace('|','\n') for z in l[2 if keep else 0:].split(' ~ ')]
        assert b.count(x)>=1,('CUT not found',x);i=b.index(x)
        assert y in b[i:],('CUT end not found',y);j=b.index(y,i)+len(y);cuts+=1
        if keep:S[k][1]='@@\n\n'+b[i:j]+'\n\n@@';continue
        whole=bool(re.match(r'[A-Z ]+\.\n|\s*Enter a',x))
        S[k][1]=b[:i].rstrip()+'\n\n@@\n\n'+b[j:].lstrip('\n') if whole else (b[:i]+' . . . '+b[j:]).replace('\n . . . ','\n. . . ')
    for k,(w,b) in S.items():
        S[k]=[[*x[:1],tidy(x[1]),*x[2:]] for x in parse(w,b,N[k].startswith('Act 5, Scene 1:'))]
        for i in range(len(S[k])-1,0,-1):       # one speaker with no break between is one speech
            if len(S[k][i])==3 and S[k][i-1][:1]+S[k][i-1][2:]==S[k][i][:1]+S[k][i][2:]:
                if S[k][i-1][1].endswith(' . . .'):S[k][i-1][1]=S[k][i-1][1][:-6];S[k].insert(i,[0,'. . .'])       # whole speeches are gone here
                else:S[k][i-1][1]+='\n'+S[k].pop(i)[1]
        S[k]=[x for i,x in enumerate(S[k]) if x[1] and not(x[1]=='. . .' and i and S[k][i-1][1]=='. . .')]
    for k,v in S.items():           # check: every piece between two marks is in the book, word for word
        for x in v:
            for y in x[1].split('. . .'):assert re.sub(r'[^a-zæ]+',' ',y.lower()).strip() in raw,(k,y[:90])
            m=re.search(r'\b(whore|Jew|Turk|Tartar|lechery|urine|brains out|niggard|lust|entrails|drab|gibbet|hanged himself)\b|[_@"]',x[1]);m and print('LOOK',k,m[0],'|',x[1][:120].replace('\n',' / '))
    open('macbeth.js','w',encoding='utf-8').write('// Nearly all of Macbeth by William Shakespeare, in the public domain modern-spelling text of Project Gutenberg 1533. Made by days/macbeth.py\nTEXTS.macbeth='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',cuts,'cuts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k],'|',c[k])
if __name__=='__main__':main()
