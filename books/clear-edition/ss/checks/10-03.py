from fractions import Fraction as F
p=F(22,7);cy=lambda r,h,p=p:p*F(r)**2*h;co=lambda r,h,p=p:cy(r,h,p)/3;sp=lambda r,p=p:F(4,3)*p*F(r)**3;he=lambda r,p=p:sp(r,p)/2;H=F(7,2)
assert cy(7,10)==1540 and co(6,7)==264 and sp(21)==38808 and he(3,1)==18 and 3*9==27
assert cy(7,15)==2310 and co(7,12)==616 and 4*p*49==616 and sp(3,1)==36
assert cy(6,16,1)/sp(2,1)==54 and sp(6,1)==cy(4,18,1) and 11*7*6==cy(H,12)==462
assert sp(3,1)/36==1 and 40*25*3==3000 and cy(70,100)/1000/20==77 and cy(F(14,10),F(5,2))/F(11,100)==140
# practice
assert [cy(H,12),co(7,9),sp(6,1)]==[462,462,288] and round(float(he(H)),1)==89.8 and 3*p*49==462 and cy(7,6)==924 and co(14,9)==1848 and sp(9,1)==972 and 4*p*F(21,2)**2==1386
assert sp(8,1)/sp(2,1)==64 and cy(6,10,1)/co(3,5,1)==24 and 12**3/24==72 and cy(14,3)==1848 and 1000/2000==.5 and sp(6,1)/144==2 and 2*1.5*1000/25==120 and co(6,24,1)==sp(6,1) and 40*3==120
