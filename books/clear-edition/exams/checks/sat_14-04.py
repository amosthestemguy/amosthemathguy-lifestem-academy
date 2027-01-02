from _sat import *
g='g'
for s,a in [("the wings of the bird","the bird's wings"),("the wings of the birds","the birds' wings"),("the shoes of the men","the men's shoes"),("the work of the teachers","the teachers' work"),("the roof of the house","the house's roof"),("the voices of the children","the children's voices")]:
    G(f"Write with an apostrophe: {s}.",a)
G("Correct, or an error? ``Three dog's ran past.''",'error: \\emph{dogs}, a plural');G("Correct, or an error? ``The dogs' owner ran past.''",'correct: one owner, more than one dog')
R(r"The \bl\ were left open all night.",g,'windows',["window's","windows'","windows's"],'a plural that owns nothing')
R(r"One \bl\ can carry hundreds of songs in her memory.",g,"village's singer",["villages singer","villages' singer","village singer's"],'the singer of one village')
R(r"The museum keeps the \bl\ in a dark room, because light would fade them.",g,"artist's drawings",["artists drawings","artist's drawing's","artists' drawings'"],'the drawings of the artist')
R(r"Both \bl\ were damaged in the storm.",g,"boats' engines",["boat's engine's","boats engines","boats' engine's"],'the engines of both boats')
R(r"The \bl\ playground was built by parents.",g,"children's",["childrens'","childrens","childrens's"],'the owner is \\emph{children}')
R(r"Tharp turned thousands of depth \bl\ into a map of the ocean floor.",g,'measurements',["measurement's","measurements'","measurement"],'plural, no owner')
R(r"A tardigrade's eight \bl\ end in tiny claws.",g,'legs',["leg's","legs'","leg"],'plural, no owner')
R(r"Two of the \bl\ cover the whole floor of the room.",g,"weaver's carpets",["weavers carpets'","weaver's carpet's","weavers' carpet"],'the carpets of the weaver')
R(r"The \bl\ meet each spring to decide when to open the canal.",g,"farmers' leaders",["farmer's leader's","farmers leaders","farmers' leaders'"],'the leaders of the farmers; they \\emph{meet}, so plural')
R(r"In a single \bl\ time, the sand had covered the road again.",g,"week's",['weeks',"weeks'","weeks's"],'the time of one week')
R(r"The \bl\ songs change a little from year to year, and all the males in one area learn the new song.",g,"whales'",["whales","whale","whales's"],'the songs of the whales; \\emph{all the males}')
R(r"The judges read each of the \bl\ twice.",g,"students' essays",["student's essay's","students essays'","students essay's"],'the essays of the students')
finish('exams/sat/14-04.tex',144)
