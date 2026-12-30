# Makes scripture.js, chosen parts of the King James Bible, from the plain text of https://www.gutenberg.org/ebooks/10
# python3 scripture.py 10.txt    The translation is in the public domain in the United States. This is a selection for readers of 14 and 15.
# The words are the words of the source. Poems are set out in lines here (the source prints them like prose); no word is changed.
# " . . . " marks a cut inside a verse. A line with only ". . ." marks verses left out. "Our bridge" lines are ours, not Scripture, and say so.
import re,json,sys
BOOKS='Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth 1~Samuel 2~Samuel 1~Kings 2~Kings 1~Chronicles 2~Chronicles Ezra Nehemiah Esther Job Psalm Proverbs Ecclesiastes Song Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi Matthew Mark Luke John'.replace('~','_').split()
# "= title" starts a part. "p Genesis 1:1-2:3" is prose, "v Psalm 1" is a poem. After ||, "a ~ b" is cut out, from words a to words b. "+ text" is our bridge.
CUT='''= Three short psalms
v Psalm 1:1-6
v Psalm 8:1-9
v Psalm 23:1-6
= Gates, hills and thanks
v Psalm 24:1-10
v Psalm 121:1-8
v Psalm 100:1-5
= A song for the whole world
v Psalm 104:1-35
= Thou hast searched me
v Psalm 139:1-18
v Psalm 139:23-24
= Why hast thou forsaken me?
v Psalm 13:1-6
v Psalm 22:1-31
= Deep calleth unto deep
v Psalm 42:1-11
v Psalm 43:1-5
v Psalm 51:1-17
v Psalm 130:1-8
= Proverbs and a brave woman
v Proverbs 10:1-14
v Proverbs 26:17-22
v Proverbs 31:10-31
= Time under the sun
v Ecclesiastes 1:1-11
v Ecclesiastes 3:1-14
v Ecclesiastes 12:1-14
v Psalm 90:1-17
= Seven days
p Genesis 1:1-2:3
= The garden
p Genesis 2:4-9
p Genesis 2:15-25
p Genesis 3:1-24
= A promise to an old man
p Genesis 12:1-9
p Genesis 15:1-6
p Genesis 18:1-15 || ; and it ceased ~ of women || shall I have pleasure, ~ old also
p Genesis 21:1-7
= The mountain
p Genesis 22:1-19
= The coat and the pit
p Genesis 37:1-36
= The prison
p Genesis 39:1-6
+ The wife of Potiphar wants Joseph to sin with her, day after day. He refuses: he will not betray his master or sin against God. At last she lies about him to her husband.
p Genesis 39:19-23
p Genesis 40:1-23
= The king's dreams
p Genesis 41:1-16
+ Pharaoh tells both dreams to Joseph.
p Genesis 41:25-46
= Ten brothers bow down
+ Seven good years pass. Joseph stores grain like the sand of the sea. Then the hunger comes, to Egypt and to every land.
p Genesis 42:1-24
= I am Joseph
+ Joseph keeps Simeon in prison until the brothers bring Benjamin, the youngest. When all eleven are there, Joseph gives them a feast. Then he has his silver cup hidden in Benjamin's sack, and sends his steward after them. The cup is found.
p Genesis 44:14-34
p Genesis 45:1-15
+ The whole family comes to Egypt. Seventeen years later Jacob dies there, and his sons bury him in Canaan.
p Genesis 50:15-21
= The child in the river
p Exodus 1:8-22
p Exodus 2:1-25
= The bush that burned
p Exodus 3:1-15
p Exodus 4:1-17
= Let my people go
p Exodus 5:1-9
p Exodus 5:22-6:1
+ The first plagues come: the river turns to blood, and then frogs, lice, flies, sickness among the cattle, and sores. Each time the king of Egypt promises or refuses, and each time his heart is hard again.
p Exodus 9:13-35
p Exodus 10:21-29
= The night of the lamb
p Exodus 11:4-10
p Exodus 12:21-42
= The sea: the story
p Exodus 13:17-14:31
= The sea: the song
v Exodus 15:1-18
p Exodus 15:19-21
= Bread and thunder
p Exodus 16:1-5
p Exodus 16:13-18
p Exodus 19:1-9
p Exodus 19:16-20
p Exodus 20:1-21
= The calf of gold
p Exodus 32:1-24
+ Moses calls to him everyone who is on the LORD's side, and the men of Levi come. At his order, given in God's name, they go through the camp with swords. About three thousand men die that day.
p Exodus 32:30-34
p Exodus 34:4-9
= The boy who heard, and the people who would not
p 1_Samuel 3:1-20
p 1_Samuel 8:4-22
= The king who kept the best
+ God chooses Saul, a tall and modest young man, and Samuel anoints him. Some years later Samuel brings him an order. God is judging Amalek, a nation that had attacked Israel on the road from Egypt. It is a terrible order: Saul must destroy the whole people, young and old, and their animals, and keep nothing. He spares King Agag and the best of the animals.
p 1_Samuel 15:10-26
p 1_Samuel 16:1-13
= The king who envied
+ David kills the giant Goliath with a stone from his sling. The whole army sees it.
p 1_Samuel 18:1-16
= The cave
+ Saul tries again and again to kill David. David runs to the wild hills with a few hundred men.
p 1_Samuel 24:1-22
= How are the mighty fallen
+ Saul and three of his sons, Jonathan among them, die in a battle against the Philistines on Mount Gilboa. David hears the news.
p 2_Samuel 1:11-12
p 2_Samuel 1:17-18
v 2_Samuel 1:19-27
= Thou art the man
+ David is king over all Israel. One spring he stays at home while his army fights. He takes Bathsheba, the wife of Uriah, one of his bravest soldiers. Then he hides his sin: he orders Uriah to be put where the fighting is worst and left there. Uriah dies.
p 2_Samuel 12:1-10
p 2_Samuel 12:13-14
+ Trouble grows in David's own house. One of his sons does a great wrong to his half sister, and her brother Absalom kills him for it. Absalom runs away for three years. David lets him come home, but for two more years will not see his face.
p 2_Samuel 15:1-14
p 2_Samuel 15:23-26
p 2_Samuel 15:30
= O my son Absalom
+ Absalom takes Jerusalem and then leads an army out against his father.
p 2_Samuel 18:1-14 || And he took three darts ~ midst of the oak.
+ Joab and his men kill Absalom.
p 2_Samuel 18:16-17
p 2_Samuel 18:19-19:8 || , and the lives of thy wives, ~ thy concubines
= A wise and understanding heart
p 1_Kings 3:5-14
= A widow, a raven and a child
+ After Solomon the kingdom breaks in two. In the north, King Ahab and his wife Jezebel lead the people to worship Baal, a storm god of Canaan.
p 1_Kings 17:1-24
= Fire, and a still small voice
p 1_Kings 18:17-39 || , and cut themselves ~ upon them
+ At Elijah's order the prophets of Baal are put to death. That day the rain comes back.
p 1_Kings 19:1-18
= A perfect and upright man
p Job 1:1-22
p Job 2:1-13
= Let the day perish
p Job 3:1-2
v Job 3:3-26
= Eliphaz: who ever perished, being innocent?
v Job 4:1-21
v Job 5:6-11
v Job 5:17-27
= Job: what is my strength?
v Job 6:1-30
v Job 7:1-14
v Job 7:16-21
= Bildad: ask the old
v Job 8:1-22
= Job: how should man be just with God?
v Job 9:1-35
v Job 10:1-22
= Zophar: less than you deserve
v Job 11:1-20
= Job: ye are all physicians of no value
v Job 12:1-10
v Job 13:1-24
= If a man die
v Job 14:1-22
= Miserable comforters
v Job 16:1-22
= I know that my redeemer liveth
v Job 19:1-29
v Job 23:1-12
= Where shall wisdom be found?
v Job 28:1-28
= Then and now
v Job 29:1-25
v Job 30:16-31
= Job signs his name
v Job 31:1-8
v Job 31:13-40
= A young man and a storm
p Job 32:1-5
v Job 32:6-10
v Job 33:8-14
v Job 33:29-33
v Job 36:22-33
v Job 37:1-24
= Out of the whirlwind
v Job 38:1-41
= The wild things
v Job 39:1-30
= Behemoth and leviathan
v Job 40:1-16
v Job 40:18-24
v Job 41:1-34
= Now mine eye seeth thee
v Job 42:1-6
p Job 42:7-17
= Until I went into the sanctuary
v Psalm 73:1-28
= Hear, O heavens
v Isaiah 1:1-20
v Isaiah 2:1-5
v Isaiah 5:1-7
= Here am I; send me
p Isaiah 6:1-8
v Isaiah 6:9-13
= Unto us a child is born
v Isaiah 9:1-7
v Isaiah 11:1-10
v Isaiah 12:1-6
= The desert shall blossom
v Isaiah 25:1-9
v Isaiah 35:1-10
= Comfort ye my people
v Isaiah 40:1-31
= Fear not
v Isaiah 42:1-9
v Isaiah 43:1-7
= A man of sorrows
v Isaiah 52:13-53:12
= Ho, every one that thirsteth
v Isaiah 55:1-13
v Isaiah 61:1-3
p Luke 4:16-21
= Two more voices in the dark
v Psalm 88:1-18
v Lamentations 3:1-33
'''
def load(f):
    T=open(f,encoding='utf-8').read().replace('\r','');T=T[T.index('1:1 In the beginning'):];V={};i=-1
    for c,v,t in re.findall(r'(?<!\d)(\d+):(\d+)\s(.*?)(?=\s\d+:\d+\s|\Z)',T,re.S):
        c,v=int(c),int(v)
        if (c,v)==(1,1):i+=1
        if i<len(BOOKS):V[BOOKS[i],c,v]=re.sub(r'\s+',' ',re.split(r'\n\n\n',t)[0]).strip()
    return V
