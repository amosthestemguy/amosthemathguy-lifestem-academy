from _sat import *
g='g'
for s,a in [("The price of the shoes (is, are) high.",'is'),("The birds on the roof (sings, sing).",'sing'),("Each of the doors (is, are) locked.",'is'),("Salt and pepper (is, are) on the table.",'are'),("There (was, were) three chairs left.",'were'),("The coach, with her team, (has, have) come.",'has'),("Neither of the answers (is, are) right.",'is'),("Few of the seats (was, were) empty.",'were')]:
    G("Choose the verb: ``"+s.replace('(','(\\emph{').replace(')','})')+"''",a)
R(r"The leaves of the baobab \bl\ eaten as a vegetable in many parts of Africa.",g,'are',['is','has been','was'],'\\emph{the leaves are}')
R(r"A list of the prizes that the children won \bl\ on the wall.",g,'hangs',['hang','are hanging','have hung'],'\\emph{a list hangs}')
R(r"The sound of the waves \bl\ the baby to sleep every night.",g,'puts',['were putting','have put','are putting'],'\\emph{the sound puts}')
R(r"Every tower and every wall in the old city \bl\ been measured by the students.",g,'has',['have','are','were'],'\\emph{every} is singular')
R(r"Among the treasures in the tomb \bl\ a small wooden comb.",g,'was',['were','are','have been'],'\\emph{a comb was}')
R(r"The scientist whose papers fill these boxes \bl\ never given a prize.",g,'was',['were','have been','are'],'\\emph{the scientist was}')
R(r"Neither the captain nor the sailors \bl\ the rock in the fog.",g,'see',['sees','has seen','is seeing'],'the nearer subject is \\emph{the sailors}')
R(r"The ability of tardigrades to live without water for years \bl\ scientists who study medicine storage.",g,'interests',['interest','are interesting','have interested'],'\\emph{the ability interests}')
R(r"The number of languages spoken in the valley \bl\ surprised visitors for a long time.",g,'has',['have','are','were'],'\\emph{the number has}')
R(r"Workers from the north, together with one engineer from the coast, \bl\ the tunnel in a year.",g,'have finished',['has finished','finishes','is finishing'],'\\emph{workers have}; \\emph{together with} does not count')
R(r"What the old diaries tell us about daily life \bl\ often more useful than what the kings wrote.",g,'is',['are','were','have been'],'the subject is a whole clause: singular')
R(r"Beneath the ice of Antarctica \bl\ hundreds of lakes that no one has ever seen.",g,'lie',['lies','is lying','has lain'],'\\emph{hundreds of lakes lie}')
finish('exams/sat/14-01.tex',141)
