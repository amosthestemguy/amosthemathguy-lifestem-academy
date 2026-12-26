from _sat import *
g='g'
for s,a in [("The man on the bus, smiled.",'error: no comma between subject and verb'),("I like tea, bread, and jam.",'correct'),("She asked where the station was.",'correct'),("She asked where was the station?",'error: \\emph{She asked where the station was.}'),("A cup of: tea is hot.",'error: no mark after \\emph{of}'),("He knows, that you are here.",'error: no comma before \\emph{that}'),("Where does the road end?",'correct'),("Tom, my friend; came late.",'error: two commas, not a semicolon')]:
    G(f"Correct, or an error? ``{s}''",a)
R(r"The first person to read the message \bl\ a clerk in a small office.",g,'was',[', was',': was','---was'],'subject, then verb')
R(r"The museum has rooms for \bl\ from every part of the island.",g,'masks, drums, and cloth',['masks, drums, and, cloth','masks; drums, and cloth','masks, drums, and cloth,'],'commas between the parts only')
R(r"Nobody knows who built the stone \bl",g,'circle.',['circle?','circle,','circle;'],'a statement about a question')
R(r"The committee chose members from Quito, \bl\ and Nairobi, Kenya.",g,'Ecuador; Hanoi, Vietnam;',['Ecuador, Hanoi, Vietnam,','Ecuador; Hanoi; Vietnam;','Ecuador, Hanoi; Vietnam,'],'semicolons between parts that hold commas')
R(r"The scientists \bl\ why the lake had turned pink.",g,'wondered',['wondered,','wondered:','wondered;'],'verb and object')
R(r"What gives a violin its \bl\ The wood, the shape and the varnish all play a part.",g,'sound?',['sound.','sound,','sound:'],'a direct question; the answer follows')
R(r"The gold in the cracks of the bowl shows \bl\ was once broken.",g,'that it',[', that it','that, it',': that it'],'no mark before or after this \\emph{that}')
R(r"Workers cut the channel with \bl\ and the strength of their arms.",g,'picks, shovels,',['picks; shovels;','picks, shovels:','picks: shovels,'],'a plain list of three')
R(r"Farmers in the hills grow \bl\ on steps cut into the slope.",g,'rice',['rice,','rice;','rice:'],'nothing is extra')
R(r"One question remained. How had so few people moved so many \bl",g,'stones?',['stones.','stones;','stones,'],'helper verb \\emph{had} before the subject')
R(r"The guide showed us a loom from the 1700s, \bl\ and a letter that the owner never sent.",g,'a chair with three legs,',['a chair, with three, legs','a chair with three legs;','a chair with: three legs,'],'three things, commas between')
R(r"The smell of rain on dry ground \bl\ partly from an oil that plants give off.",g,'comes',[', comes','; comes',': comes'],'long subject, then its verb: no mark')
finish('exams/sat/13-05.tex',135)
