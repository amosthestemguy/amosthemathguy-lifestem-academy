from _sat import *
F='Which choice uses data from the graph to finish the text best?';U='Which statement is true, based on the graph?'
br='\\par\\vspace{3pt}'
a=barc(['Mon','Tue','Wed','Thu','Fri'],[12,15,9,20,24],'books','Books lent by a school library')
R(a,U,'Twice as many books were lent on Friday as on Monday.',['Fewer books were lent on Tuesday than on Wednesday.','The number of books rose every day.','Most books were lent on Thursday.'],'$24=2\\cdot12$')
R(r"The librarian says that students borrow most just before the weekend. The graph supports her: \bl"+br+a,F,'the two highest bars are Thursday, with 20, and Friday, with 24.',['the lowest bar is Wednesday, with 9.','15 books were lent on Tuesday.','80 books were lent in the whole week.'],'just before the weekend: Thursday and Friday')
assert sum([12,15,9,20,24])==80
b=linec([0,10,20,30,40],{'Clay pot':[80,71,63,56,50],'Metal pot':[80,60,45,35,28]},'minutes','\\textdegree C','Soup in two pots')
R(b,U,'After 40 minutes the soup in the clay pot was the hotter one.',['The soup in the metal pot began hotter.','The soup in the clay pot stayed at one temperature.','Both soups cooled at the same speed.'],'50 and 28')
R(r"A cook says that clay keeps food hot better than metal. In a test, \bl"+br+b,F,'soup in clay fell from 80\\,\\textdegree C to 50\\,\\textdegree C in 40 minutes, while soup in metal fell to 28\\,\\textdegree C.',['soup in clay was at 63\\,\\textdegree C after 20 minutes.','soup in both pots began at 80\\,\\textdegree C.','soup in metal cooled for all 40 minutes.'],'the claim compares clay with metal')
c=barc(['Rice','Corn','Beans'],{'Dry year':[14,22,9],'Wet year':[40,27,10]},'tons','Harvest of one village')
R(r"Not every crop needs the same amount of rain. \bl"+br+c,F,'In the wet year the rice harvest was almost three times as large, but the bean harvest hardly changed.',['In the dry year the corn harvest was the largest.','The village grew three crops.','The corn harvest was 27 tons in the wet year.'],'rice 14 to 40; beans 9 to 10')
assert 2.7<40/14<3
R(r"The village wants to be sure of food in a dry year. An adviser suggests planting more corn, because \bl"+br+c,F,'in the dry year corn gave 22 tons, more than rice or beans.',['in the wet year rice gave 40 tons, more than any other crop.','the bean harvest was 10 tons in the wet year.','corn gave 5 tons more in the wet year than in the dry year.'],'a dry year needs the dry-year bars')
d=linec([1,2,3,4,5,6],{'Words only':[12,20,26,31,35,38],'Words and pictures':[12,24,33,37,38,38]},'week','words known','New words learned by two groups')
R(d,U,'Both groups knew 38 words at the end.',['The picture group knew more words in every week.','The words-only group learned most in the last week.','The groups began with different numbers of words.'],'the lines begin and end together')
R(r"A teacher says that pictures do not teach more words in the end, but they teach them sooner. The data agree: \bl"+br+d,F,'the picture group led by 7 words in week 3, yet both groups knew 38 words in week 6.',['the picture group knew 24 words in week 2.','both groups knew 12 words in week 1.','the words-only group knew 35 words in week 5.'],'sooner (week 3) and the same in the end (week 6)')
assert 33-26==7
e=barc(['Oak Street','Hill Road','Main Street'],{'Before':[31,28,30],'After':[12,27,13]},'cars over the limit','Speeding cars in one hour')
R(r"The town put bumps on Oak Street and on Main Street, and nothing on Hill Road. It says that the bumps slowed the cars. The graph supports this: \bl"+br+e,F,'the number of speeding cars fell by more than half on the two streets with bumps and by only 1 on Hill Road.',['before the change, Oak Street had the most speeding cars.','after the change, Hill Road had 27 speeding cars.','Main Street and Oak Street had nearly the same number of speeding cars.'],'the street without bumps is the comparison')
assert 12<31/2 and 13<30/2 and 28-27==1
f=linec([1960,1980,2000,2020],{'Farm workers':[60,42,25,12],'Farm output':[20,31,48,66]},'year','percent or index','One region')
R(r"\hd{Note} The solid line is the share of workers who farm, in percent. The dashed line is the harvest, on a scale where a higher number means more food.\par The region has not stopped growing food. \bl"+br+f,F,'Its harvest rose from 20 to 66 on the scale, even as the share of farm workers fell from 60\\% to 12\\%.',['The share of farm workers was 25\\% in 2000.','Its harvest was lower than its share of farm workers in 1960.','The share of farm workers fell in each period.'],'the claim is about food, so use the harvest')
finish('exams/sat/12-06.tex',126)
