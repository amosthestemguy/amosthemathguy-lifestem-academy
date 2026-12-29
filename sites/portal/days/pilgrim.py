# Makes pilgrim.js, the text of The Pilgrim's Progress, Part One (1678), from the plain text at https://www.gutenberg.org/ebooks/131
# python3 pilgrim.py pg131.txt    The book is in the public domain. Bible references and side notes are left out.
import re,json,sys
t=open(sys.argv[1],encoding='utf-8-sig').read().replace('\r','')
t=t[t.index("The Author's Apology for his Book"):t.index('*** END OF THE PROJECT')]
WHO={'CHR':'Christian','Chr':'Christian','OBST':'Obstinate','PLI':'Pliable','HELP':'Help','WORLD':'Worldly Wiseman','EVAN':'Evangelist','GOOD-WILL':'Good-will','INTER':'Interpreter','MAN':'Man','FORM. and HYP':'Formalist and Hypocrisy','POR':'Porter','PIETY':'Piety','PRUD':'Prudence','CHAR':'Charity','APOL':'Apollyon','MEN':'Men','FAITH':'Faithful','TALK':'Talkative','JUDGE':'Judge','ENVY':'Envy','SUPER':'Superstition','PICK':'Pickthank','BY-ENDS':'By-ends','MONEY-LOVE':'Money-love','SAVE-ALL':'Save-all','HOLD-THE-WORLD':'Hold-the-world','HOPE':'Hopeful','Hope':'Hopeful','DEMAS':'Demas','SHEP':'Shepherds','IGNOR':'Ignorance','ATHEIST':'Atheist'}
SIDE="""Christian's thoughts of his native country|Christian's choice|Christian's golden hours|Christian's love to his wife and children|Christian's fears of perishing might be read in his very countenance|Christian's good conversation before his wife and children|Christian's bedchamber|Christian's resolution at the approach of Apollyon|Apollyon's flattery|Christian's victory over Apollyon|Christian's fall makes Faithful and he go lovingly together|Faithful's answer to Discontent|Talkative's dislike of bad discourse|Talkative's fine discourse|Talkative's false discovery of a work of grace|Faithful's plain dealing with Talkative|Faithful's answer for himself|Pickthank's testimony|Faithful's defence of himself|By-ends' character of the pilgrims|Christian's repentance for leading of his brother out of the way|A key in Christian's bosom, called Promise, opens any lock in Doubting Castle|Leviathan's sturdiness|Hopeful's life before conversion|Hopeful's gracious answer|Ignorance's hope, and the ground of it|Christian's conflict at the hour of death""".split('|')
seen=set();S={};n=None;glue=False
def clean(x):
    x=re.sub(r'\s*\[[^\]]*\d[^\]]*\]','',x);x=re.sub(r"\s*\{conge'\}|\{footnote[^}]*\}",'',x)
    x=re.sub(r"\s+",' ',x).strip();x=re.sub(r' ([,.;:!?])',r'\1',x)
    x=x.replace('--','—').replace("''","'")
    x=re.sub(r'(^|[\s(\[—“])"',r'\1“',x).replace('"','”');x=re.sub(r"(^|[\s(\[—“])'(?!(?:tis|twas|Tis|twill|Twas|Cause|twere)\b)",r'\1‘',x).replace("'",'’');return x
for p in re.split(r'\n\s*\n',t):
    for q in re.split(r'(?=\{\d+\})',p):
        m=re.match(r'\s*\{(\d+)\}\s?',q);start=False
        if m:n=int(m[1]);q=q[m.end():];S.setdefault(n,[])
        if n is None or not q.strip():continue
        flat=clean(q);plain=re.sub(r'\s+',' ',re.sub(r'\[[^\]]*\d[^\]]*\]','',q)).strip()
        if plain in SIDE:seen.add(plain);glue=plain in("Christian's choice","Christian's victory over Apollyon");continue
        if plain.startswith('*') or n==9 and plain in("THE PILGRIM'S PROGRESS","In the Similitude of a Dream","JOHN BUNYAN.","From This World To That Which Is To Come") or plain in('PART ONE','Part One'):continue
        ls=[l for l in q.split('\n') if l.strip()]
        if len(ls)>1 and all(len(l)<62 for l in ls) and sum(l.startswith(' ') for l in ls)>=len(ls)-1 or n<10 or n==404 and flat!='The Conclusion.':
            S[n].append([1,'\n'.join(clean(l).rstrip('*') for l in ls)]);continue
        if n==404:continue
        w=re.match(r'(FORM\. and HYP|[A-Z][A-Z-]+|Chr|Hope)\.\s+',flat)
        if glue:S[n][-1][1]+=' '+flat;glue=False
        elif w and w[1] in WHO:S[n].append([0,flat[w.end():],WHO[w[1]]])
        else:S[n].append([0,flat])
assert seen==set(SIDE),set(SIDE)-seen
open('pilgrim.js','w').write('// The Pilgrim’s Progress, Part One, by John Bunyan (1678). Public domain. Made by days/pilgrim.py\nTEXTS.pp='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(S),'sections',sum(len(x[1].split()) for v in S.values() for x in v),'words',sum(x[0] for v in S.values() for x in v),'verses')
