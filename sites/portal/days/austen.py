# Makes austen.js, long chosen parts of Pride and Prejudice by Jane Austen (1775-1817), first printed in 1813, for readers of 17 and 18.
# python3 austen.py <folder with 1342.txt>
#   1342 Pride and Prejudice, Project Gutenberg: the edition of George Allen, London, 1894, in the public domain. Only Austen's own text is used.
# Taken out without a mark: the preface by George Saintsbury, the pictures and captions of Hugh Thomson, the chapter headings, the marks for italics, and the printer's lines.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. Very long paragraphs are divided, and paragraphs broken by a picture are joined. No word of Austen's is added or changed, but two printer's slips are mended from another edition, Gutenberg 42671: "a man often times his consequence" is "a man of ten times his consequence" (chapter 18), and "useless or blameless distrust" is "useless or blameable distrust" (chapter 36).
# A piece with the label "Our summary" is our own writing. It tells what happens in the chapters that are left out.
# Cut for length, mostly. Left out on purpose: the card games with stakes, "making love" in its old sense of courting, the gossip on Wickham's other affairs, and Mr. Collins's remark that Lydia's death would have been a blessing; and one oath, "Good God!".
# Order: parts 1 to 41 tell the story in order. Parts 42 to 47 are six scenes kept back for weeks 5, 6 and 7.
import re,json,sys,os
# "= chapter: title" starts a part. "3 1 6-16" means chapter 3, paragraphs 1 and 6 to 16. "x ~ y" cuts from the words x to the words y, both cut, in the chapter just named. "^ x" starts a new paragraph at the words x. "> " is our summary.
CUT='''= Chapter 1: a rich stranger
1 1-34
= Chapter 3: the first ball
> Mr. Bennet does visit Mr. Bingley, and he teases his family by keeping it a secret as long as he can. Soon there is a public dance, called an assembly, in the little town of Meryton. Mr. Bingley comes with his two sisters, the husband of the elder one, Mr. Hurst, and a friend.
3 6-16
Mary had heard ~ care for at a ball.
> Mrs. Bennet tells her husband about every dance, and then about Mr. Darcy.
3 21
= Chapter 4: two sisters talk, and two friends compared
4 1-9 11-12 14
Mr. Bingley intended it likewise ~ generation to purchase.
= Chapter 5: is it pride?
> The next day the Bennets talk over the ball with their neighbors, the Lucases. Charlotte Lucas is about twenty-seven, and she is Elizabeth’s closest friend.
5 18-20
= Chapter 6: fine eyes
6 1-7 10-13 22
It was generally evident ~ suspicions of the impertinent.
> Elizabeth sings, and then Mary plays for a dance. Sir William Lucas, Charlotte’s cheerful father, tries to talk with Mr. Darcy. Then he sees Elizabeth coming toward them.
6 38-54
= Chapter 7: a horse, and rain
7 1 3 14-36 38-41 46
= Chapter 8: at Netherfield
> Jane has a bad cold. Elizabeth is asked to stay at Netherfield and nurse her. When she leaves the room after dinner, the ladies begin.
8 3-14 18-20
> That evening Mr. Bingley praises young ladies for being so “accomplished.”
8 43-55
= Chapter 13: Mr. Collins writes a letter
> After five days Jane is well, and the sisters go home. Mr. Darcy is glad, because he feels in danger of liking Elizabeth too much. Then Mr. Bennet tells his family to expect a guest.
13 7-10 15-17 20-22 25-29
= Chapter 15: a plan, and a stranger
15 1-5 8
= Chapter 16: Mr. Wickham’s story
> The next evening the young people meet at the house of Mrs. Philips, an aunt in Meryton. Mr. Wickham asks how long Mr. Darcy has been staying at Netherfield.
16 4 9-22 24 26-35 39-44 46-49 60
Society, I own, is ~ made it eligible.
There could be no conversation ~ recommended him to everybody.
; but there was not time for her ~ at Longbourn House.
= Chapter 18: the ball at Netherfield
> Jane thinks there may be some mistake on both sides. Elizabeth is sure there is none: she likes Mr. Wickham’s face too well. Mr. Bingley gives a ball. Elizabeth dresses with care for Mr. Wickham, but he has stayed away, and she blames Mr. Darcy for it.
18 8-22 24-43
> A clergyman’s blunder comes next: Mr. Collins walks up to Mr. Darcy and makes a long speech to him without being introduced. Then the company sits down to supper.
18 63-70 72
It was an animating subject ~ was no chance of it.
The expression of his face ~ steady gravity.
By many significant looks ~ began her song.
She looked at Jane ~ impenetrably grave.
= Chapter 19: the first proposal
> The next morning Mr. Collins asks Mrs. Bennet for a private talk with Elizabeth. The mother gladly takes Kitty away and orders Elizabeth to stay.
19 7-22
--between our pools at quadrille, while ~ footstool,--
= Chapter 20: what each parent says
20 7-24
= Chapter 22: Charlotte’s choice
> Then a letter comes from Miss Bingley. The whole party has left for London and will not return this winter. She hopes that her brother will marry Miss Darcy. Jane is hurt, but will not blame anyone. Meanwhile Charlotte Lucas has been very kind in listening to Mr. Collins.
22 2-5 14-20
Miss Lucas perceived him ~ awaited her there.
The younger girls formed ~ dying an old maid.
A promise of secrecy ~ his prosperous love.
= Chapter 23: whose house will it be?
23 16-25
= Chapter 24: Jane and Elizabeth judge their friends
> It is now certain that Mr. Bingley will stay in London all winter. Jane tries to forget him. Elizabeth is angry with him, and with Charlotte.
24 11-14 20-25 27-29
= Chapters 26 and 27: advice from an aunt
> Mr. and Mrs. Gardiner come for Christmas. He is Mrs. Bennet’s brother, a sensible man of business, and his wife is a favorite with her nieces. She sees that Elizabeth likes Mr. Wickham, and she speaks to her alone.
26 2 7
> Jane goes back to London with the Gardiners. She writes to Elizabeth about Miss Bingley.
26 26
I do not at all comprehend ~ deceived again.
I need not explain ~ natural and amiable.
Let me hear from you ~ very comfortable there.
> Mr. Wickham now turns to a Miss King, who has just inherited ten thousand pounds. In March Elizabeth sets out to visit Charlotte, and she stops in London on the way.
27 7-9 19-20
= Chapters 28 and 29: Hunsford and Rosings
> Sir William Lucas and his daughter Maria travel with her. Mr. Collins shows them his house, which is called a parsonage because the church gives it to its pastor.
28 4
After sitting long enough ~ as much as possible.
> Lady Catherine de Bourgh, the patron of Mr. Collins and the aunt of Mr. Darcy, invites them to dinner at Rosings, her great house. She has one child, a pale and silent daughter, and she means her to marry Mr. Darcy.
29 11 15-16 26-38
In the intervals of her discourse ~ observed to Mrs. Collins, was a very genteel, pretty kind of girl.
I am always glad to get ~ given me a treasure.’
= Chapter 31: at the piano
> At Easter Mr. Darcy comes to stay with his aunt. With him is his cousin, Colonel Fitzwilliam, a pleasant man who enjoys talking to Elizabeth. One evening she plays the piano for him.
31 12-26
= Chapter 33: news from a cousin
> In the next weeks Mr. Darcy often calls at the parsonage, and says little. Three times Elizabeth meets him on her favorite walk. She cannot think why. Charlotte begins to guess. One day Elizabeth walks with Colonel Fitzwilliam.
33 23-40
It was not to be supposed that any other people ~ boundless influence.
When she thought of her mother ~ want of sense;
= Chapter 34: the second proposal
> That evening the others go to Rosings to drink tea. Elizabeth has a headache and stays behind, alone.
34 1 3-31
It was some consolation ~ that affection could do.
= Chapter 35: Mr. Darcy’s letter, part one
> The next morning Elizabeth goes for a walk. Mr. Darcy is waiting there. He puts a letter into her hand and leaves.
35 4-5
^ I had not been long in Hertfordshire
^ My objections to the marriage
^ He left Netherfield for London
But from the severity ~ would be absurd.
But I shall not scruple ~ in reason.
causes which, though still ~ immediately before me.
! With respect to that other
= Chapter 35: Mr. Darcy’s letter, part two
35 5
@ With respect to that other
^ My excellent father died
^ For about three years I heard
^ I must now mention
^ This, madam, is a faithful
Here again I shall ~ another motive.
How he lived, I know not.
If your abhorrence of ~ course of the morning.
= Chapter 36: “I never knew myself”
36 1-9 11-12
Her feelings as she read ~ would not conceal.
Again she read on.
After pausing on this point ~ cousin’s corroboration.
= Chapter 40: Jane hears the story
> Elizabeth goes home in May. She tells Jane about the proposal, and about Mr. Wickham. She keeps back the part about Mr. Bingley, so as not to hurt her.
40 9-15 17-24
= Chapter 41: a daughter’s warning
> The regiment is to leave Meryton for a camp near Brighton, a lively town by the sea. Lydia and Kitty are in despair.
41 11 14-22
She saw herself the object ~ at present unknown.
= Chapter 43: Pemberley
> In July the Gardiners take Elizabeth on a journey to Derbyshire. They stay in the little town of Lambton. Her aunt once lived near there, and she wants to see Pemberley, a great house which is open to visitors. Elizabeth agrees only when she has heard that Mr. Darcy is away.
43 3 5-9 24-38 40-42 47-48
They gradually ascended ~ abruptness wound.
= Chapters 43 and 44: the owner comes home
43 50-54 58-60 63-64
Had his first appearance ~ told it.
Had they been only ten ~ his carriage.
> Mr. Darcy brings his sister to the inn. She is a tall girl of sixteen, shy and gentle, and not proud at all. Mr. Bingley comes too, and asks after Jane. Everyone can see what Mr. Darcy feels.
44 16
The respect created ~ had produced.
He who, she had been persuaded, ~ could not be exactly defined.
= Chapter 46: Jane’s two letters
> A few mornings later two letters from Jane arrive together at the inn. The first begins with everyday news. Then, a day later, Jane has written more.
46 3-5
Our poor mother ~ yesterday morning at eight.
My dear Lizzy, they must ~ of their intention.
He did trace them easily ~ pass through.
I am sincerely grieved ~ blame on them.
Many circumstances might ~ Impossible!
I am truly glad ~ I rely upon his goodness.
= Chapter 46: Mr. Darcy at the inn
46 6-26
Good God!
= Chapter 47: the house at Longbourn
> Elizabeth and the Gardiners drive home as fast as they can. No news has come. Mr. Bennet is searching in London. Mrs. Bennet lies upstairs and blames everyone but herself.
47 35 
> Jane shows Elizabeth the letter that Lydia left behind for the colonel’s wife.
47 63 66
= Chapter 48: a father comes home
> Mr. Gardiner joins the search. It comes out that Mr. Wickham owes money everywhere. Days pass without news, and Mr. Bennet returns.
48 21-24 29 32-35
= Chapter 49: news of a marriage
> Two days later a letter comes from Mr. Gardiner.
49 16-20 29-42 48-49
I shall send this ~ deceived in that respect; and
If, as I conclude ~ soon as you can, and be careful to write explicitly.
= Chapter 51: Lydia comes home
> Mr. Bennet at first refuses to receive the pair. Jane and Elizabeth beg him to do it for Lydia’s sake, and he gives way.
51 3-12 14 28 30-32
And there was my aunt ~ in his blue coat.
= Chapter 52: a letter from Mrs. Gardiner
> Elizabeth writes at once to her aunt and asks what Mr. Darcy had to do with the wedding.
52 4 7
I must confess myself ~ I must be more explicit.
It was all over before ~ to have been.
If he _had another_ ~ to follow us.
She then took a large house ~ letting lodgings.
But it was two or three ~ taken up their abode with her.
His understanding and opinions ~ may teach him.
They met several times ~ more than either the gentleman or lady concerned in it deserved.
But at last your uncle ~ praise where it was due.
But, Lizzy, this must ~ the young people.
^ His debts are to be paid
When all this was resolved on ~ receive the last finish.
It is a relation which ~ patience with her.
Mr. Darcy was punctual ~ Wednesday or Thursday.
I thought him very sly ~ this half hour.
The vague and unsettled ~ to be true!
Her heart did whisper ~ materially concerned.
= Chapter 55: Mr. Bingley again
> In September Mr. Bingley comes back to Netherfield. Mr. Darcy comes with him, then goes to London. He is silent at the Bennets’ house, and Elizabeth does not know what to think. Mrs. Bennet is rude to him, for she knows nothing of what he has done. Mr. Bingley calls again and again.
55 22-24 29 34-40
Then addressing her daughter, ~ that ever was seen!”
= Chapter 56: Lady Catherine calls
> About a week later a carriage with four horses stops at the door. Lady Catherine walks in, finds fault with the house, and asks Elizabeth to walk with her in the garden.
56 23-28 34-41 43-46 48-55 57-58 60-61 66-70 72
And I certainly _never_ shall give it.
They are descended, ~ though untitled, families.
While in their cradles ~ destined for his cousin?
Supposing him to be ~ importuned no further on the subject.
= Chapter 58: the third proposal
> Elizabeth fears that Lady Catherine will turn Mr. Darcy against her. But a few days later he comes to Longbourn again with Mr. Bingley. They all go for a walk, and Kitty stops at a friend’s house.
58 2-14 17-28
They walked on without ~ any other objects.
> They speak of Jane and Mr. Bingley. Elizabeth guesses that Mr. Darcy had given his friend permission.
58 40
= Chapter 59: telling the family
> That night Elizabeth tells Jane.
59 4-7 9-16
> The next evening Mr. Darcy asks Mr. Bennet for his consent. Then her father sends for Elizabeth.
59 29-40
= Chapter 60: how it began
60 1-6 13-16
= Chapter 61: what became of them all
61 1-6 8 10 12-14
= Chapter 14: a talent for compliments
> This scene comes from Mr. Collins’s first visit to Longbourn, in volume 1. He has just been speaking of his patron, Lady Catherine.
14 1-3 7 9-12
, and had sent for him only ~ chose with discretion; and
= Chapter 41: the last talk with Mr. Wickham
> This scene comes from the spring, on the last evening before the regiment leaves for Brighton. Elizabeth has read Mr. Darcy’s letter, and Mr. Wickham does not know it.
41 26-36 38-39
= Chapter 57: a letter that is funny and is not
> This scene comes between the visit of Lady Catherine and the third proposal. Mr. Bennet knows nothing about what Mr. Darcy did for Lydia, or about Elizabeth’s feelings.
57 10-21
, and am only concerned ~ so generally known.
= Chapter 50: what Mr. Bennet did not save
> This passage comes just after the news that Lydia will be married.
50 1 3-5
= Chapter 42: the marriage of Mr. and Mrs. Bennet
> This passage comes in the summer when Lydia has gone to Brighton.
42 1-2
= Chapter 11: can a man be without faults?
> This scene comes from the days when Jane lies ill at Netherfield. Miss Bingley is walking up and down the room to make Mr. Darcy look at her. She asks Elizabeth to walk with her. Then he does look up, but he will not join them. He says that he can think of only two reasons for their walk, and they ask what he means.
11 15-32'''
raw=open(os.path.join(sys.argv[1],'1342.txt'),encoding='utf-8-sig').read().replace('\r','')
def nopics(t):
    out='';i=0
    while 1:
        j=t.find('[Illustration',i)
        if j<0:return out+t[i:]
        out+=t[i:j]+'\n\n';d=0;k=j
        while 1:
            d+=(t[k]=='[')-(t[k]==']');k+=1
            if not d:break
        i=k
