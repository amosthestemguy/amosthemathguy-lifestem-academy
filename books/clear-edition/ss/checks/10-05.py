from fractions import Fraction as F
p=F(22,7);cy=lambda r,h,p=1:p*F(r)**2*h;co=lambda r,h,p=1:cy(r,h,p)/3;he=lambda r,p=1:F(2,3)*p*F(r)**3;H=F(7,2);R=lambda x,d=0:round(float(x),d)
assert R(he(7,p),1)==718.7 and R(cy(7,10,p)+he(7,p))==2259 and co(H,12,p)==154 and R(he(H,p),1)==89.8 and R(154+he(H,p),1)==243.8 and cy(3,8)+2*he(3)==108
assert 1400-cy(H,14,p)==861 and cy(6,14,p)==1584 and 1584-528==1056 and p*21*9==594 and 15+18==33 and p*49==154 and 154+2*p*70+308==902 and 2*p*21+p*70==352
assert 108/co(3,4)==9 and (co(3,4)+he(3))/25==F(6,5) and he(3)+cy(3,5)==63 and cy(2,15)+co(2,6)==68 and R(68*3.142,1)==213.7
# practice
assert cy(3,10)+he(3)==108 and co(6,8)+he(6)==240 and cy(5,12)+co(5,6)==350 and cy(3,5)+2*he(3)==81 and cy(7,12,p)+co(7,6,p)==2156 and 840-cy(H,7,p)==F(1141,2) and p*50*28==4400
assert cy(6,10)-he(6)==216 and 60+72==132 and 154+2*p*140+308==1342 and 6*196-154+308==1330 and F(108,36)==3 and 240/co(2,6)==30 and F(81,81)==1 and cy(3,5)+co(3,5)==60 and cy(H,8,p)+co(H,3,p)==346.5 and R(2744-2*he(7,p),1)==1306.7
