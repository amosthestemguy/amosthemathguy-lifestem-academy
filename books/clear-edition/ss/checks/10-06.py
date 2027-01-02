G=2*22/7*6400;km=lambda t:round(t/360*G);de=lambda d:round(d*360/G,1);nm=lambda t:60*t
assert round(G)==40229 and 40-25==15 and 40+10==50 and round(27/360*G,1)==3017.1 and km(27)==3017 and km(36)==4023 and km(30)==3352
assert nm(17)==1020 and 6*60+30-(4*60+10)==140 and 1020/15==68 and 1500/60-10==15 and de(3352)==30 and de(4470)==40 and round(G/24)==1676
assert km(34+59)==10392 and round(10392/800)==13 and 7.2*50==360
# practice (3 is read from the picture: 55 N and 20 S)
assert 35-12==23 and 15+25==40 and 55+20==75 and km(66-30)==4023 and km(18)==2011 and km(90)==10057 and nm(30)==1800 and nm(18)==1080 and 315-225==90
assert 2100/60==35 and 1200/20==60 and 900/60-5==10 and de(4470)-36==4 and de(5588)-20==30 and nm(360)==21600 and de(6705)-52==8 and nm(60)==3600 and round(45/360*G/500,1)==10.1 and nm(2.5)==150
