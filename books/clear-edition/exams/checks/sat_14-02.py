from _sat import *
g='g'
for s,a in [("Last year she (win, won) a prize.",'won'),("He (lives, has lived) here since 2015.",'has lived'),("Every day the bus (stops, stopped) here.",'stops'),("The bus (left, had left) before we came.",'had left'),("Next week they (sail, will sail) home.",'will sail'),("Water (boils, boiled) when it is heated enough.",'boils'),("By 1900 the town (doubled, had doubled) in size.",'had doubled'),("So far, nobody (answered, has answered).",'has answered')]:
    G("Choose the verb: ``"+s.replace('(','(\\emph{').replace(')','})')+"''",a)
R(r"In 1880 the town built a clock tower. The clock \bl\ the hours until 1932, when it was sold.",g,'struck',['strikes','will strike','has struck'],'until 1932: past')
R(r"The bat sends out a sound and \bl\ to the echo.",g,'listens',['listened','listening','had listened'],'\\emph{sends \\ldots\\ and listens}')
R(r"Before Braille came to the school, its students \bl\ large raised letters that were slow to feel.",g,'had read',['read by','have read','will read'],'before another past event')
R(r"The machine weighs each apple, \bl\ it by size, and drops it into a box.",g,'sorts',['sorted','sorting','to sort'],'three equal verbs: weighs, sorts, drops')
R(r"Since the vault opened in 2008, more than a million seed samples \bl\ there.",g,'have arrived',['arrive','had arrived','will arrive'],'\\emph{since}: present perfect')
R(r"Ship captains in the 1800s feared the reef. Many boats \bl\ on it before the lighthouse was built.",g,'had been lost',['are lost','will be lost','have been lost'],'before the lighthouse, which is already past')
R(r"The volcano threw dust high into the air, \bl\ sunsets around the world.",g,'coloring',['colored','it colored','colors'],'no \\emph{and}: use the \\emph{-ing} form')
R(r"In the last chapter the old man \bl\ the boat to the boy and walks away without a word.",g,'gives',['gave','had given','will have given'],'a book in the present; \\emph{walks}')
R(r"The engineers met every morning \bl\ the plans for the day.",g,'to discuss',['discussed','they discussed','discuss'],'purpose: \\emph{to} + verb')
R(r"If the ice keeps melting at this speed, the harbor \bl\ open all winter by 2050.",g,'will be',['was','had been','has been'],'\\emph{by 2050}: future')
R(r"Ibn al-Haytham showed that we see because light \bl\ from objects to our eyes.",g,'travels',['had traveled','was traveling','traveling'],'a fact that is always true')
R(r"The students planted the garden in March. By June they \bl\ enough beans to feed the whole school.",g,'had grown',['have grown','grow','will grow'],'before June, in the past')
finish('exams/sat/14-02.tex',142)
