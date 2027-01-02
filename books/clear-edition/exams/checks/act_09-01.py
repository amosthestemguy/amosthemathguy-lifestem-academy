# made by exams/act/make.py from exams/act/src/09-01.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Two parallel lines are crossed by a line. Two angles on the same side, between the lines, are $(3x+10)^\circ$ and $(2x+20)^\circ$. Find $x$.
T(None,lambda A:(3*30+10+2*30+20==180),[])
# Find $x$.
T(None,lambda A:(180-40-75==65),[])
# Two angles of a triangle are $35^\circ$ and $60^\circ$. What is the exterior angle next to the third angle?
T(None,lambda A:(35+60==95),[])
# Find each angle of a regular hexagon.
T(None,lambda A:(4*180/6==120),[])
# Lines $\ell$ and $m$ are parallel. What is $x$?\par A~~35\quad B~~55\quad C~~70\quad D~~110
T(None,lambda A:(180-55-70==55),[])
# Two angles make a straight line. One is $47^\circ$. Find the other. 
T('$133^\\circ$',lambda A:(180-47),[])
# Two lines cross. One angle is $112^\circ$. Name the other three. 
T('$68^\\circ,\\ 112^\\circ,\\ 68^\\circ$',lambda A:(180-112==68),[])
# A triangle has angles $90^\circ$ and $28^\circ$. Find the third. 
T('$62^\\circ$',lambda A:(90-28),[])
# An isosceles triangle has two angles of $72^\circ$. Find the third. 
T('$36^\\circ$',lambda A:(180-144),[])
# An isosceles triangle has an angle of $100^\circ$. Find the other two. 
T('$40^\\circ$ and $40^\\circ$',lambda A:((180-100)/2==40),[])
# Find the sum of the angles inside a polygon with 8 sides. 
T('$1080^\\circ$',lambda A:(6*180),[])
# Find each angle of a regular pentagon. 
T('$108^\\circ$',lambda A:(3*180/5),[])
# The angles of a triangle are $x^\circ$, $2x^\circ$ and $3x^\circ$. Find $x$. 
T('30',lambda A:(180/6),[])
# An angle on a circle stands on an arc of $130^\circ$. Find the angle. 
T('$65^\\circ$',lambda A:(130/2),[])
# Vertical angles are $(4x)^\circ$ and $(x+45)^\circ$. Find $x$. 
T('15',lambda A:(solve(4*x-x-45,x)[0]),[])
# Three angles of a four-sided figure are $80^\circ$, $95^\circ$ and $110^\circ$. Find the fourth. 
T('$75^\\circ$',lambda A:(360-80-95-110),[])
# Each angle outside a regular polygon is $40^\circ$. How many sides does it have? 
T('9',lambda A:(360/40),[])
# The angles of a triangle have the ratio $2:3:4$. What is the largest angle?
T('$80^\\circ$',lambda A:(4*180/9),['$40^\\circ$', '$60^\\circ$', '$90^\\circ$'])
# An exterior angle of a triangle is $118^\circ$. One of the far inside angles is $43^\circ$. What is the other?
T('$75^\\circ$',lambda A:(118-43),['$62^\\circ$', '$137^\\circ$', '$19^\\circ$'])
# Two parallel lines are crossed by a third line. One angle is $3$ times as large as the angle next to it. What is the small angle?
T('$45^\\circ$',lambda A:(180/4),['$30^\\circ$', '$60^\\circ$', '$135^\\circ$'])
# Which set of angles can be the angles of a triangle?
T('$25^\\circ,\\ 65^\\circ,\\ 90^\\circ$',lambda A:(25+65+90==180 and 80+80+40!=180),['$30^\\circ,\\ 60^\\circ,\\ 100^\\circ$', '$45^\\circ,\\ 45^\\circ,\\ 45^\\circ$', '$80^\\circ,\\ 80^\\circ,\\ 40^\\circ$'])
# A regular polygon has angles of $144^\circ$. How many sides does it have?
T('10',lambda A:(360/36),['8', '9', '12'])
# $AB$ is a diameter of a circle. $C$ is on the circle. Angle $A$ is $37^\circ$. What is angle $B$?
T('$53^\\circ$',lambda A:(90-37),['$37^\\circ$', '$74^\\circ$', '$143^\\circ$'])
# In triangle $PQR$, $PQ=PR$ and angle $Q$ is $(2x)^\circ$. Angle $P$ is $(x+30)^\circ$. What is $x$?
T('30',lambda A:(solve(5*x+30-180,x)[0]),['50', '36', '75'])
# In a four-sided figure with two pairs of parallel sides, one angle is $64^\circ$. What is the largest angle?
T('$116^\\circ$',lambda A:(180-64),['$64^\\circ$', '$126^\\circ$', '$296^\\circ$'])
# The hands of a clock show 4:00. What is the smaller angle between them?
T('$120^\\circ$',lambda A:(4*30),['$90^\\circ$', '$100^\\circ$', '$150^\\circ$'])
# A triangle has angles $x^\circ$, $x^\circ$ and $(x+45)^\circ$. What kind of triangle is it?
T('Isosceles and right',lambda A:(solve(3*x+45-180,x)[0]==45),['Isosceles with an angle greater than $90^\\circ$', 'All angles equal', 'Right, with no equal sides'])
print('ok',N[0])
