from decimal import Decimal as D
# pictures: strip 3 x 2.4; 8 tenths in 4 pairs; charts 32.5 -> 3.25; 0.3 bars = 3 x .43 cm; ribbon 30 x .18 cm, 1 m = .72 = 4 pieces; practice 9 tenths, 0.4 bar = 4 x .32
for a,b,r in [x.split() for x in '7.2 3 2.4|.8 4 .2|9.6 4 2.4|7 4 1.75|14.60 4 3.65|32.5 10 3.25|46 100 .46|1.2 .3 4|6.3 .9 7|4.5 .15 30|7.5 .25 30|62.8 4 15.7|.9 3 .3|1.6 .4 4|8.4 7 1.2|6.5 5 1.3|9.12 3 3.04|5 4 1.25|47.2 10 4.72|8.5 100 .085|3.6 .6 6|7.56 .6 12.6|2.4 .08 30|8.10 6 1.35|3 .25 12|1058 23 46|10.58 2.3 4.6'.split('|')]:assert D(r)*D(b)==D(a),(a,b)
assert D('9.6')/8*3==D('3.6') and abs(4*.18-.72)<1e-9
