# Short reasons for the practice-set answers that had none. set | number in the set | the right choice | reason. Read by accuplacer_join.py.
import sys,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');sys.path.insert(0,'exams/accuplacer')
W=r'''math-a1|1|80|$720\div9=80$
math-a1|2|24|$48\times\frac23=32$, and $32\times\frac34=24$.
math-a1|4|0.042|$6\times7=42$, with 3 decimal places
math-a1|6|0.72|The others are 0.7, about 0.714 and 0.718.
math-a1|7|20|$2\times25\div5=10$, and $30-10=20$.
math-a1|9|8|$6\times\frac43=8$
math-a1|10|840|$24\times35=840$
math-a1|11|\$48.60|$60\times0.75=45$, and $45\times1.08=48.60$.
math-a1|12|$\frac{11}{24}$|$\frac{20}{24}-\frac{9}{24}=\frac{11}{24}$
math-a1|13|7.5\%|$60\div800=0.075$
math-a1|14|3|$\frac94\times\frac43=3$
math-a1|15|0.225|$9\div40=0.225$
math-a1|16|45|$18\div0.4=45$
math-a1|17|305,480|$295{,}480+10{,}000$
math-a1|18|28|$0.35\times80=28$
math-a1|19|6.26|$10.00-3.74=6.26$
math-a1|20|$\frac38,\ 0.4,\ \frac37$|0.375, 0.4 and about 0.429
math-a2|1|$\frac{9}{16}$|9 and 16 share no factor except 1.
math-a2|2|12|$36-8\times3=36-24=12$
math-a2|3|$2\frac{7}{12}$|$4\frac{15}{12}-2\frac{8}{12}=2\frac{7}{12}$
math-a2|5|65,000|The tens digit is 5, so 649 hundreds becomes 650 hundreds.
math-a2|6|0.006|$0.6\div100=0.006$
math-a2|7|6,650|$135{,}000-128{,}350=6{,}650$
math-a2|8|$-0.4$|It is between $-0.5$ and $-0.25$.
math-a2|9|$1\frac{3}{20}$ miles|$\frac{8}{20}+\frac{15}{20}=\frac{23}{20}$
math-a2|10|4|Multiply first: $0.4\times2.5=1$.
math-a2|11|1.2 m|$9.6\div8=1.2$
math-a2|12|2|$\frac72\times\frac47=2$
math-a2|13|\$73.60|$64\times1.15=73.60$
math-a2|14|$\frac23>0.65$|$\frac23=0.666\ldots$
math-a2|16|35\%|$14\div40=0.35$
math-a2|17|17.17|Line up the decimal points: $4.80+0.37+12.00$.
math-a2|19|301|$15\times301=4{,}515$
math-a2|20|$\frac{9}{200}$|$\frac{45}{1000}=\frac{9}{200}$
math-q1|1|$\frac23$|8 of the 12 balls are not white.
math-q1|2|24|$2(9)-3(-2)=18+6=24$
math-q1|3|$x=7$|$4x-8=x+13$, so $3x=21$.
math-q1|4|$5x-11$|$6x-15-x+4=5x-11$
math-q1|7|$1.2\times10^4$|$12\times10^3=1.2\times10^4$
math-q1|8|$C=60h+45$|60 for each hour, and 45 once
math-q1|9|30|$24^2+18^2=900=30^2$
math-q1|10|$2x-3y=9$|$y=\frac23x-3$ has the same slope.
math-q1|11|390 miles|$156\div6=26$, and $26\times15=390$.
math-q1|13|$x^3$|$x^{6+1-4}=x^3$
math-q1|15|5|$7-2=5$
math-q1|16|1.5|$90\div60=1.5$
math-q1|17|$25\pi$|$\pi r^2=\pi\times5^2$
math-q1|18|12.5|$\frac58\times20=12.5$
math-q1|19|0.4|Only the 30 people with a car count: $12\div30=0.4$.
math-q1|20|14|$-4+18=14$
math-q2|1|$-12^\circ$|$-3-9=-12$
math-q2|3|$3(2x+5)$|$3\times2x+3\times5=6x+15$
math-q2|4|$(2,5)$|Only the sign of $x$ changes.
math-q2|6|$\frac14$|$\frac12\times\frac12=\frac14$
math-q2|8|6|$18+11-5=24$, and $30-24=6$.
math-q2|10|10|$(600-250)\div35=10$
math-q2|11|300|$10\times6\times5=300$
math-q2|12|$6\sqrt2$|$\sqrt{36}\times\sqrt2=6\sqrt2$
math-q2|13|$\frac14$|$-4\times\frac14=-1$
math-q2|14|20|$28\div7=4$, and $5\times4=20$.
math-q2|15|$x=18$|$\frac x3=6$
math-q2|16|20|$72{,}000\div3{,}600=20$
math-q2|17|It gets 6|The slope is $-6$: 6 degrees less for each kilometer.
math-q2|18|$5p+4$|$3p+2(p+2)=5p+4$
math-q2|19|52.5 km|1 cm stands for 7.5 km, and $7\times7.5=52.5$.
math-q2|20|$\sqrt{20}$|20 is not a perfect square.
math-f1|1|0, 1 and 3|$x(x-1)(x-3)=0$
math-f1|2|$(-2,5)$|$x+2=x-(-2)$
math-f1|5|$2x(x-5)(x+5)$|$2x(x^2-25)$ is a difference of squares.
math-f1|7|at $x=-2$|$x^2-x-6=0$, so $(x-3)(x+2)=0$.
math-f1|8|$x=3\pm\sqrt5$|$x=\frac{6\pm\sqrt{20}}{2}$, and $\sqrt{20}=2\sqrt5$.
math-f1|9|$(3x+2)(2x-1)$|$6x^2-3x+4x-2=6x^2+x-2$
math-f1|10|$2x^2+6x$|$\frac12(4x)(x+3)=2x(x+3)$
math-f1|12|$(-4,-6)$|$x=-\frac82=-4$, and $16-32+10=-6$.
math-f1|13|$\frac{5\pi}{6}$|$150\times\frac{\pi}{180}=\frac{5\pi}{6}$
math-f1|15|21|$2(9)-(-3)=21$
math-f1|16|$(3,3.5)$|Add: $8x=24$, so $x=3$. Then $2y=7$.
math-f1|19|$\frac{12}{13}$|The adjacent side is $\sqrt{169-25}=12$.
math-f1|20|$y=-\frac13x+3$|The slope is $-\frac13$, and $-\frac13(6)+3=1$.
math-f2|1|$-2\le x<4$|Subtract 1: $-4\le2x<8$. Then divide by 2.
math-f2|2|$(x-8)(x+3)$|$-8\times3=-24$, and $-8+3=-5$.
math-f2|3|$-\frac{\sqrt3}{2}$|Quadrant III, reference angle $60^\circ$
math-f2|4|22.5|$15\div6=2.5$, and $9\times2.5=22.5$.
math-f2|6|$a^2+2a+2$|$(a+1)^2+1=a^2+2a+1+1$
math-f2|7|7|$8a+5(12-a)=81$, so $3a=21$.
math-f2|9|$x=3$|$6(x-1)=4x$, so $2x=6$.
math-f2|10|It falls|The leading term, $-2x^3$, has an odd power and a negative number.
math-f2|12|$h=\frac{2A}{b}$|Multiply by 2. Then divide by $b$.
math-f2|14|$P=50{,}000(1.03)^t$|Each year multiplies the number by 1.03.
math-f2|15|$30\pi$|$\frac13\pi(3^2)(10)=30\pi$
math-f2|16|10|$\sqrt{6^2+8^2}=\sqrt{100}=10$
math-f2|17|$x=2^5$|The base 2 with the power 5 gives $x$.
math-f2|18|$y=3x-7$|The slope is $\frac{5+1}{4-2}=3$, and $3(2)-7=-1$.
math-f2|19|$x\ge 7$|$x-7$ must not be negative.
r1|2|very careful|People step slowly on ice. The text also says ``slowly.''
r1|5|The seed vault|It says why the vault is ``quiet, simple and wise.''
r1|8|it is important|Writer 1 keeps seeds in a vault. Writer 2 keeps them in fields.
r1|9|from the length|The angle shows direction. The length shows distance.
r1|10|Letting patients|Less waste and lower costs help the kitchen. Patients ate more.
r1|11|the report|Only this part speaks of other towns.
r1|12|consider|They would not even think about the offer.
r1|13|to show that|Others had died without the hood. With it, men were saved.
r1|14|a complaint|An hour is a long time to look for a sign.
r1|15|It compares|``Much slower'' sets the chameleon beside the octopus.
r1|17|The work gets|The first year is hard. The second is ``different.''
r1|18|avoiding|She spoke for a long time, but nobody learned her vote.
r1|20|to help readers|The three checks come before a call.
r2|1|He took care|His mother ``forgot how to swallow,'' and he cooked soup.
r2|2|makes the person|People believed whoever wore it, even in court.
r2|3|It is more direct|He had planned the word \emph{responsibility}. He speaks of his mother and soup.
r2|5|to stop changing|``Choose one clock and keep it.''
r2|6|warm|``Shouts of twenty children in the evening sun''
r2|7|Passage 1 uses|``Modern studies find'' against ``I coach''
r2|9|He needed|He ``had an empty space to fill.''
r2|10|The first gives|``For this reason'' points back to the cause.
r2|11|not large|``Only three small rooms''
r2|12|to make the size|One missing worker is easy to picture. 212 days is not.
r2|13|admiring|The writer defends the desert and shows how alive it is.
r2|14|The people|The bricks went ``where the feet had been.''
r2|15|A higher price|The only reason given is the price.
r2|16|in order of time|``Became,'' ``over the next years,'' ``in May 1883''
r2|18|shows a surprise|Waves usually break walls. Here they mend them.
r2|19|The job can|The experience can be used ``to enter a nursing program.''
r2|20|A tree under|The other choices give a detail or go too far.
w1|3|sentence 8|The story is about one summer, not about the history of ice cream.
w1|9|about 15 minutes|\emph{About}, \emph{or so} and \emph{more or less} say the same thing.
w1|12|and gave them|\emph{Paid} and \emph{gave} match, and it is the shortest.
w1|18|A nap at six|The nap is too late. ``Being that'' is not standard English.
w2|2|ran|\emph{Touched}, \emph{counted}: the story is in the past.
w2|5|\asis|One exact word is enough.
w2|9|their|The money belongs to them.
w2|12|understanding how|\emph{Feel}, \emph{emotions} and \emph{feelings} say the same thing.
w2|14|However|These studies disagree with sentence 7.
w2|15|You may have|``If you started something'' is only half of a thought.
w2|23|sentence 7|The draft is about insulin, not about the city.'''
from tool import args
D={}
for l in W.split('\n'):
    t,i,a,r=l.split('|',3) if l.count('|')==3 else None
    D[t,int(i)]=(a,r)
