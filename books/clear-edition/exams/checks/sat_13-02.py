from _sat import *
g='g'
for s,a in [("It rained, we stayed.",'error: comma splice'),("It rained, so we stayed.",'correct'),("It rained; we stayed.",'correct'),("It rained we stayed.",'error: run-on'),("I called; but no one came.",'error: use a comma before \\emph{but}'),("He sat down and wrote.",'correct: one subject, two verbs'),("It was late, therefore, we left.",'error: use a semicolon before \\emph{therefore}'),("When it rained, we stayed.",'correct')]:
    G(f"Correct, or an error? ``{s}''",a)
R(r"The desert is hot by \bl\ it can be freezing at night.",g,'day, but',['day','day,','day but,'],'two sentences: comma + \\emph{but}')
R(r"An octopus has no \bl\ it can slip through a gap not much wider than its eye.",g,'bones; therefore,',['bones, therefore,','bones therefore','bones, therefore'],'semicolon before \\emph{therefore}, comma after it')
R(r"Hurston collected folk tales in \bl\ published them in a book called \emph{Mules and Men}.",g,'Florida and',['Florida; and','Florida, and she','Florida. And'],'one subject, two verbs: no mark')
R(r"The first tower \bl\ the second, built on rock, still stands.",g,'fell;',['fell,','fell','fell, however'],'two sentences')
R(r"The glass was too thick at the \bl\ light could not pass through it.",g,'center, so',['center so,','center,','center'],'comma before \\emph{so}')
R(r"Quipus were not \bl\ they held numbers in knots.",g,'decorations;',['decorations,','decorations','decorations, which'],'two complete sentences')
R(r"Many visitors come for the \bl\ stay for the people.",g,'mountains but',['mountains; but','mountains. But','mountains, but they,'],'one subject, two verbs')
R(r"\bl\ the bark of the baobab is cut away, the tree can grow it back.",g,'When',['Often','However,','In fact,'],'the first part must wait')
R(r"Seeds in the vault are kept at $-18\,^\circ$C. If the power \bl\ the frozen ground would keep them cold for some time.",g,'failed,',['failed;','failed.','failed, and'],'the \\emph{if} part is dependent: comma only')
R(r"Colvin was fifteen when she refused to give up her seat. Few newspapers wrote about \bl\ nine months later, when Rosa Parks did the same, the whole country heard.",g,'her;',['her','her,','her, however'],'two sentences')
R(r"The committee met on Monday. It read the \bl\ then it asked for more time.",g,'report;',['report,','report','report, and,'],'\\emph{then} does not join sentences')
R(r"The path was not on any \bl\ people had walked it for so long that the grass no longer grew.",g,'map, yet',['map yet,','map','map,'],'\\emph{yet} is a short joining word: comma before it')
finish('exams/sat/13-02.tex',132)
