from vol1_ch3_ch4_tools import *
x,n=symbols('x n')
run('03-04',pr={15:same(last('03-04','pr',15),x+2+2*x-1+3*x),16:same(last('03-04','pr',16),2*(4*n-1)+2*(n+3))})
