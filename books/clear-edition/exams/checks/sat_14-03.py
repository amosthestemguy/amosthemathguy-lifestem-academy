from _sat import *
g='g'
for s,a in [("The cat washed (its, it's) face.",'its'),("(Its, It's) going to rain.","It's"),("The teams lost (its, their) maps.",'their'),("(Whose, Who's) coat is on the chair?",'Whose'),("(Their, They're) late again.","They're"),("The school painted (its, their) gate.",'its'),("The man (who, whom) spoke is my uncle.",'who'),("Each boy brought (his, their) own cup (formal).",'his')][:7]:
    G("Choose the word: ``"+s.replace('(','(\\emph{').replace(')','})')+"''",a)
G("Choose the word: ``The girl (\\emph{who, whom}) I saw was running.''",'whom')
R(r"A baobab can store so much water that \bl\ trunk swells after the rains.",g,'its',["it's",'their','they\'re'],'the trunk of one baobab')
R(r"The Yoruba drummer changes the note by squeezing the cords, which run from one end of the drum to the other. The player holds \bl\ under the arm.",g,'the drum',['it','them','that'],'\\emph{it} could be the note or the drum; \\emph{them} would be the cords')
R(r"The students \bl\ projects won were invited to the capital.",g,'whose',["who's",'which','who'],'the projects of the students')
R(r"The walls of the new house are thicker than \bl\ of the old one.",g,'those',['that','it','them'],'\\emph{those} = the walls')
R(r"The committee published \bl\ report a year late.",g,'its',['their',"it's",'they\'re'],'one committee')
R(r"Lovelace, \bl\ the machine was only an idea on paper, could still see what it might do.",g,'for whom',['for who','whom','who'],'\\emph{for her}: for whom')
R(r"When honeybees find a good place for a new nest, \bl\ return and dance.",g,'they',['it','one','he or she'],'\\emph{honeybees}: plural')
R(r"The climate of the coast is milder than \bl\ of the hills.",g,'that',['those','it','this'],'\\emph{that} = the climate')
R(r"Phillis Wheatley and Benjamin Banneker both used \bl\ skill to speak against slavery.",g,'their',['its','his','there'],'two people')
R(r"Few paintings are as well known as this one, yet \bl\ painter died poor.",g,'its',["it's",'their','whose'],'the painter of this one')
R(r"The ship and \bl\ crew were never seen again.",g,'its',["it's",'their','there'],'the crew of the ship')
R(r"Anyone \bl\ wants to join the choir may come on Friday.",g,'who',['whom','whose','which'],'\\emph{he or she wants}: who')
finish('exams/sat/14-03.tex',143)
