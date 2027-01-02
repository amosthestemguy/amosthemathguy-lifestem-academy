from _sat import *
F='Which choice uses data from the table to finish the text best?';U='Which statement is true, based on the table?'
br='\\par\\vspace{3pt}'
a=tb([['Day','Loaves baked','Loaves sold'],['Monday','60','48'],['Tuesday','60','55'],['Wednesday','75','75']],'A small bakery')
assert 60-48==12 and 60-55==5 and 75-75==0
R(a,U,'On Wednesday every loaf was sold.',['On Monday 60 loaves were sold.','More loaves were left on Tuesday than on Monday.','The same number of loaves was baked each day.'],'75 baked, 75 sold')
R(r"The baker thinks that she wastes less bread than she did at the start of the week. She is right: \bl"+br+a,F,'12 loaves were left on Monday and only 5 on Tuesday.',['75 loaves were baked on Wednesday.','48 loaves were sold on Monday.','60 loaves were baked on both Monday and Tuesday.'],'waste is baked minus sold: 12, 5, 0')
b=tb([['Bird','Nests from','Mean trip (km a year)'],['Arctic tern','Greenland and Iceland','70,900'],['Arctic tern','Netherlands','48,700']],'Trips of tracked Arctic terns','p{1.6cm}p{2.3cm}p{2cm}')
assert 70900-48700==22200
R(r"All Arctic terns travel far, but not all travel equally far. \bl"+br+b,F,'Terns from Greenland and Iceland flew about 22,200 km more in a year than terns from the Netherlands.',['Terns from the Netherlands flew about 48,700 km in a year.','Terns nest in Greenland, in Iceland and in the Netherlands.','Terns from the Netherlands flew farther than terns from Greenland and Iceland.'],'$70{,}900-48{,}700=22{,}200$')
c=tb([['Material','Time for ice to melt (min)'],['Metal cup','14'],['Glass cup','22'],['Wooden cup','39']],'Ice in three cups')
R(r"A student claims that ice lasts longer in wood than in other materials. The table supports the claim: \bl"+br+c,F,'the ice in the wooden cup took 39 minutes to melt, longer than in glass or metal.',['the ice in the metal cup melted in 14 minutes.','the ice in the glass cup lasted longer than the ice in the metal cup.','all the ice had melted after 22 minutes.'],'wood must be compared with both others')
d=tb([['Age group','Read on paper (\\%)','Read on screen (\\%)'],['13 to 17','35','65'],['18 to 34','41','59'],['35 to 60','58','42'],['Over 60','74','26']],'Main way of reading news in one town')
assert all(p+s==100 for p,s in((35,65),(41,59),(58,42),(74,26)))
R(d,U,'In every group over 34, more people read on paper than on a screen.',['Young people read more news than old people do.','Most people of 18 to 34 read on paper.','People over 60 do not read on screens.'],'58 and 74 are more than half; the table does not say \\emph{how much} news people read')
R(r"A newspaper wants to know whether age makes a difference in how people read. The data suggest that it does: \bl"+br+d,F,'the share who read on paper rises from 35\\% in the youngest group to 74\\% in the oldest.',['42\\% of people aged 35 to 60 read on a screen.','more than half of those aged 13 to 17 read on a screen.','the two shares in each group add up to 100\\%.'],'a difference by age needs two ages')
e=tb([['Field','Crop last year','Harvest this year (tons)'],['A','cotton','2.1'],['B','peanuts','3.0'],['C','cotton','1.9'],['D','cowpeas','3.2']],'Corn harvest on four equal fields')
R(r"A farmer thinks that corn grows better where peanuts or cowpeas grew the year before. Her records agree: \bl"+br+e,F,'fields B and D gave 3.0 and 3.2 tons, but fields A and C gave only 2.1 and 1.9.',['field D gave the largest harvest.','fields A and C had both been planted with cotton.','field A gave more than field C.'],'compare the two kinds of field')
f=tb([['Year','Visitors','Mean stay (days)'],['2018','40,000','4.0'],['2020','25,000','6.5'],['2022','38,000','4.2']],'Visitors to an island')
R(f,U,'In the year with the fewest visitors, people stayed longest.',['The number of visitors rose every two years.','People stayed longer in 2022 than in 2020.','The island had more visitors in 2022 than in 2018.'],'2020: 25,000 visitors, 6.5 days')
g=tb([['Test','Machine right','Doctor right'],['Clear pictures','96 of 100','97 of 100'],['Blurred pictures','61 of 100','88 of 100']],'Reading X-ray pictures')
R(r"The builders of the machine say that it reads X-rays ``as well as a doctor.'' The table shows that this is true only in part: \bl"+br+g,F,'with clear pictures the two were almost equal, but with blurred pictures the doctor was right 27 more times.',['the machine was right with 96 of 100 clear pictures.','the doctor was right more often with clear pictures than with blurred ones.','with blurred pictures the machine was right 61 times.'],'\\emph{in part} needs both rows: 96 and 97; 61 and 88')
assert 88-61==27
h=tb([['Route','Length (km)','Trucks a day'],['Old road','90','20'],['New road','62','140']],'Two roads to the port')
R(r"The new road was built to save time, and drivers have chosen it. \bl"+br+h,F,'It is 28 km shorter, and it now carries 140 trucks a day, against 20 on the old road.',['The old road is 90 km long.','The two roads together carry 160 trucks a day.','The old road still carries 20 trucks a day.'],'shorter (saves time) and more trucks (chosen)')
assert 90-62==28 and 140+20==160
finish('exams/sat/12-05.tex',125)
