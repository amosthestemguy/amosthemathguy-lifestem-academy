# Makes hamlet.js, nearly all of Hamlet by William Shakespeare, for readers of 16 and 17.
# python3 hamlet.py <folder with 1524.txt>
#   1524 Hamlet, Project Gutenberg (the PG Shakespeare Team): a modern-spelling text in the public domain in the United States. The oldest texts are the quartos of 1603 and 1604 and the First Folio of 1623 (Gutenberg 2265).
# Every cut inside a speech is marked " . . . ". A line with only ". . ." means that whole speeches are left out there. No word is added or changed. One printing slip in SLIPS (a colon before a full stop) is mended.
# Left out on purpose: all bawdy lines, above all those spoken to Ophelia, her Valentine songs, Laertes' and Polonius's coarse warnings to her, and the crude lines about the bed in Act 1, Scenes 2 and 5, and Act 3, Scenes 3 and 4; coarse words for women; the worst gore.
#   For the safety of readers: the dangerous place in Act 1, Scene 4; the method named in "To be, or not to be"; every word that tells how Ophelia died, and the jokes and arguments about it at the grave; the gallows joke there; Hamlet's last sentence before the match, on leaving life early; how Horatio means to follow Hamlet, and the taking away of the cup; "Let the bloat King" onward in Act 3, Scene 4, with its joke about a broken neck; words in the last scene that make death sound like happiness.
# Also left out: the talk of the boy actors in Act 2, Scene 2, a joke about London in 1600; the opening of the advice to the players in Act 3, Scene 2, which Grade 8 has read (eng8-4); part of Osric's fancy talk. The lessons say so.
import re,json,sys,os
SLIPS=[('together:.','together.')]
CUTS='''= 1.1 a cold night on the wall
= 1.2 a wedding too soon
O most wicked speed, to post ~ incestuous sheets!
= 1.3 advice for a journey
or your chaste treasure open ~ importunity.
Breathing like sanctified ~ bawds,
= 1.4 “Something is rotten”
tempt you toward ~ And there
The very place puts toys ~ hears it roar beneath.
= 1.5 what the Ghost says
But virtue, as it never ~ prey on garbage.
Let not the royal bed ~ damned incest.
= 2.1 a father who spies
drabbing. You may go so far. ~ Of general assault.
or perchance,|‘I saw him enter ~ or so forth.
= 2.2 two old friends are sent for || Enter King, Queen, ~ These tedious old fools.
For if the sun breed ~ carrion,—
Conception is a ~ may conceive.
= 2.2 “What a piece of work is man” || Enter Rosencrantz and Guildenstern. ~ hawk from a handsaw.
Then you live about her ~ she is a strumpet.
HAMLET.|Do they hold the same ~ Hercules and his load too.
= 2.2 the players come || Enter Polonius.||POLONIUS.|Well be ~ END
Pray God your voice, ~ within the ring.
Head to foot ~ coagulate gore,
Out, out, thou strumpet ~ Fortune!
He’s for a jig ~ or he sleeps.
About her lank ~ loins,
When she saw Pyrrhus ~ limbs,
like a whore, ~ like a whore,
And fall a-cursing ~ very drab,
= 3.1 “To be, or not to be”
Niggard of ~ our demands,
When he himself might his ~ With a bare bodkin?
Ay, truly; for the power ~ now the time gives|it proof.
Or if thou wilt needs ~ you make of them.
= 3.2 the play that catches a king || Enter Hamlet and ~ Lights, lights, lights.
Speak the speech, ~ use all gently;
Be not too tame ~ the modesty of nature;
HAMLET.|Lady, shall I lie ~ HAMLET.|Nothing.
HAMLET.|Ay, or any show ~ what it means.
You are naught, you are ~ naught:
HAMLET.|I could interpret ~ Still better, and worse.
So you mistake ~ husbands.—
= 3.2 “Call me what instrument you will” || [_Exeunt all but Hamlet and Horatio._] ~ END
Would not this, sir, ~ You might have rhymed.
= 3.3 a king tries to pray
Or in th’incestuous ~ his bed,
= 3.4 a son and his mother
Sense sure you have, ~ Could not so mope.
Rebellious hell, ~ reason panders will.
HAMLET.|Nay, but to live ~ nasty sty.
Let the bloat King ~ damn’d fingers,
No, in despite of ~ own neck down.
= 4.1 the queen’s report
= 4.2 two friends sent to ask
= 4.3 the king asks where
= 4.4 an army for a piece of ground
= 4.5 grief comes to the castle
Pray you, let’s have no words ~ An thou hadst not come to my bed.
That drop of blood ~ Of my true mother.
Go to thy ~ death-bed,
= 4.6 a letter from the sea
= 4.7 a plan made in anger
Your sister’s ~ Laertes.
LAERTES.|Drown’d! O, where? ~ Drown’d, drown’d.
Too much of water ~ And therefore
= 5.1 a grave and a skull
Is she to be buried ~ even Christian.
SECOND CLOWN.|The gallows-maker ~ To’t again, come.
as we have many pocky ~ the laying in,—
whoreson ~ whoreson
A whoreson, ~ mad
The corse they follow did ~ own life.
And but that great command ~ thrown on her.
Woul’t weep? ~ I’ll do’t.
Be buried quick ~ will I.
= 5.2 “The readiness is all” || Enter Hamlet and ~ what is’t to leave betimes?
and whor’d ~ my mother,
He did comply with his dug ~ suck’d it.
OSRIC.|Your lordship speaks most ~ he’s unfellowed.
Since no man has ~ to leave betimes?
= 5.2 “The rest is silence” || Enter King, Queen, ~ END
I am more an antique ~ yet some liquor left.
As th’art a man, ~ I’ll have’t.
Absent thee from ~ felicity awhile,'''
ROM=['','I','II','III','IV','V','VI','VII','VIII']
DIR=re.compile(r'^_?(Enter |Re-enter |Trumpets sound\. The|Danish march|The King rises)')
NAME=re.compile(r"^(?:[A-Z][A-Z]+(?: [A-Z]+)*(?: and [A-Z]+)?|Both|All|Danes)\.?$")
nice=lambda w:w.rstrip('.').title().replace(' And ',' and ')
def load(d):
    t=open(os.path.join(d,'1524.txt'),encoding='utf-8-sig').read().replace('\r','')
    for a,b in SLIPS:
        assert t.count(a)==1,a;t=t.replace(a,b)
    return t[t.rindex('\nACT I\n'):t.index('*** END')]
