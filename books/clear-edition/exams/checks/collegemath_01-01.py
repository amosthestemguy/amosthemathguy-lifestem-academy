from _cm import *
sq=lambda n:round(n**.5)**2==n
def fam(v):      # families of a rational value
    v=F(v);o=[]
    if v.denominator==1:
        if v>0:o+=['natural']
        if v>=0:o+=['whole']
        o+=['integer']
    return ','.join(o+['rational','real'])
E(1,fam(-6));assert sq(49);E(2,'natural,whole,integer','rational,real');assert not sq(5);E(3,'irrational,real',r(5**.5-.00005,4)[:6]);E(4,fam(F(-12,4)));E(5,F(275,100),fam(F(11,4)))
E(8,round(2**.5*2**.5));E(10,abs(-9),abs(9),abs(0));E(11,abs(3-10)-abs(-2));E(12,abs(9+4));E(13,'x=6','x=-6');assert all(abs(a)==-a for a in(-1,-5,-2.5));E(14,'-a');W(abs(1200+86))
P(1,fam(-15));assert not sq(11);P(2,'irrational,real');P(3,fam(F(20,5)));P(4,abs(-23));P(5,abs(8-15));P(6,abs(-6)+4);P(7,-abs(-12));P(8,abs(-11+3));P(9,14,-14);P(10,F(45,100));P(11,2*abs(3-7)-5);P(12,'rational')
yes(13,not sq(8) and sq(9),'sqrt8');P(14,'0');assert F(27,99)==F(3,11);P(15,'27');P(16,'Every integer is rational.');P(17,-8);yes(18,max(abs(-10),3,-12,abs(2-9))==10,'|-10|');P(19,abs(-7)+7);P(20,2-5,2+5);P(21,'irrational');P(22,'|b-a|')
done(handE=(6,7,9))   # by hand: -3 breaks "integer is whole"; n/1; 0 is not natural