def chapters():
    t=nopics(raw[:raw.index('*** END')]);t=t[t.index('It is a truth universally'):]
    t=re.sub(r'/\*(?: NIND| RIGHT)?|\*/','',t);t=t[:t.index('CHISWICK PRESS')]
    out={}
    for n,c in enumerate(re.split(r'\n\s*(?:CHAPTER|Chapter) [IVXLC]+\.?\s*\n',t),1):
        P=[re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n\s*\n',c)];out[n]=['']+[p for p in P if p]
    return out
def tidy(x):
    x=x.replace('_','').replace('----','——').replace('--','—');x=re.sub(r'[ \0]*\0[ \0]*',' . . . ',x)
    x=x.replace('a man often times his consequence','a man of ten times his consequence').replace('useless or blameless distrust','useless or blameable distrust')
    return re.sub(r'  +',' ',x).strip()
def norm(x):return re.sub(r'[^a-zà-ÿ]+',' ',x.lower()).strip()
def main():
    C=chapters();assert len(C)==61,len(C)
    S={};N={};B={};k=0;cuts=0;cur=None
    for l in CUT.split('\n'):
        l=l.rstrip()
        if l[:2]=='= ':k+=1;N[k]=l[2:];B[k]=[];continue
        b=B[k]
        if l[:2]=='> ':b.append(['s',l[2:]]);cur=None;continue
        m=re.fullmatch(r'(\d+)((?: \d+(?:-\d+)?)+)',l)
        if m:
            c=int(m[1]);last=None;cur=len(b)
            for r in m[2].split():
                x,_,y=r.partition('-')
                for i in range(int(x),int(y or x)+1):
                    if last and i!=last+1:b.append(['g'])
                    p=C[c][i]
                    if last==i-1 and b and b[-1][0]=='p' and (p[0].islower()):b[-1][1]+=' '+p       # a paragraph broken by a picture
                    else:b.append(['p',p])
                    last=i
            continue
        ps=[z for z in b[cur:] if z[0]=='p']
        def find(w):
            for z in ps:
                if w in z[1]:return z
            raise SystemExit(f'not found in {N[k]}: {w}')
        if l[:2] in('^ ','! ','@ '):
            w=l[2:];z=find(w);i=z[1].index(w)
            if l[0]=='!':z[1]=z[1][:i].rstrip(' -');cuts+=0
            elif l[0]=='@':z[1]=z[1][i:]
            else:
                q=['p',z[1][i:]];z[1]=z[1][:i].rstrip();b.insert([id(o) for o in b].index(id(z))+1,q)
            continue
        x,_,y=l.partition(' ~ ');z=find(x);i=z[1].index(x)
        if not y:j=i+len(x)
        else:
            assert y in z[1][i:],(N[k],'end of cut not found',y);j=z[1].index(y,i)+len(y)
        z[1]=z[1][:i]+' \0 '+z[1][j:];cuts+=1
    R=norm(' '.join(' '.join(p) for p in C.values()))
    for k,b in B.items():
        S[k]=[[0,'. . .'] if z[0]=='g' else [0,z[1].replace("'",'’'),'Our summary'] if z[0]=='s' else [0,tidy(z[1])] for z in b]
        for z in S[k]:
            if len(z)<3:
                for y in z[1].replace('of ten times','often times').replace('blameable distrust','blameless distrust').split('. . .'):assert norm(y) in R,(k,y[:90])
                m=re.search(r'\b(lottery|whist|quadrille|making love|makes love|seduction|damn\w*)\b|[_@"/*]',z[1]);m and print('LOOK',k,m[0],'|',z[1][:100])
    open('austen.js','w',encoding='utf-8').write('// Chosen parts of Pride and Prejudice by Jane Austen, 1813, in the public domain text of Project Gutenberg 1342. Pieces labeled "Our summary" are our own. Made by days/austen.py\nTEXTS.austen='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};s=sum(len(re.findall(r'\w+',x[1])) for v in S.values() for x in v if len(x)>2)
    print(len(S),'parts,',cuts,'cuts,',sum(c.values()),'words, of which summaries',s)
    for k in S:print('# part',k,N[k],'|',c[k])
if __name__=='__main__':main()
