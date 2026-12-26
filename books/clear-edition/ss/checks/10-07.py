from math import *
G=2*22/7*6400;c=lambda a:cos(radians(a));km=lambda t,a:round(t/360*G*c(a));de=lambda d,a:d*360/(G*c(a))
assert round(6400*c(60))==3200 and int(6400*.8660)==5542 and round(degrees(acos(.75)),1)==41.4 and 70-20==50 and 15+75==90 and 360-330==30
assert km(45,60)==2514 and round(36/360*G*.7660,1)==3081.5 and round(60*60*.7071)==2546 and 60*60==3600
assert round(G*.8660)==34838 and round(de(1742,30))==18 and 1200/30==40 and round(G*.5)==20114 and round(de(3750,60))==67
assert abs(G/2*.6428-12930)<1 and km(180,50)in(12929,12930) and km(80,0)==8940 and 90-50==40 and round(6.5/360*G*.9781)==710 and round(c(12),4)==.9781
# practice (7 is read from the picture)
assert round(6400*c(45))==4525 and round(6400*c(75))==1656 and round(degrees(acos(.6)),1)==53.1 and 15+40==55 and 57-12==45 and 360-340==20 and 30+55==85
assert round(60*40*c(60),6)==1200 and round(1800*c(45))==1273 and 60*40==2400 and km(90,60)==5029 and round(60/360*G*.7660)==5136 and round(G*.7660)==30815
assert round(de(1676,60))==30 and 1500/60-5==20 and km(180,60)==10057 and km(60,0)==6705 and round(de(3200,60)-10)==47 and round(degrees(acos(.5)),6)==60