def scene(T,a,s):
    t=T[T.index(f'\nACT {ROM[a]}\n'):];n=f'\nACT {ROM[a+1]}\n';t=t[:t.index(n)] if n in t else t
    m=re.search(rf'\n ?SCENE {ROM[s]}\. ([^\n]*)\n',t);b=t[m.end():];e=re.search(r'\n ?SCENE ',b)
    return m[1],(b[:e.start()] if e else b).strip('\n')
def parse(where,b,last=None):
    out=[[0,'['+where+']']]
    for blk in re.split(r'\n\s*\n',b):
        L=[l for l in blk.split('\n') if l.strip()]
        if not L:continue
        if L[0]=='@@':out.append([0,'. . .']);continue
        one=re.sub(r'\s+',' ',' '.join(L)).strip()
        if DIR.match(L[0]) or re.fullmatch(r'\[_[^\]]*\]',one):          # a stage direction stands alone
            out.append([0,one if one[0]=='[' else '['+one+']']);continue
        who=last
        if NAME.match(L[0]):who=last=nice(L.pop(0))
        cur=[];song=[False]
        def flush():
            if cur:
                prose=not song[0] and (any(x[0].islower() for x in cur[1:]) or max(len(y) for x in cur for y in re.sub(r'\[.*?\]','',x).split(' . . . '))>61)
                out.append([0 if prose else 1,(' ' if prose else '\n').join(cur)]+([who] if who else []));cur.clear()
        for l in L:
            if re.fullmatch(r'\s*\[_[^\]]*\]\s*',l):flush();out.append([0,l.strip()]);continue
            if (l[:2]=='  ')!=song[0]:flush();song[0]=l[:2]=='  '       # songs, letters' names and the players' verse are set in
            cur.append(l.strip())
        flush()
    return out
def tidy(x):
    x=x.replace('_','');x=re.sub(r'(?: ?\. \. \. ?){2,}',' . . . ',x)
    x=re.sub(r' ?\n ?','\n',x);return re.sub(r'  +',' ',x).strip()
def main():
    T=load(sys.argv[1]);S={};N={};k=0;raw=re.sub(r'[^a-zæ]+',' ',T.replace('_','').lower());cuts=0
    for l in CUTS.split('\n'):
        if l[:2]=='= ':
            k+=1;l,_,piece=l.partition(' || ');n,t=l[2:].split(' ',1);a,s=map(int,n.split('.'));w,b=scene(T,a,s)
            if piece:
                x,y=[z.replace('|','\n') for z in piece.split(' ~ ')];assert x in b,('PART not found',x);i=b.index(x)
                j=len(b) if y=='END' else b.index(y,i)+len(y);assert j>i;b=b[i:j]
            S[k]=[w,b];N[k]=f'Act {a}, Scene {s}: {t}';continue
        b=S[k][1];x,y=[z.replace('|','\n') for z in l.split(' ~ ')]
        assert x in b,('CUT not found',x);i=b.index(x)
        assert y in b[i:],('CUT end not found',y);j=b.index(y,i)+len(y);cuts+=1          # x and y may be the same word
        whole=bool(re.match(r'[A-Z ]+\.\n|\[_Sings',x))
        S[k][1]=b[:i].rstrip()+'\n\n@@\n\n'+b[j:].lstrip('\n') if whole else (b[:i]+' . . . '+b[j:]).replace('\n . . . ','\n. . . ')
    for k,(w,b) in S.items():
        S[k]=[[*x[:1],tidy(x[1]),*x[2:]] for x in parse(w,b)]
        S[k]=[x for i,x in enumerate(S[k]) if x[1] and not(x[1]=='. . .' and i and S[k][i-1][1]=='. . .')]
    for k,v in S.items():           # check: every piece between two marks is in the book, word for word
        for x in v:
            for y in x[1].split('. . .'):assert re.sub(r'[^a-zæ]+',' ',y.lower()).strip() in raw,(k,y[:90])
            m=re.search(r'\b(\w*whor\w*|strumpet|drabs?|drabbing|bawds?|lust|sheets|incest\w*|tumbled|maidenhead|carrion|gore|pocky|bodkin|luxury|bed|lap|legs|cock|sty|naught|niggard|breasts?|bastard|cuckold|adulter\w*|slaughter|willow|Polacks?)\b|[_@"]',x[1],re.I)
            if m and '-v' in sys.argv:print('LOOK',k,m[0],'|',x[1][max(0,m.start()-60):m.end()+60].replace('\n',' / '))
    open('hamlet.js','w',encoding='utf-8').write('// Nearly all of Hamlet by William Shakespeare, in the public domain modern-spelling text of Project Gutenberg 1524. Made by days/hamlet.py\nTEXTS.hamlet='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
    c={k:sum(len(x[1].split()) for x in v if x[1]!='. . .') for k,v in S.items()};print(len(S),'parts,',cuts,'cuts,',sum(c.values()),'words')
    for k in S:print('# part',k,N[k],'|',c[k])
if __name__=='__main__':main()
