from _sat import *
g='g'
for s,a in [("The cat on the wall.",'fragment: no verb'),("The cat slept.",'complete'),("When the rain stopped.",'fragment: \\emph{when} waits for more'),("Running to catch the last bus.",'fragment: no subject, no main verb'),("After lunch we slept.",'complete'),("A letter that nobody opened.",'fragment: no main verb for \\emph{letter}'),("Although he was tired, he sang.",'complete'),("The players waiting at the gate.",'fragment: \\emph{waiting} is not a main verb')]:
    G(f"Complete sentence or fragment? ``{s}''",a)
R(r"The library, built in 1903 with money from the town, \bl\ open to everyone.",g,'is',['being','to be','having been'],'the library needs a main verb')
R(r"The baker \bl\ at four each morning to light the oven.",g,'rises',['rising','to rise','having risen'],'main verb of \\emph{baker}')
R(r"\bl\ the letter twice, Omar put it back in the box.",g,'Having read',['He read','He had read','Omar was reading'],'a full sentence follows the comma, so the first part must not be one')
R(r"Coral reefs that \bl\ too warm may lose their color.",g,'become',['becoming','to become','having become'],'the clause with \\emph{that} needs a verb')
R(r"Chien-Shiung Wu, whose experiment of 1956 surprised other scientists, \bl\ for many years at Columbia University.",g,'taught',['teaching','who taught','having taught'],'main verb of \\emph{Wu}')
R(r"\bl\ the drum has a narrow middle, the player can squeeze its cords and change the note.",g,'Because',['Therefore,','So','And'],'one part must wait: \\emph{Because} makes it dependent')
R(r"The reason that the lamps failed \bl\ still unknown.",g,'is',['being','which is','to be'],'subject: \\emph{the reason}')
R(r"The first readers of the book, many of them students, \bl\ it from hand to hand.",g,'passed',['passing','and passing','to pass'],'main verb of \\emph{readers}')
R(r"Sharks have no bones. Their skeletons \bl\ of cartilage, the same material that is in the human ear.",g,'are made',['being made','made','which are made'],'\\emph{Their skeletons are made}')
R(r"The road to Lalibela climbs for hours. At the top, where the air is thin and cool, \bl\ the churches, cut deep into the rock.",g,'stand',['standing','to stand','having stood'],'the subject \\emph{the churches} comes after its verb')
R(r"The bird, tired after crossing the whole Gulf in one flight, \bl\ on the first branch that it finds.",g,'lands',['landing','and lands','to land'],'main verb of \\emph{bird}')
R(r"The mapmaker added a note in the corner \bl\ that some of the islands had never been visited.",g,'explaining',['explained','it explained','explains'],'the main verb is \\emph{added}; no second main verb without \\emph{and}')
finish('exams/sat/13-01.tex',131)
