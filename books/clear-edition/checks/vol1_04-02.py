from vol1_ch3_ch4_tools import *
L=lambda k,n:last('04-02',k,n)
run('04-02',{7:L('ex',7)==Q(2,3)*27,9:L('ex',9)==Q(7,8)*64},{6:L('pr',6)==Q(3,5)*40,7:L('pr',7)==Q(5,6)*42})
