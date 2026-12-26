from _vol1_ch01_02 import *
from decimal import Decimal as D_
n='01-02'; simplifies(n,skip=(15,)); assert D_('1.25')+D_('2.60')+D_('3.00')==D_('6.85')<10 and 10-D_('6.85')==D_('3.15'); practice(n); show(n)
