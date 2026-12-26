from _vol1_ch01_02 import *
n='02-01'; ex,pr=load(n)
def order(q,a,rev): 
    f=lambda s:[ev(x) for x in s.split(',')]; assert f(a)==sorted(f(q),reverse=rev),(q,a)
def compare(q,o): a,b=q.split(r'\blank'); a,b=ev(a),ev(b); assert (a<b)==(o=='<') and a!=b,(q,o)
for p,b in ex:
    R=[r.split(' & ')[0] for r in split(b)]
    if 'Write' in p: compare(math(p),re.search('[<>]',R[-1])[0]); q=re.split('[<>]',R[-1]); assert [ev(x) for x in q]==[ev(x) for x in math(p).split(r'\blank')]
    elif 'Order' in p: order(math(p),R[-1],'greatest to' in p)
    elif 'Simplify' in p: assert ev(R[-1].split('=')[-1])==ev(math(p))
assert -(14)==-14 and -(-7)==7 and abs(-4)==abs(4)==4 and abs(-12)==12      # examples 1 to 3
A=lambda a:a.replace('$','')
for p,a in pr:
    if 'Write' in p: compare(math(p),A(a))
    elif 'Least to' in p or 'Greatest to' in p: order(math(p),A(a),'Greatest to' in p)
    elif 'opposite' in p: assert ev(a.strip('$'))==-int(p.split()[-1])
    elif p.startswith('$'): assert num(a)==ev(math(p)),p
assert [A(a) for _,a in pr[13:]]==[str(1-4),', '.join(map(str,range(-2,2))),'9 and -9']
show(n)
