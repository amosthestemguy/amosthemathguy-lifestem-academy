from _sat import *
g='g'
for s,a in [("Lagos, a large city, is on the coast.",'correct'),("Lagos, a large city is on the coast.",'error: close with a second comma'),("The man, that I saw, ran.",'error: \\emph{that I saw} is needed; no commas'),("My mother (a nurse) works at night.",'correct'),("Her book, however, sold well.",'correct'),("The poet, Phillis Wheatley wrote it.",'error: no comma, the name is needed'),("Dogs that bark at night annoy us.",'correct: needed words'),("The lake---deep and cold---froze.",'correct')]:
    G(f"Correct, or an error? ``{s}''",a)
R(r"Uluru, a giant red rock in \bl\ is sacred to the Anangu people.",g,'Australia,',['Australia','Australia---','Australia:'],'comma before, comma after')
R(r"The physicist \bl\ sent a radio signal through a wall in 1895.",g,'Jagadish Chandra Bose',['Jagadish Chandra Bose,',', Jagadish Chandra Bose,','Jagadish Chandra Bose:'],'the name tells which physicist')
R(r"The Phoenix (its first issue came out in \bl\ was printed in Cherokee and in English.",g,'1828)',['1828','1828,','1828---'],'parentheses come in pairs')
R(r"People \bl\ often sleep badly.",g,'who drink coffee at night',[', who drink coffee at night,','who drink coffee at night,',', who drink coffee at night'],'which people? needed')
R(r"The mold that Fleming noticed in \bl\ would change medicine.",g,'1928',['1928,','1928;','1928:'],'subject and verb must not be cut apart')
R(r"The oldest part of the wall---nearly eleven meters \bl\ no mortar at all.",g,'high---has',['high, has','high has','high; has'],'dash with dash')
R(r"Sir John's youngest \bl\ to leave the village.",g,'daughter, Alice, was the first',['daughter, Alice was the first','daughter Alice, was the first','daughter; Alice, was the first'],'he has one youngest daughter, so the name is extra')
R(r"The seeds are packed in \bl\ hold about 500 seeds each.",g,'envelopes that',['envelopes, that','envelopes that,','envelopes; that'],'no comma before a needed \\emph{that}')
R(r"The storm passed in the night, \bl\ roofs and broken boats behind it.",g,'leaving torn',['it left torn','and leaving torn','; leaving torn'],'extra words at the end; a new sentence would be a splice')
R(r"Ibn al-Haytham, who was born in \bl\ that light travels from an object to the eye.",g,'Basra, argued',['Basra argued','Basra; argued','Basra, and argued'],'close the extra words, then the main verb')
R(r"The bridge, \bl\ finished in 1883, was crossed that day by thousands of people.",g,'which was',['it was','that was','was'],'an extra clause begins with \\emph{which}, not \\emph{that}')
R(r"It was the smallest of the \bl\ that saved the crew.",g,'boats',['boats,','boats:','boats;'],'\\emph{It was \\ldots\\ that} belongs together')
finish('exams/sat/13-04.tex',134)
