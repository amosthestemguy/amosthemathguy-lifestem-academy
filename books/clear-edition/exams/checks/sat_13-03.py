from _sat import *
g='g'
for s,a in [("I need two things: time and money.",'correct'),("I need: time and money.",'error: \\emph{I need} is not complete'),("He had one wish: rest.",'correct'),("She likes fruit such as: figs.",'error: no colon after \\emph{such as}'),("The answer is: seven.",'error: \\emph{The answer is} is not complete'),("My aunt---a nurse---lives here.",'correct: two dashes'),("My aunt---a nurse, lives here.",'error: the two marks must match'),("It was over: the king had fled.",'correct: the second part explains')]:
    G(f"Correct, or an error? ``{s}''",a)
R(r"Banneker's almanac was full of useful \bl\ the times of sunrise, the phases of the Moon and advice for farmers.",g,'facts:',['facts;','facts.','facts'],'a list after a complete sentence')
R(r"The recipe calls \bl\ flour, water, salt and yeast.",g,'for',['for:','for;','for,'],'no mark between \\emph{for} and its list')
R(r"The team had one rule that no one ever \bl\ write down what you see, not what you expect.",g,'broke:',['broke','broke,','broke, and,'],'the second part gives the rule')
R(r"Two of the walls---the north and the \bl\ older than the rest.",g,'south---are',['south, are','south: are','south are'],'close with the mark that opened')
R(r"The Phoenix, first printed in 1828, was a newspaper in two \bl\ English and Cherokee.",g,'languages:',['languages;','languages.','languages'],'the right side names them')
R(r"The bridge has to stand against \bl\ and earthquakes.",g,'wind, ice, salt',['wind; ice; salt','wind: ice, salt','wind, ice, salt;'],'commas in a short list')
R(r"Something was wrong with the \bl\ it had stopped at the same minute three days in a row.",g,'clock:',['clock','clock,','clock and'],'the second sentence explains the first')
R(r"Emperor penguins---the largest of all living \bl\ hold their breath for more than fifteen minutes.",g,'penguins---can',['penguins, can','penguins can','penguins; can'],'two dashes')
R(r"She packed only what she could \bl\ a coat, a photograph and a jar of seeds.",g,'carry:',['carry;','carry.','carry, and'],'complete sentence, then the list')
R(r"The seven notes of the scale \bl\ C, D, E, F, G, A and B.",g,'are',['are:','are;','are,'],'\\emph{The seven notes of the scale are} is not complete')
R(r"The old maps were wrong about one \bl\ of the lake.",g,'thing: the depth',['thing; the depth','thing. The depth','thing the depth'],'\\emph{the depth of the lake} names the thing')
R(r"Scientists had long asked how the heavy birds could \bl\ the answer, it turned out, was in the shape of the feathers.",g,'fly;',['fly','fly,','fly, and,'],'two sentences')
finish('exams/sat/13-03.tex',133)
