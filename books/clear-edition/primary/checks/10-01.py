from _ch09_12 import *
t=T('10-01');s=lambda f:next(n for n in range(1,2000) if f(n))# try every number until the sentence is true
for k,f in enumerate([lambda n:n+15==42,lambda n:8+n==20,lambda n:n-18==25,lambda n:30-n==12,lambda n:n-9==16,lambda n:6*n==54,lambda n:n==7*4 and n/4==7,lambda n:36/n==9,lambda n:3*n+4==31,lambda n:5*n-3==22,lambda n:n+14==40],1):t.ex(k,s(f))
t.world(s(lambda n:430-n==285))
for k,f in enumerate([lambda n:n+20==45,lambda n:4*n==32,lambda n:n+6==15,lambda n:25+n==61,lambda n:n-7==15,lambda n:50-n==32,lambda n:7*n==56,lambda n:n/5==8,lambda n:48/n==6,lambda n:2*n+5==17,lambda n:4*n-6==30,lambda n:n-12==19,lambda n:6*n==900,lambda n:8*n-5==43],1):t.pr(k,s(f))
t.done()
# touch it: 9-4=5, bar 3:2.4=5:4. ex1 3.3:1.8 is 27:15 (27:14.7). ex3 18:25. ex4 18:12. ex9 9,9,9,4. ex11 26:14. pr1 25:20