def add(name,s):
    o='';p=0;n=0
    for m in re.finditer(r'\\mq(?=\{)',s):
        a,e=args(s,m.end(),7);n+=1
        if a[6].strip():assert (name,n) not in D,(name,n,'has a reason already')
        else:
            g,r=D.pop((name,n));assert a[2].startswith(g),(name,n,a[2],g)
            assert s[e-2:e]=='{}',(name,n);o+=s[p:e-1]+r+'}';p=e
    return o+s[p:]
def done():assert not D,list(D)
def check():
    # every numeric equality in the math reasons
    from sympy import sympify,sqrt,pi,Rational
    k=0
    for l in W.split('\n'):
        t,_,_,r=l.split('|',3)
        for m in re.findall(r'\$([^$]*)\$',r):
            if '=' not in m or re.search(r'[a-zA-Z]',re.sub(r'\\(d?frac|times|div|sqrt|pi)','',m)) or '\\ldots' in m:continue
            q=m.replace('{,}','')
            q=re.sub(r'(\d)\\frac\{?(\d+)\}?\{(\d+)\}',r'(\1+S(\2)/\3)',q);q=re.sub(r'\\sqrt\{?([^{}]+)\}?',lambda z:'sqrt('+(z[1] if '{' in z[0] else z[1][0])+')'+('' if '{' in z[0] else z[1][1:]),q)
            q=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'((\1)/(S(\2)))',q);q=re.sub(r'\\frac(\d)(\d)',r'(S(\1)/\2)',q);q=re.sub(r'\\frac(\d)\{',r'(',q)
            q=q.replace('\\times','*').replace('\\div','/').replace('\\pi','pi').replace('^','**').replace('{','(').replace('}',')')
            q=re.sub(r'(?<=[\d)])\s*(?=\(|sqrt|pi)','*',q);q=re.sub(r'S\*\(','S(',q).replace('sqrt*(','sqrt(');q=re.sub(r'pi\s*(?=[(\d])','pi*',q)
            try:v=[sympify(x,rational=True) for x in q.split('=')]
            except Exception as e:print('by hand:',m,'|',q);continue
            k+=1
            if any((v[0]-x).simplify()!=0 for x in v[1:]):print('WRONG?',t,m,v)
    print('reasons:',len(W.split(chr(10))),'equalities checked',k)
if __name__=='__main__':check()
