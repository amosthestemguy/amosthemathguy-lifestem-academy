# Makes dream.js, the whole text of A Midsummer Night's Dream, from the web page version of https://www.gutenberg.org/ebooks/1514 (it shows which speeches are prose).
# python3 dream.py pg1514-images.html pg1514.txt    The play is in the public domain. Nothing is cut. The plain text is used to check that no word is lost.
import re,html,json,sys
t=open(sys.argv[1],encoding='utf-8').read().replace('\r','')
t=t[t.index('<p class="scenedesc">Enter <span class="charname">Theseus, Hippolyta,'):t.index('*** END OF')]
SPLIT=['Enter Theseus, Hippolyta, Philostrate and','How now, my love?','Enter Quince, Snug, Bottom','Enter a Fairy at one door','Well, go thy way.','Enter Titania with her Train','The Queen of Fairies still','Why do they run away?','Enter Oberon.@','Enter Lysander and Helena','Enter Hermia.','This is thy negligence','Lysander, Demetrius, Helena and Hermia still','Enter Theseus, Hippolyta, Egeus','Enter Quince, Flute','Enter Theseus, Hippolyta, Philostrate, Lords','Flourish of trumpets','Now is the mural down','The iron tongue of midnight']
WORK={'Bottom','Quince','Flute','Snout','Snug','Starveling','Snout, Snug','All'}
clean=lambda x:re.sub(r'[ \t\n]+',' ',html.unescape(re.sub(r'<(?!br)[^>]*>','',x)).replace('\xa0',' ')).strip().replace('or, ’I would','or, ‘I would')
S={};n=0;act='';raw=[];speeches=0
for tag,cl,c in re.findall(r'<(p|h2|h3)([^>]*)>(.*?)</\1>',t,re.S):
    if tag!='p':act+=clean(c);continue
    who=None
    if 'drama' in cl:
        seg=[clean(x) for x in re.split(r'<br\s*/?>',c)];seg=[x for x in seg if x]
        if re.fullmatch(r'[A-Z][A-Z ,’]+\.?',seg[0]):who=seg.pop(0).rstrip('.').title().replace('’S','’s');speeches+=1
        raw+=[who or '']+seg
    else:
        x=clean(re.sub(r'<br\s*/?>',' ',c));raw.append(x);seg=None
        x='['+x.strip('[]')+']'
    first=x.strip('[]') if seg is None else seg[0]
    if n<len(SPLIT) and first.startswith(SPLIT[n].rstrip('@')) and (SPLIT[n]!='Enter Oberon.@' or 'ACT III' in act and 'SCENE II.' in act.split('ACT III')[1]):
        n+=1;S[n]=[]
    if seg is None:S[n].append([0,x]);continue
    # In the source, prose runs on in long lines and verse is broken at the end of each line. One speech may hold both.
    out=[]
    for y in seg:
        v=0 if len(y)>78 else 1
        if out and out[-1][0]==v==1:out[-1][1]+='\n'+y
        else:out.append([v,y])
    if len(seg)==1 and out[0][0]:out[0][0]=2   # one short line: decided below
    if who:out[0].append(who)
    S[n]+=out
assert n==len(SPLIT),SPLIT[n]
for k,v in S.items():                        # a single short line follows the speaker's nearest longer speech
    for i,x in enumerate(v):
        if x[0]!=2:continue
        near=sorted((abs(i-j),y[0]) for j,y in enumerate(v) if y[0]<2 and len(y)>2 and len(x)>2 and y[2]==x[2])
        x[0]=0 if len(x)>2 and x[2] in WORK or k in(17,18) and (len(x)<3 or x[2] in('Theseus','Hippolyta','Demetrius','Lysander')) else near[0][1] if near else 1
for k in(3,7,15):                            # the workmen speak prose, even where the source breaks a short line
    for x in S[k]:
        if len(x)>2 and x[2] in WORK:x[0]=0
for x in S[8]:
    if x[-1]=='All':x[0]=1                   # these are fairies
W=lambda x:re.findall(r'\w+',x.lower().replace('_',' '))
p=open(sys.argv[2],encoding='utf-8-sig').read();p=p[p.index('Enter Theseus, Hippolyta, Philostrate and'):p.index('*** END OF')]
p=re.sub(r'(?m)^(ACT [IV]+|SCENE [IV]+\..*)\s*$','',p)
a=W(p);b=[w for v in S.values() for x in v for y in x[:0:-1] for w in W(y)]   # every word, in order, with the speakers' names
assert a==b,next((a[i-5:i+9],b[i-5:i+9]) for i in range(len(a)) if a[i:i+1]!=b[i:i+1])
want=len(re.findall(r'(?m)^[A-Z][A-Z ,’]+\.?\s*$',p));got=sum(len(x)>2 for v in S.values() for x in v)
assert want==got==speeches,(want,got,speeches)
if len(S[19][0])<3:S[19][0].append('Theseus')   # this part begins in the middle of a speech, after the dance
open('dream.js','w',encoding='utf-8').write('// A Midsummer Night’s Dream, by William Shakespeare (printed 1600). Public domain. Made by days/dream.py\nTEXTS.dream='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(S),'parts,',got,'speeches,',len(b),'words, no word lost')
for k,v in S.items():print(k,sum(len(x[1].split())+(len(x)>2) for x in v),'words, starts:',v[0][1][:60].replace('\n',' / '))
