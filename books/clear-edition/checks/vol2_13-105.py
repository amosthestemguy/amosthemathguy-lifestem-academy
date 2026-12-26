from vol2_ch11_13_helper import *
E,P,done=load('13-105')
new=[5, 6, 11, 18]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
src=open(ROOT+'/13-105.tex').read()
iq=lambda L:quart(L)[2]-quart(L)[0]
def out(L): a,b=fences(L); return [v for v in L if v<a or v>b]
def box(L): # plot arguments, whiskers at the last values inside the fences
    o=out(L); I=[v for v in L if v not in o]; s=('[%s]'%','.join(map(str,o)) if o else '')+''.join('{%s}'%dec(v) for v in (min(I),*quart(L),max(I))); assert '\\boxpl'+s in src,s
D=[[2,4,6,8,10,12,14],[3,6,7,10,12,14,21,25],[12,15,18,22,27,31,35],[9,1,7,3,5]]
q=[tuple(map(dec,quart(L))) for L in D]
E(1,'Q_2='+q[0][1],'Q_1='+q[0][0],'Q_3='+q[0][2],'=%s'%iq(D[0])); E(2,'='+q[1][1],'Q_1='+q[1][0],'Q_3='+q[1][2],'=%s'%iq(D[1])); E(3,'Q_1='+q[2][0],'Q_2='+q[2][1],'Q_3='+q[2][2],'=%s'%iq(D[2])); E(4,'Q_2='+q[3][1],'='+q[3][0],'='+q[3][2],'=%s'%iq(D[3]))
a,b=fences((4,13)); E(5,'='+dec(a),'='+dec(b),'Yes'); assert 30>b; a,b=fences((32,48)); E(6,'='+dec(b),'No'); assert 70<b
for n,L in {7:[0,1,2,4,5,7,9,12,30],8:[5,8,8,11,13,14,16,19,22,24,27,40]}.items():
    a,_,b=quart(L); E(n,'Q_1='+dec(a),'Q_3='+dec(b),'='+dec(iq(L)),*['='+dec(f) for f in fences(L)],'%disanoutlier'%out(L)[0] if out(L) else 'nooutliers')
for n,L in {9:D[0],10:D[1],11:[0,1,2,4,5,7,9,12,30]}.items(): box(L); E(n,*map(dec,(min(L),*quart(L),max(L))))
E(12,'=35','=%d'%(60-10),'=%d'%(45-20)); E(13,'50\\%'); E(14,'75\\%')
t=lambda L:','.join(map(dec,quart(L)))
P(1,t([1,3,5,7,9,11,13])); P(2,t([4,8,10,15,20,22])); P(3,t([30,10,50,20,40])); P(4,dec(iq([2,5,6,9,11,14,18,20]))); P(5,'%sand%s'%fences((14,22))); a,b=fences((50,70)); assert 15<a; P(6,'Yes','%s'%a); a,b=fences((6,18)); assert 35<b; P(7,'No',b)
for n,L in {8:[1,12,13,15,16,18,20],9:[5,7,8,9,10,11,13,25]}.items(): assert len(out(L))==1; P(n,'%d(thefencesare%s'%(out(L)[0],'and'.join(map(dec,fences(L)))))
L=[6,9,11,14,17,19,24]; P(10,'6,'+t(L)+',24'); L=[1,2,4,6,7,9,10,15]; box(L); P(11,'(1,'+t(L)+',15)'); P(12,'median14','range%d'%(30-4),'IQR%d'%(24-10)); P(13,'75\\%')
# added examples
L=[1,3,4,8,9,10,12,15,17,20]; a,m,b=map(dec,quart(L)); A4(1,'='+m,'Q_1='+a,'Q_3='+b,'=%s'%iq(L)); a,m,b=map(dec,quart([4,6,9,11,15])); A4(2,'Q_2='+m,'='+a,'='+b)
L=[2,20,22,23,25,27,29]; a,m,b=map(dec,quart(L)); A4(3,'Q_1='+a,'Q_3='+b,'=%s'%iq(L),*['='+dec(f) for f in fences(L)]); assert out(L)==[2]; A4(4,'75\\%')
assert new==[5,6,11,18]  # so the plot of example 12 is now example 15
done()
