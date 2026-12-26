from vol2_ch11_13_helper import *
E,P,done=load('13-103')
new=[4, 8, 12, 16]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
src=open(ROOT+'/13-103.tex').read()
def sl(L):
    D={}
    for v in sorted(L): D.setdefault(v//10,[]).append(v%10)
    return D
def rows(L): return ['%d&%s'%(s,'\\;\\;'.join(map(str,l))) for s,l in sl(L).items()]   # rows as typed in \stemleaf
D1=[12,16,20,24,24,29,31,35,43]; assert '\\stemleaf{'+'\\\\'.join(rows(D1))+'}' in src; E(1,'12,16','20,24,24,29','31,35','43')
E(2,'=%d'%len(D1),max(D1)-min(D1)); E(3,med(D1))
for n,L in {4:[23,15,31,18,27,23,12,19,21,15],5:[52,48,60,45,57,52,71],6:[104,98,112,101,95,109]}.items(): assert '\\stemleaf{'+'\\\\'.join(rows(L))+'}' in src,n; E(n,'Stems')
def h(L,*B): r=[sum(a<=v<=b for v in L) for a,b in B]; assert sum(r)==len(L); return r
def co(r): return '{'+''.join('(%d,%d)'%(i+1,f) for i,f in enumerate(r))+'}'
r=h([62,75,78,81,83,85,88,91,94,72],(60,69),(70,79),(80,89),(90,99)); assert co(r) in src; E(7,'60--69:}%d'%r[0],'70--79:}%d'%r[1],'80--89:}%d'%r[2],'90--99:}%d'%r[3])
r=h([3,7,12,1,8,16,6,9,11,4,5,13],(0,4),(5,9),(10,14),(15,19)); assert co(r) in src; E(8,'0--4:}%d'%r[0],'5--9:}%d'%r[1],'10--14:}%d'%r[2],'15--19:}%d'%r[3])
E(9,'=%d'%(20-10)); H=[8,14,20,12,6]; assert co(H) in src; E(10,sum(H)); E(11,'=%d'%sum(H[3:])); E(12,rnd(Rational(max(H),sum(H))))
P(1,62); P(2,135); P(3,len([0,3,3,7,9])); P(4,23)
for n,L in {5:[34,41,38,25,34,47,29],6:[81,77,90,75,84,81,98,73]}.items(): P(n,*['%d|%s'%(s,''.join(map(str,l))) for s,l in sl(L).items()])
L=[15,18,22,26,27,30,34]; P(7,'median%s'%med(L),'range%d'%(max(L)-min(L))); P(8,5-0); P(9,'Yes')
P(10,'%d,%d,%d'%tuple(h([5,12,27,8,19,14,3,21,16,10],(0,9),(10,19),(20,29)))); P(11,'%d,%d,%d,%d'%tuple(h([55,48,62,51,70,59,66,43,58],(40,49),(50,59),(60,69),(70,79))))
H=[2,7,10,6]; assert co(H) in src; P(12,sum(H)); P(13,2+7); P(14,dec(S(10)/sum(H)))
# added examples
L=[51,54,58,62,66,73]; assert '\\stemleaf{'+'\\\\'.join(rows(L))+'}' in src; A4(1,'=%s'%med(L),'=%d'%(max(L)-min(L)))
assert '\\stemleaf{3&1\\;\\;4\\\\4&\\\\5&0\\;\\;2\\;\\;8}' in src and sl([31,34,50,52,58])=={3:[1,4],5:[0,2,8]}; A4(2,'3,4,5')
r=h([4,12,15,8,21,17,9,24,13,18],(0,9),(10,19),(20,29)); assert co(r) in src; A4(3,'+'.join(map(str,r))+'=10'); A4(4,'=%d'%sum([8,14,20,12,6][:2]))
assert new==[4,8,12,16]  # so the histogram of example 10 is now example 13
done()
