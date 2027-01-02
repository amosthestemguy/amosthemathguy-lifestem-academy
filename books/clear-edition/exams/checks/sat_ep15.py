from _sat import *
KEY='20 questions in the style of the exam. Read the question first, and then the text. Give yourself 24 minutes. The answers, each with a short reason, are at the back.'
def N(goal,notes,right,wrong,why):
    R(r"\hd{Notes}\notes{"+''.join('\\item '+n for n in notes)+"}",f"The student wants to \\emph{{{goal}}}. Which choice does this best?",right,wrong,why)
t='t'
R(r"Paper made of cotton lasts for centuries. \bl\ cheap paper made of wood often turns yellow within a few years.",t,'By contrast,',['Therefore,','Likewise,','For example,'],'lasts; turns yellow')
R(r"The seeds are washed and dried. \bl\ they are packed in bags that keep out the air.",t,'Then',['However,','For instance,','In other words,'],'the next step')
R(r"The bridge had been checked in spring and was found to be safe. \bl\ the engineers checked it again after the flood.",t,'Nevertheless,',['As a result,','For example,','Similarly,'],'it was safe, but they checked again')
R(r"The roots of a willow grow toward water and can push into cracked pipes. \bl\ gardeners plant willows far from the house.",t,'For this reason,',['On the other hand,','Meanwhile,','Likewise,'],'cause, then result')
R(r"Many inventions began by chance. \bl\ Velcro began with burrs stuck to a dog.",t,'For example,',['As a result,','However,','Next,'],'one case of many')
R(r"The actor did not learn his lines in one night. \bl\ he worked on them for three months.",t,'Rather,',['Similarly,','Therefore,','For example,'],'not this, but that')
R(r"The city wanted a cheaper way to clean its water. It tried sand, and it tried charcoal. \bl\ it chose a mixture of the two.",t,'Ultimately,',['Previously,','For instance,','In contrast,'],'the end of the search')
R(r"A gecko can walk on glass because of millions of tiny hairs on its toes. \bl\ it needs neither glue nor suction.",t,'In other words,',['Meanwhile,','Nevertheless,','Afterward,'],'the same idea, said another way')
R(r"The first group of students read the text once. \bl\ the second group read it three times.",t,'Meanwhile,',['Consequently,','In other words,','For example,'],'two things at the same time')
R(r"The tower is a favorite with visitors. \bl\ it was the most visited place in the region last year.",t,'In fact,',['Even so,','Instead,','Next,'],'a stronger statement of the same point')
R(r"The report was expected in May. \bl\ it did not appear until October.",t,'In the end, however,',['As expected,','For the same reason,','In addition,'],'expected in May; came in October')
R(r"Copper kills many germs within hours. \bl\ some hospitals have begun to use it for door handles.",t,'Accordingly,',['By comparison,','Nonetheless,','Previously,'],'result')
H=["Kintsugi is a Japanese way of repairing broken pottery.","The pieces are joined with lacquer.","The seams are covered with gold powder.","The cracks can still be seen.","The breaks are treated as part of the history of the object."]
N("explain to readers who do not know it what kintsugi is",H,"Kintsugi is a Japanese way of repairing broken pottery with lacquer and gold.",["In kintsugi, the breaks are part of the history.","The cracks can still be seen after kintsugi.","The seams of the bowl are covered with gold powder."],'it says what kintsugi is, for a new reader')
N("stress what is unusual about the idea behind kintsugi",H,"Kintsugi does not hide the breaks; it treats them as part of the history of the object.",["Kintsugi is done in Japan with lacquer.","Kintsugi is used for broken pottery.","In kintsugi, lacquer joins the pieces."],'the idea, not the method')
D=["Frederick Douglass escaped from slavery in 1838.","He published his \\emph{Narrative} in 1845.","In 1847 he founded a newspaper, the \\emph{North Star}.","He became a famous speaker."]
N("present Douglass's work as a newspaper founder",D,"In 1847 Frederick Douglass founded a newspaper, the \\emph{North Star}.",["Frederick Douglass, a famous speaker, published his \\emph{Narrative} in 1845.","Frederick Douglass escaped from slavery in 1838 and became famous.","The \\emph{Narrative} of Frederick Douglass came out in 1845."],'the newspaper')
N("show the order of two events in Douglass's life",D,"Seven years after his escape, Douglass published his \\emph{Narrative}.",["Douglass was a speaker, a writer and the founder of a newspaper.","Douglass published a book called the \\emph{Narrative}.","The \\emph{North Star} was a newspaper founded by Douglass."],'1838, then 1845: \\emph{seven years after}')
assert 1845-1838==7
K=["A class tested three kinds of bags for carrying books.","A paper bag tore at 6 kg.","A thin plastic bag tore at 9 kg.","A cotton bag did not tear at 20 kg.","Each bag was tested five times."]
N("present the main result of the test",K,"The cotton bag held 20 kg without tearing, more than twice what the other bags could hold.",["Each bag was tested five times by the class.","The class tested bags of paper, plastic and cotton.","A paper bag tears when the load is too heavy."],'which bag was best, and by how much')
N("describe the method of the test",K,"The class loaded three kinds of bags with weight, testing each one five times.",["The cotton bag was the strongest of the three.","The paper bag tore at 6 kg and the plastic bag at 9 kg.","Cotton is a better material for bags than paper."],'\\emph{method}: what they did')
P=["The painter Meta Lund and the painter Ivo Sands are characters in a novel.","Lund paints only at night.","Sands paints only in daylight.","Both paint the same harbor.","Both use very few colors."]
N("point out a similarity between the two characters",P,"Lund and Sands both paint the same harbor, and both use very few colors.",["Lund paints at night, but Sands paints in daylight.","Sands, a painter in a novel, works only in daylight.","Lund and Sands are characters who work at different hours."],'\\emph{both}')
N("contrast the way in which the two characters work",P,"While Lund paints only at night, Sands paints only in daylight.",["Lund and Sands both paint a harbor.","Both painters use very few colors.","Lund is a painter who works at night."],'both people, one difference')
finish('exams/sat/15-99.tex',1599,key=KEY)
