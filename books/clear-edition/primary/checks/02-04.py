from _c14 import *
t=T('02-04');E,P=t.E,t.P
# columns and borrow marks are written by code from the numbers; pictures: 63=5 tens 13 ones, 42=3 tens 12 ones, 235=2 H 2 T 15 O, bars to scale
S=lambda n,a,b:E(n,'&'.join(str(a-b)))
assert 50+13==63 and 30+12==42 and 200+20+15==235 and 400+90+13==503 and 63-28==35
S(1,42,17);S(2,70,34);S(3,85,52);S(4,235,118);S(5,542,267);S(6,850,275);S(7,503,178);S(8,700,345);S(9,4000,1236);S(10,320,185);E(10,320-185);E(11,285+347,900-285-347);t.W(8849-5895)
for i,v in enumerate((34-6,405-240,52-27,80-46,96-49,562-237,731-458,804-596,600-278,3000-1425,250-176,900-325,900-357,425+389-650),1):P(i,v)
t.done()
