from decimal import Decimal as D,ROUND_HALF_UP as U
# pictures: 3 lines of 1.2 cm true size; 4 x 2 tenths; squares columns x rows 3x4, 5x6, 4x6, 7x3; charts 3.25 -> 32.5
for a,b,r in [x.split() for x in '3 1.2 3.6|4 .2 .8|3.2 4 12.8|1.35 6 8.10|3.25 10 32.5|3.25 100 325|.3 .4 .12|.5 .6 .3|.6 .07 .042|2.4 1.3 3.12|.125 .8 .1|.85 3.5 2.975|.4 .6 .24|.7 .3 .21|3 .3 .9|.3 5 1.5|2.7 6 16.2|1.45 3 4.35|4.08 10 40.8|3.6 100 360|.4 .9 .36|1.2 1.2 1.44|.05 .8 .04|3.6 .25 .9|1.15 4 4.60|1250.50 3 3751.50|2.7 .34 .918|27 34 918'.split('|')]:assert D(a)*D(b)==D(r),(a,b)
assert D('2.975').quantize(D('.01'),U)==D('2.98')
