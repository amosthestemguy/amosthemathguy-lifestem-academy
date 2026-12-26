# picture: 47 as 4 tens and 7 ones; 3 orange and 4 blue dots; order words (third, then fourth)
from _ch00_01 import *
assert divmod(47,10)==(4,7) and words(58)=='fifty-eight' and words(73)=='seventy-three' and words(40)=='forty'
assert 52>47 and 68>63 and sorted([35,53,29,41])==[29,35,41,53] and abs(50-52)<abs(50-47)
fish='t b t t b'.split()
pr('topics/00-01',[divmod(56,10),7*10+2,words(34),words(90),46,19,[30,31,32],[49,48,47],'45<54' if 45<54 else '','91>89' if 91>89 else '',sorted([78,87,80,70,77])[::-1],
 sorted(10*a+b for a in(3,8) for b in(3,8))+[88],5-1,[fish.count('t'),fish.count('b')],[n for n in range(61,70) if n%10==n//10+3],'99, '+words(99)])
assert words(46)=='forty-six' and words(19)=='nineteen'
