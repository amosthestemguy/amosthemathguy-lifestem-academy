from fractions import Fraction as Q
R=lambda x,n=1:round(float(x)+1e-9,n)
den=lambda *L:[Q(f,w) for f,w in L]
assert den((10,5),(40,10),(30,5),(20,20))==[2,4,6,1] and 10*1.5+5*4+15*2==65 and 15*1.8==27
def mean(xs,f,A):return A+Q(sum(g*(x-A) for x,g in zip(xs,f)),sum(f))
def direct(xs,f):return Q(sum(x*g for x,g in zip(xs,f)),sum(f))
def grp(lo,w,f):  # first lower limit, width, frequencies (whole-number classes)
    L=[Q(2*lo-1,2)+w*i for i in range(len(f))];N=Q(sum(f));F=0
    for i,g in enumerate(f):
        if F+g>=N/2:med=L[i]+(N/2-F)/g*w;break
        F+=g
    m=f.index(max(f));a,b=f[m]-f[m-1],f[m]-f[m+1];return direct([l+Q(w,2) for l in L],f),med,L[m]+Q(a,a+b)*w
assert mean([42,47,52,57,62],[4,8,14,10,4],52)==Q('52.25');a=grp(40,5,[4,8,14,10,4]);assert a[0]==Q('52.25') and R(a[1])==52.4 and a[2]==52.5
assert mean([102,104,106,108],[3,5,8,4],106)==direct([102,104,106,108],[3,5,8,4])==Q('105.3')
assert direct([5,10,15],[3,10,7])==11
b=grp(1,10,[5,9,12,4]);assert (R(b[1]),R(b[2]))==(21.3,23.2)
# crossing of the two orange lines in the histogram
x=Q(6,6+4)*5+Q('49.5');assert 14-Q(4,5)*(x-Q('49.5'))==8+Q(6,5)*(x-Q('49.5'))==Q('11.6')
c=grp(10,10,[4,7,12,15,8,4]);assert c[0]==Q('40.1')==mean([Q('14.5')+10*i for i in range(6)],[4,7,12,15,8,4],Q('44.5')) and R(c[1])==40.8
assert den((50,10),(40,5),(60,10),(100,25))==[5,8,6,4]
# practice
assert den((10,5),(30,10),(15,5))==[2,3,3] and R(2.6*10)==26 and 4*3+6*5+10*1.5==57 and (30.5-25.5,(26+30)/2)==(5,28)
assert mean([5,10,15,20],[2,5,8,5],15)==14 and mean([41,43,45,47,49],[4,6,5,3,2],45)==Q('44.3') and 11<15<=23
assert 19.5+(20-12)/10*5==23.5 and 29.5+.4*10==33.5 and direct([3,8,13],[4,10,6])==Q('8.5')
d=grp(0,10,[3,7,10,6,4]);assert (R(d[0]),R(d[1]),R(d[2]))==(24.8,24.5,23.8)
e=grp(5,5,[6,11,18,10,5]);assert (R(e[0]),R(e[1]),R(e[2]))==(16.7,16.7,16.8),list(map(float,e))
g=grp(21,5,[8,14,20,12,6]);assert (R(g[0]),R(g[1]),R(g[2]))==(32.5,32.5,32.6),list(map(float,g))
assert R(14.5+5/(5+3)*5)==17.6
print('ok')
