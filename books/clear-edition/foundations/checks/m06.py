# Picture: road 6 cm and river 3.6 cm drawn in true centimeters.
from fractions import Fraction as F; from readpr import check
k=F(2000000,100000); road=6*k; riv=F('3.6')*k
hm=lambda h:(int(h),(h-int(h))*60)
fl=F(5000,800); land=10+fl-1-12
check('missions/06',[k,(road,*hm(road/80)),road*12/100,(riv,riv/18),riv/12,[54000*F(x,9) for x in(2,3,4)],F(6*8,8),'%d hours %d minutes; %d:%02d pm'%(*hm(fl),*hm(land)),F(120*1500-80000,2000)])
