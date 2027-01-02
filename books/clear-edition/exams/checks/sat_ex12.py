# writes the tables and graphs used in the examples of 12-05 and 12-06 (macros \exA ... in exams/sat/12-fig.tex)
from _sat import *
D={}
D['A']=tb([['City','Rainy days','Dry days'],['Port Vale','18','12'],['Greenhill','9','21'],['Sandy Bay','4','26']],'Weather in one month (30 days)')
D['B']=tb([['Planet','Distance from Sun','Mean surface'],['','(million km)','temperature (\\textdegree C)'],['Mercury','58','167'],['Venus','108','464'],['Earth','150','15'],['Mars','228','$-65$']],'Four planets')
D['C']=tb([['Month (1847)','Deaths per 100'],['April','18.3'],['June','2.2'],['July','1.2'],['August','1.9']],'Deaths of mothers, doctors\' clinic, Vienna')
D['D']=tb([['Group','Test 1','Test 2'],['Flash cards','52','71'],['Reading again','53','60'],['No study','51','50']],'Mean score of three groups of students')
D['E']=barc(['Bus','Walk','Car','Bicycle'],[42,30,18,10],'students','How 100 students come to school')
D['F']=linec([1,2,3,4,5,6],{'With fertilizer':[2,5,9,14,19,24],'Without':[2,4,7,10,13,16]},'week','height (cm)','Height of two bean plants')
D['G']=barc(['Reef 1','Reef 2','Reef 3'],{'2015':[60,55,48],'2020':[24,50,20]},'live coral (\\%)','Live coral on three reefs')
D['H']=linec([2000,2005,2010,2015,2020],{'Library visits':[80,72,61,55,50],'Online loans':[2,8,20,38,57]},'year','thousands','A town library')
open(ROOT+'exams/sat/12-fig.tex','w').write('\n'.join(f'\\def\\fig{k}{{{v}}}' for k,v in D.items())+'\n')
# the claims made about them in the examples
assert 18+12==9+21==4+26==30 and 71-52==19 and 60-53==7 and 50-51==-1 and 24-16==8 and 60-24==36 and 55-50==5 and 48-20==28 and 42+30+18+10==100