def lines(t):                                             # one line for each member of the poem: after : and ; and ? and !, and long lines again at a comma
    o=[]
    for s in re.split(r'(?<=[:;?!.]) ',t):
        while len(s.split())>11:
            w=s.split();c=[k+1 for k in range(2,len(w)-3) if w[k][-1]==',']
            if not c:break
            k=min(c,key=lambda k:(abs(k-len(w)/2)+(0 if w[k] in('nor','and','or','that','which','when','whose','who','for','whom','as','neither','even','but','if','lest','nor') else 3),k))
            o.append(' '.join(w[:k]));s=' '.join(w[k:])
        o.append(s)
    r=[]
    for s in o:                                           # a very short piece stays with its neighbor
        if r and (len(s.split())<3 or len(r[-1].split())<3) and len((r[-1]+' '+s).split())<=12:r[-1]+=' '+s
        else:r.append(s)
    return r
def main():
    V=load(sys.argv[1]);K=list(V);S={};N=[];n=0;last=None
    for l in CUT.split('\n'):
        if not l:continue
        if l[0]=='=':n+=1;S[n]=[];N.append(l[2:]);last=None;continue
        if l[0]=='+':S[n].append([0,l[2:].replace("'",'’'),'Our bridge']);last=None;continue
        r,*cuts=re.split(r' \|\| ?',l[2:]);b,x=r.split(' ');m=re.fullmatch(r'(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?',x);c,a,c2,z=m.groups();c=int(c)
        i,j=K.index((b,c,int(a))),K.index((b,int(c2 or c),int(z or a)));name=b.replace('_',' ')
        if last and last[0]==b and i>last[1]+1 and (b!='Psalm' or K[last[1]][1]==c):S[n].append([0,'. . .'])
        assert not last or last[0]!=b or i>last[1] or b=='Psalm',l
        last=(b,j);cur=[];who=None
        def put():
            nonlocal cur,who
            if cur:S[n].append([int(l[0]=='v'),('\n' if l[0]=='v' else ' ').join(cur)]+([who] if who else []))
            cur=[];who=None
        for q in range(i,j+1):
            _,ch,ve=K[q];t=V[K[q]]
            for u in filter(None,cuts):
                x,_,y=u.partition(' ~ ')
                if x in t:e=t.index(y,t.index(x))+len(y);t=t[:t.index(x)].rstrip()+' . . . '+t[e:].lstrip();t=re.sub(r' \. \. \. ([,;:?])',r' . . .\1',t);t=re.sub(r' \. \. \. \.$',' . . .',t);cuts[cuts.index(u)]=''
            if q==i or ve==1 or sum(len(y.split()) for y in cur)>(70 if l[0]=='p' else 1e9) or l[0]=='v' and len(cur)>4:put()
            if q==i or ve==1:who=f'{name} {ch}'
            t=f'{ve} {t}'.strip();cur+=lines(t) if l[0]=='v' else [t]
        put();assert not any(cuts),(l,cuts)
    W=lambda x:re.findall(r"[\w’']+",re.sub(r'(?m)^\d+ | \d+ ',' ',' '+x));raw=' '.join(re.findall(r"[\w’']+",' '.join(V.values())))
    for k,v in S.items():                                 # check: every piece between two cuts is in the source, word for word
        for x in v:
            if x[2:]==['Our bridge']:continue
            for y in x[1].split('. . .'):assert ' '.join(W(y)) in raw,(k,y[:90])
    open('scripture.js','w',encoding='utf-8').write('// Chosen parts of the King James Bible. Public domain. Made by days/scripture.py\nTEXTS.scripture='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v) for k,v in S.items()};print(len(S),'parts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k-1].replace("'",'’'),'|',c[k])
if __name__=='__main__':main()
