from fractions import Fraction as F
km=lambda cm,s:F(str(cm))*s/100000
cm=lambda k,s:F(k)*100000/s
# pictures: 3 cm and 4.5 cm roads true size; 1 inch bar = 2.54 cm true size; double lines to scale; practice A to B 4 boxes
assert 3*2==6 and km(6,50000)==3 and km(1,50000)==F(1,2) and km(1,200000)==2 and km(4.5,200000)==9 and cm(12,40000)==30 and km(14,25000)==F(7,2)
assert 40*1500==60000 and 45000/1500==30 and (93000-3000)/1500==60 and 12.5*2000==25000 and 25/5*8==40 and 48/8*5==30 and F('2.54')*10==F('25.4')
assert 4*5==20 and 10/5*8==16 and 20/5*8==32 and km(4,100000)==4 and km(8,25000)==2 and cm(10,200000)==5 and 16*1500==24000 and 120000/1500==80 and 2000/80==25 and 40/5*8==64 and 72/8*5==45
assert F('2.54')*12==F('30.48') and 20/5*8==32 and 300000/1500*98/100==196 and 2*100000/5==40000
