from vol1_ch5_ch6_helper import *
def rep(n,d):                       # long division -> decimal with the TeX bar over the repeating block
    w,r=divmod(n,d); s='';seen={}
    while r and r not in seen: seen[r]=len(s); s+=str(r*10//d); r=r*10%d
    return f'{w}.{s}' if not r else f'{w}.{s[:seen[r]]}\\overline{{{s[seen[r]:]}}}'
def fr(pre,block):                  # 0.pre(block) repeating -> fraction
    a=Fr(int(pre or 0),10**len(pre)); return a+Fr(int(block),(10**len(block)-1)*10**len(pre))
assert Fr(5,8)<F('.63') and F('.3')<Fr(1,3) and Fr(2,3)<F('.68')<F('.7')
E=[Fr(7,8),Fr(3,5),Fr(5,4),Fr(7,20),2+Fr(3,8),rep(5,11),rep(1,3),rep(2,9),rep(5,6),rep(7,12),F('.36'),F('2.4'),F('2.125'),fr('','6'),fr('','27'),fr('1','6'),
 (Fr(5,8),'0.63 \\text{ is greater}'),(Fr(1,3),'\\dfrac{1}{3} \\text{ is greater}'),'\\dfrac{2}{3}<0.68<0.7']
assert Fr(3,4)>F('.7') and Fr(3,8)<F('.4')<F('.45')
P=[Fr(4,5),Fr(9,4),Fr(9,16),3+Fr(7,20),rep(2,3),rep(4,11),rep(5,12),F('.45'),F('.08'),F('4.75'),fr('','4'),fr('','18'),fr('8','3'),Fr(3,4),'$\\dfrac{3}{8}$, 0.4, 0.45',(fr('','3'),fr('','6'),fr('','3')+fr('','6'))]
check('05-05',E,P)
