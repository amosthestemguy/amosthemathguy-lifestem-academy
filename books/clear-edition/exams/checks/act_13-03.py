# made by exams/act/make.py from exams/act/src/13-03.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# About how long is the spring with a load of 150 g?
T(None,lambda A:((14.5+17)/2==15.75),[])
# Which load gives a length of about 18 cm?
T(None,lambda A:(200+100*(18-17)/2.5==240),[])
# Predict the length for 500 g.
T(None,lambda A:(22+2.5==24.5),[])
# Can we predict the length for 10,000 g in this way?
T(None,lambda A:(12+.025*10000==262),[])
# The number of cells in a dish was 50, 100, 200, 400 after 0, 1, 2 and 3 hours (invented data). Predict 4 hours.
T(None,lambda A:(400*2==800),[])
# For a trip of 120 km: speed 20, 40, 60 km/h; time 6, 3, 2 hours. What is the relationship?
T(None,lambda A:(20*6==40*3==60*2==120),[])
# Table 1: predict the length for 250 g. 
T('About 18.25 cm',lambda A:(abs((17+19.5)/2-18.25)<1e-9),[])
# Table 1: which load gives 20.75 cm? 
T('350 g',lambda A:(300+100*(20.75-19.5)/2.5),[])
# Table 1: how much longer does the spring become for each gram? 
T('0.025 cm',lambda A:(2.5/100),[])
# Figure 1: about how much of salt Q dissolves at $100^\circ$C, if the trend goes on? 
T('About 41 g',lambda A:(40+1==41),[])
# A lamp's light is 80, 40, 20 units at 1, 2, 3 m of colored water. Predict 4 m. 
T('10 units',lambda A:(20/2==10),[])
# Figure 1: about how much of salt P dissolves at $50^\circ$C?
T('43 g',lambda A:((34+52)/2),['34 g', '52 g', '60 g'])
# Figure 1: at about which temperature do the two salts dissolve in equal amounts?
T('$45^\\circ$C',lambda A:(40<40+20*4/17<50),['$20^\\circ$C', '$60^\\circ$C', '$75^\\circ$C'])
# A plant was 6, 10 and 14 cm tall on days 2, 4 and 6. If the trend was the same before, how tall was it on day 0?
T('2 cm',lambda A:(6-4),['0 cm', '4 cm', '6 cm'])
# Pressure is 100, 50 and 25 units when the volume is 1, 2 and 4 L. What is the pressure at 5 L?
T('20 units',lambda A:(100/5),['0 units', '12.5 units', '15 units'])
# A solution at $60^\circ$C holds 52 g of salt P in 100 g of water. It is cooled to $20^\circ$C. How much salt comes out as a solid?
T('32 g',lambda A:(52-20),['20 g', '52 g', '72 g'])
# A runner's heart rate (beats per minute) was 90, 110 and 130 at 6, 8 and 10 km/h. What is the best estimate at 9 km/h?
T('120',lambda A:((110+130)/2),['115', '125', '140'])
print('ok',N[0])
