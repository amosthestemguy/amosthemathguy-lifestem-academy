# Makes karamazov.js, long chosen parts of The Brothers Karamazov by Fyodor Dostoevsky (1821-1881), first printed in 1879 and 1880, for readers of 17 and 18.
# python3 karamazov.py <folder with 28054.txt>
#   28054 The Brothers Karamazov, Project Gutenberg: the English of Constance Garnett (1861-1946), printed in 1912, in the public domain.
# Taken out without a mark: the book and chapter headings, the marks for italics, and the numbers of the translator's footnotes. Broken hyphens are mended.
# Every cut inside a paragraph is marked " . . . ". A line with only ". . ." means that whole paragraphs are left out there. Between a part and a summary there is no extra mark. Very long paragraphs are divided. No word of the translation is added or changed: the script stops if a kept piece is not in the raw text.
# A piece with the label "Our summary" is our own writing. It tells what happens in the chapters that are left out.
# Cut for length, mostly: the book is about 350,000 words, and we give about 65,000. Left out on purpose: the cruelties to children that Ivan tells; the story of Lizaveta, a helpless woman who was wronged; Fyodor's lewd talk; beatings, and the details of the murder; how Smerdyakov died, and other talk of suicide; the cruel trick on the dog; damning and oaths; lines against Jews (above all in chapter 11.3), Turks, Poles, Chinese people and Native Americans; and sweeping words against Catholics, Jesuits and Freemasons that do not belong to the argument.
# Order: parts 1 to 43 tell the story in order. Part 44 is one early scene kept back for week 23.
# "= title" starts a part. "3.8 1 6-16" means Book 3, chapter 8, paragraphs 1 and 6 to 16 (the Epilogue is 12.15 to 12.17). The lines below it work on those paragraphs: "x ~ y" cuts from the words x to the words y, "x" alone cuts x, "@ x" keeps only from x on, "! x" cuts from x to the end. "> " is our summary.
import re,json,sys,os
CUT='''= A father and his first son
1.1 1-2
How it came to pass that an heiress ~ appeal to his senses.
> The marriage is unhappy. She leaves him, and leaves her three-year-old boy, Dmitri, behind. Dmitri’s short name is Mitya. Later she dies in Petersburg.
1.1 4
@ Fyodor Pavlovitch was drunk when he heard
1.2 1 4
While he was wearying every one ~ sink of debauchery,
= Two more sons
> He marries again, a gentle orphan of sixteen named Sofya, and he treats her cruelly. She gives him two sons, Ivan and Alexey. Alexey is called Alyosha. She dies when Alyosha is in his fourth year, and the father forgets these boys as well. Grigory, the servant, feeds them in his cottage until an old lady takes them away. A good man brings them up.
1.3 7
@ Of the elder, Ivan, I will only say
Ivan used to declare afterwards ~ student of natural science.
> Now Ivan is almost twenty-four. He has written an article about the Church, and nobody can tell whether he believes in God or is laughing at those who do.
1.3 8
It seemed strange on the face of it ~ ask him for it. And here
This last fact was a special ~ in acquirements.
= Alyosha
1.4 1-2
I have mentioned already, by the way, that
Coming at twenty to his father’s house ~ for any one before.
He had one characteristic ~ but was never first.
^ In his childhood and youth he was by no means
1.4 6 8
! Alyosha showed no particular emotion
On his arrival in the town ~ unusually thoughtful.
1.4 10-13
Do you know that near one monastery ~ I admit it....
Il faudrait les inventer, those hooks, on purpose for me alone, for,
1.4 14
@ I feel that you’re the only creature
1.4 15
= What is an elder?
1.5 1-3
I shall be told, perhaps, that red cheeks ~ mysticism; but
Though these young men unhappily fail ~ swift achievement.
For socialism is not merely ~ heaven on earth.
I must digress ~ in a few words.
It is maintained that it existed ~ innovation in Russia.
When and how it was introduced ~ I cannot say.
1.5 4 7
This institution of elders is not founded ~ between him and them.
= Women who have faith
> The family quarrel over money grows so bitter that someone proposes a meeting in the cell of Father Zossima. On that morning the elder first goes out to a crowd of poor women at the gate.
2.3 8-23
2.3 28-31 35-54
= Why is such a man alive?
> In the cell the father plays the fool and shames everyone. The others talk of Ivan’s article. Dmitri comes in late, twenty-eight years old, strong, with a restless face. Then Miüsov, a cousin of Dmitri’s mother, says he will tell them a story about Ivan.
2.6 11-25
even cannibalism.
> Then the father accuses Dmitri. He says that Dmitri owes him money, that he has left Katerina, the proud young lady to whom he is engaged, and that he runs after another woman, Grushenka. The old man wants Grushenka for himself.
2.6 34-36
, dragged him out into the street and beat him publicly,
Now you reproach me for having a weakness ~ profligate son! Gentlemen,
But as he has just this minute insulted ~ though he is my father....
2.6 39-41 45 50-52
= The elder sends Alyosha away
2.7 1-9
> On the path Alyosha meets Rakitin, a clever and jealous student who does not believe in much. Rakitin asks why the old man bowed. “There’ll be a crime in your family,” he says in effect, “between your brothers and your rich old father.” Alyosha admits that he has felt the same fear.
= The heart of Dmitri
> That afternoon Dmitri stops Alyosha in a garden. He is crying, and he quotes poetry.
3.3 41 43
And whenever I’ve happened ~ upon it. And in
3.3 47
@ Beauty is a terrible and awful thing!
Beauty! I can’t endure the thought ~ beauty is found in Sodom. Did you know that secret?
But a man always talks of his own ache. Listen, now to come to facts.
> Then come the facts. When he was an officer, Katerina’s father, a colonel, lost public money and faced ruin. Proud Katerina came alone to Dmitri to ask for four thousand five hundred roubles. He had her in his power, and he was tempted to shame her. He gave her the money, bowed, and let her go. She bowed to the ground before him. Later she became rich and offered to marry him. She wants, he says, to save him. But now he loves Grushenka.
3.5 29
Now what do you think you’re going to her ~ where is the money?’”
3.5 30 34-41
> Their father has three thousand roubles in an envelope, tied with a ribbon. They are for Grushenka, if she will come to him. Only one other person knows where the envelope is: the servant Smerdyakov.
= The servant Smerdyakov
> A great wrong was once done to a helpless woman in the town, and she died after her child was born. People said that Fyodor Karamazov was the father. He denied it, but it amused him. The child is Smerdyakov. Grigory and his wife brought him up.
3.6 12-16
In his childhood he was very fond ~ sulked there for a week.
You grew from the mildew in the bath-house.
and gave the boy a violent slap ~ slap without a word, but
Fyodor Pavlovitch strictly forbade Grigory ~ taught anything whatever for a time, too.
> He is trained in Moscow as a cook. He is about twenty-four now, and he is never thanked as a son or a brother.
3.6 31-32
The great thing was ~ honesty.
A physiognomist studying his face ~ called “Contemplation.”
= Over the brandy
> Alyosha finds his father and Ivan at the table. The old man is drinking.
3.8 21-44 46-52
Well, your monastery may stand then ~ ordained by the Almighty Himself.
> Suddenly Dmitri bursts in. He thinks that Grushenka is hidden in the house. He knocks down old Grigory, then his father, and he shouts that he will come back and kill him. When he has gone, Ivan whispers to Alyosha.
3.9 33-37
Damn it all,
It wouldn’t take much to do for Æsop, would it?
3.11 42
@ The agitation in his heart passed
= Father Zossima’s teaching
> The next day the old man is very weak. The monks gather round him, and he speaks to them for the last time.
4.1 3-5
let not strangers draw away the flock, for if ~ draw away your flock.
= Six against one
4.3 3 9-18
Some even had those high boots ~ love to wear.
Alyosha had never from his Moscow days ~ ten and eleven too.
4.3 27-45
Alyosha’s finger had been badly bitten to the bone, close to the nail; it began to bleed.
= The captain
> Katerina tells Alyosha that Dmitri once dragged a poor captain, Snegiryov, out of a tavern by his beard. She is ashamed for Dmitri, and she asks Alyosha to take the captain two hundred roubles. Alyosha finds the family in one small room: the captain, his wife, who is not well in her mind, a daughter who cannot walk, a daughter who studies, and the boy who bit his finger. The boy’s name is Ilusha. The captain takes Alyosha outside, and they walk.
4.7 3 9-10 13-16
Well, there’s no talking in our mansion ~ turned it off like that.
Next day I got drunk to forget ~ I don’t remember about Ilusha, though
4.7 20-29
That same brother of mine, Dmitri, has insulted ~ similar in its cruelty, I mean.
Doctor Herzenstube came to me ~ and without water?
She came to us for the summer ~ puts mamma to bed.
And mamma is capricious and tearful and insane!
4.7 33-45
= In the tavern
> Alyosha has another tie to the world now. Lise, the merry daughter of Madame Hohlakov, who cannot walk, has written to say that she loves him, and they hope to marry when they are old enough. He goes to look for Dmitri. Ivan sees him from the window of a tavern and calls him in.
5.3 2-7 9-19
You said that so well and I am awfully glad that you have such a longing for life,
Some driveling consumptive moralists ~ why is it base?
It’s not a matter of intellect ~ stomach.
One longs to love with one’s inside, with one’s stomach.
5.3 20
5.3 53-63 67-68
In this stinking tavern, for instance, here,
S’il n’existait pas Dieu, il faudrait l’inventer.
of such a savage, vicious beast as man
And I won’t go through all the axioms ~ And so I omit all the hypotheses.
= Rebellion: Ivan’s case
5.4 1-3
he took him into his bed, held him in his arms ~ from some awful disease.
Besides, there is suffering and suffering ~ But enough of that.
I knew a criminal in prison ~ made great friends with him....
5.4 6-9
@ You see, I am fond of collecting certain facts
! The Turks, of course
> Then Ivan tells true stories from the newspapers of his day, about cruelty to children. We leave the stories out. In one of them a little girl of five, whose own parents hurt her, prays alone in the dark.
5.4 11
@ Do you understand why this infamy must be
, damn them, and the devil take them all
5.4 12
> He tells one more, about a child killed by a cruel master, and he asks what such a man deserves. In his anger Alyosha says, “To be shot.” Ivan is delighted: even the gentle monk has said it. But Alyosha knows at once that his own answer was wrong.
5.4 16-23
or I will destroy myself
, but you see he didn’t grow up, he was torn to pieces by the dogs, at eight years old
who threw her child to the dogs
in its stinking outhouse,
who threw her son to the dogs
5.4 24-33
= The Grand Inquisitor: He comes
> The poem is set in Spain, in the city of Seville, in the 1500s, when people could be burned to death for what they believed. For fifteen centuries, Ivan says, people have prayed for Christ to come. The words “He” and “Thou,” with capitals, mean Christ, although Ivan never says the name.
5.5 6-9
, and there where the flames were crackling round the heretics
burnt by the cardinal, the Grand Inquisitor, in a magnificent ~ whole population of Seville.
5.5 12-13 15-18
One may say it is the most fundamental ~ works of their theologians.
If it were possible to imagine simply for the sake ~ wise and mighty spirit in the wilderness?
= The Grand Inquisitor: bread
5.5 19-20
But dost Thou know that for the sake of that earthly bread ~ feed them in Thy name, declaring falsely that it is in Thy name.
For the sake of common worship ~ before idols just the same.
Behold what Thou didst further. And all again in the name of freedom!
Without a stable conception ~ bread in abundance.
They will cry aloud at last ~ unanswerable problems.
= The Grand Inquisitor: miracle and power
5.5 21-22
Oh, Thou didst know then that in taking one step ~ would have rejoiced.
And as man cannot bear ~ heretic and infidel.
They are little children rioting ~ always avenges it on itself.
The great prophet tells in vision ~ from their hearts.
We took from him Rome and the sword ~ happiness of man.
There have been many great nations ~ universal unity.
Oh, ages are yet to come ~ happiness will come for men.
And besides, how many of those elect ~ under Thy freedom.
Freedom, free thought and science ~ save us from ourselves!”
We shall allow or forbid them to live ~ gladly and cheerfully.
We are told that the harlot ~ her loathsome body. But then
= The answer
5.5 23-25
—those are the worst of the Catholics, the Inquisitors, the Jesuits!...
When have they been seen? ~ perhaps.
5.5 28-30
A precious admission ~ material gain?
all those who desire nothing but filthy material gain—if there’s only
that it was not for such geese ~ harmony.
! And note, the deception
5.5 31-36
“You are perhaps a Mason yourself!” broke suddenly from Alyosha.
5.5 37-55
Surely you don’t suppose I am going ~ no business of mine.
No, that’s just what you are going away for, to join them ... if not, you will kill yourself, you can’t endure it!
To sink into debauchery, to
And Mitya’s version isn’t bad.
= Ivan goes away
> That night Ivan finds Smerdyakov waiting for him at the gate. The servant speaks softly. He says he feels a long fit coming tomorrow. Grigory will be ill and asleep. Dmitri knows about the money, and he knows the secret knocks that will make the old man open the door. Ivan is angry.
5.6 48-49 52 54-67
> The next morning the father asks Ivan to stop at Tchermashnya, a village near by, to see to the sale of some trees. Ivan says that he does not know if he will.
5.7 24-31 39-40
They reached Volovya station. ~ over the journey of twelve versts to Tchermashnya.
> That same day Smerdyakov falls down the cellar steps in a fit. Grigory is ill in bed. The old man locks himself in alone, and he waits for Grushenka to knock.
= The brother who died young
> Meanwhile Alyosha has run back to the monastery. Father Zossima tells his friends the story of his own life, and later Alyosha writes it down. These are the old man’s words.
6.1 20-26 28-30 32-34 38 40-45
! He was a good scholar who had gained distinction
We had four servants, all serfs. ~ take her place.
6.1 48-49
@ But even before I learned to read
A youth came out into the middle ~ scarcely carry it.
The camels at that time ~ that sacred tale without tears.
Afterwards I heard the words ~ for My sake.’”
= The duel
6.2 2-4
Drunkenness, debauchery and devilry were what we almost prided ourselves on.
> He admires a young lady, and then he finds that she has married another man. His pride is hurt. He insults the husband before many people and makes him fight a duel, a fight with pistols by fixed rules.
6.2 9-12 16-32 38-39 41-42 52 58-61
, so that it was covered with blood
= The visitor at night
> A rich and respected man, about fifty, begins to visit the young officer in the evenings. At last he tells his secret. Fourteen years before, he killed a woman who would not marry him. A servant was blamed, and that servant fell ill and died. Since then the man has done much good, and he has a loving wife and children, and he has no peace.
6.2 103-105 110-119 122 124 126-128
> Late that night the man comes back, sits for two minutes, embraces him, and says, “Remember how I came to you a second time.” The next day is his birthday.
6.2 147-148
> Nobody believes him. People say that he has lost his mind. A few days later he falls ill.
6.2 154-155 157-161
If I had killed you, I should have been ruined ~ revenge myself on you for everything.
> A week later he dies. The young officer leaves the army and becomes a monk. He is the Father Zossima we know.
= What the elder believed
6.3 31-33
Man, do not pride yourself ~ every one of us!
Father Anfim taught me ~ nature of the man.
6.3 35 37 39
! If, after your kiss
6.3 44
! Such a one, having left
6.3 48
> His body is laid in the church, and the monks and the people of the town wait for a wonder from God.
= The great test
> People had believed that the body of a holy man would not decay like other bodies. But Father Zossima’s body begins to decay on the very first day, sooner than anyone expected. Some monks are ashamed. Some are secretly glad, for they had envied him. An old monk named Ferapont, who fasts very hard and loves nobody, comes and shouts against the dead man. Father Païssy, who loved him, sees Alyosha going out.
7.1 50-55
7.2 1
! If the question is asked
7.2 4-7
@ But it was justice, justice, he thirsted for
That was why Alyosha’s heart was bleeding ~ at this fatal and obscure moment.
7.2 12 14 17-23
Can you really be so upset ~ to stink?
Damn it all!
= An onion
> Rakitin takes him to the house of Grushenka. He hopes to see Alyosha do wrong, and Grushenka has promised him money for bringing him. She is twenty-two. When she was seventeen an officer promised to marry her and left her. An old merchant took her in, and people speak badly of her. She has meant to make the good boy do wrong, and then to laugh at him.
7.3 70-74 76 79 82
, sitting on his knee like this at such a moment
slipped off his knee and
7.3 93-94 96 99 103-104
@ And now that man who wronged me has come
I would fling myself on the floor ~ to pieces.
! It took my breath away
and she won’t take a knife with her. She won’t!
> Rakitin makes an ugly joke about Grushenka.
7.3 117-120 122
, not only with a shameful love
7.3 126 130
= Cana of Galilee
7.4 1-30
“So the smell must have become ~ miserable or indignant.
No, she has not taken the knife ~ too heavy for men to bear.
= In the dark garden
> While this is happening, Dmitri is running about like a madman. He cannot ask Grushenka to be his wife until he has paid back the three thousand roubles that he took from Katerina. Nobody will lend him the money. In the evening he goes to Grushenka’s house, and she is not there. He is sure that she has gone to his father. A brass pestle, a heavy kitchen tool, is lying on a table. He snatches it up and runs.
8.4 2-3 5-6 8 10-11 13-22
, apparently the very place, where ~ occurred to him, “surely I can.”
! At that very moment Grigory
> Here Dostoevsky stops. He does not say what happened at the window. He says only that old Grigory woke up, came out, and saw a man running in the dark. Grigory caught him by the leg at the fence and cried, “Parricide!” It means a man who kills his own father. Dmitri struck him with the pestle, and the old man fell. Dmitri bent over him. He could not tell if Grigory was alive, and he ran.
= Mokroe: the arrest
> Dmitri learns that Grushenka has gone to the village of Mokroe, to the officer who left her five years before. Suddenly he has a great deal of money in his hands, and nobody knows from where. He buys wine and food, and he drives after her through the night to see her one last time. But the officer has turned out to be a cheat who only wants her money. Now she knows that she loves Dmitri. There is music and too much wine. Late in the night the two of them talk.
8.8 109-110 112-115 117 119-120
, pressing her in his arms
I won’t be your mistress, I’ll be faithful to you, I’ll be your slave,
Take her her money and love me.... Don’t love her ~ needle....
I was holding you and kissing you, nestling close to you.
8.8 122 124-128 130 132 136-137
= Not guilty of that blood
9.3 1-2 4 8-10 13-18 22
> The questions go on for hours, and the facts are black against him. His father has been killed in his room. The envelope lies on the floor, torn and empty, and the three thousand roubles are gone. Dmitri had blood on his hands. He had said before many people that he would kill the old man. He had money that night, and he will not say where he got it. Smerdyakov, it seems, lay sick in a fit all night. At last Dmitri tells his secret. It shames him more than anything else.
9.7 1 3 5 9 13
Damn five o’clock on the same day and my own confession! That’s nothing to do with it now!
damned
9.7 36
= The babe
> They do not believe him. Then Grushenka is questioned.
9.8 44-47 51-67
> They take him to prison to wait for his trial.
= Kolya and the lost dog
> Two months go by. It is a cold November. Ilusha, the boy who bit Alyosha’s finger, is very ill in his chest. Alyosha has made peace among the schoolboys, and he brings them to see the sick boy every day. One boy has not come: Kolya Krassotkin, almost fourteen, clever and proud. He is the boy whom Ilusha hurt with a penknife. Now he stands outside in the snow with a dog named Perezvon, and he has asked Alyosha to come out to him.
10.4 3-4 7-8 10-13
He had abandoned his cassock ~ quite handsome.
I am teaching him, developing him ~ Let us get to the point, though.
! He told him to take a piece of bread
> The trick was to give a hungry dog something that would hurt it. The dog, Zhutchka, cried out and ran away, and she has not been seen since.
10.4 13-14 17-18 20-21 27-28
@ That was Ilusha’s own account of it
‘Tell Krassotkin from me,’ he cried ~ smoke it out of him.’
, and if Ilusha dies, he will ~ at him now.
= The dog comes back
> Alyosha tells Kolya that finding Zhutchka would be the best medicine for Ilusha. Kolya says nothing about his plan. They go in together.
10.5 3-4
10.5 19-22 28-34 36 39-42
It must have died after a meal like that,
But the pin pricked his tongue ~ much tenderer!
And if Krassotkin, who had no suspicion ~ behaved like a small child.
10.5 43 47-48 54-57 59
10.5 63-64 67-69
= “Don’t be like every one else”
> A famous doctor from Moscow has come to look at Ilusha. Kolya and Alyosha wait in the passage outside. Kolya wants to show how clever he is, and he begins to talk about God.
10.6 8-11 13-16 18-19 38-39 48
and the beastly wilfullness
10.6 54-55 57-58 60-61 67-69
= “If I forget thee, Jerusalem”
10.7 1-3 5-10 12-13
10.7 26-33 35-41 43-47
> Ilusha lives a little longer. We leave him now, and we go to the prison.
= A hymn from underground
> It is the evening before the trial. Alyosha visits Dmitri in prison. Rakitin has been there before him, talking about new ideas.
11.4 25-28 30 50 52 54
... (damn them!)
not a moment—devil take the moment!—but
, damn it
Ough! doesn’t he dislike Him!
A regular pig!
I’m tormented on the rack—but I exist!
Damn them!
Goodness is one thing with me ~ a relative thing. Or isn’t it?
I believe he is a free-mason. I asked him, but he is silent.
= “It was not you”
> Ivan loves Katerina, and she loves him. She has shown him a letter that Dmitri wrote to her when he was drunk, two days before the murder. In it he says that he will kill his father. Ivan wants to believe that Dmitri did it. That night he walks through the dark streets with Alyosha.
11.5 53 55-59 62-73 78-83
> Ivan goes to see Smerdyakov. He has gone twice before, and each time he has come away more afraid. On the way a drunken peasant falls against him in a snowstorm. Ivan pushes him down, leaves him lying in the snow, and walks on.
= The third visit
11.8 7 26-28 30-45 48-51 54-66 68-70
> Smerdyakov tells him. He only pretended to fall sick that night. He waited until Dmitri had run away. Then he called to the old man, who knew his voice and trusted him, and he killed him and took the money. He tore the envelope open and left it on the floor so that everyone would think of Dmitri.
11.8 113-120
11.8 123-131 141-143 145-150
= A visitor in the night
> Ivan sits down alone in his room. He is very ill, and Dostoevsky tells us so plainly. What comes next happens in a sick man’s mind.
11.9 1 3 6 10
Though his health had long been affected ~ check it completely.
His linen and his long scarf-like ~ too tight for the present fashion.
, qui faisait la cinquantaine, as the French say,
11.9 15 25 27-28 53 55-57
Here, with you, everything is circumscribed ~ I like dreaming.
I’ve grown fond of going to the public baths ~ with merchants and priests.
I like being doctored too ~ cause of the Slavs!...
11.9 60 66 72-73 77 94-95 98-99
There are new men,’ you decided last spring ~ didn’t ask my advice! I maintain that
From hour to hour extending ~ joys of heaven.
The anecdote is so characteristic ~ I thought I’d forgotten it
But, my dear fellow, I am not the only one ~ though it’s forbidden.
In fact, he sang ~ I give it for what it’s worth.
11.9 100 101 103 107-108
What’s more, even if this period ~ will be at once the foremost place ...
He strained every effort ~ leapt up from the sofa.
> It is Alyosha at the window. He has come to tell his brother that Smerdyakov has ended his own life. He was the only one who could have told the court the truth. Ivan lets Alyosha in, and he cannot stop talking.
11.10 18 21 24-27 30-31 37-38
Wait a minute. I was asleep last time ~ though I am asleep.
He has cunning, animal cunning ~ fooled me like a boy.
By degrees Ivan lost consciousness ~ articulated his words with difficulty.
= Ivan in court
> The trial begins the next morning at ten o’clock. People have come from Moscow and Petersburg to look at it. Witness after witness speaks against Dmitri. Alyosha speaks for him, and so does the old doctor of the town, who remembers him as a small boy with no boots. Then Ivan is called.
12.5 2-10 12-13 15-16 19 21-24 26 28-29 31 33 35
... I was with him just before he hanged himself.
... Who doesn’t desire his father’s death?
They all desire the death ~ Though I am one to talk!
Le diable n’existe point!
and he talked about ~ ’ and
> Katerina had begun the day by trying to save Dmitri. Now she is afraid for Ivan, whom she loves, and she gives the court the letter that Dmitri wrote when he was drunk.
12.5 41 43 45 48-50
But read it, read it ~ his money was kept.
Oh! it was clear she had studied ~ underlining it.
How often I have read it ~ perfect frenzy.
He was always convinced ~ That’s so, that’s all so!
She had been firmly convinced ~ despising her.
But it was in Katya’s character ~ softening his fate a little.
= The verdict
> The lawyers speak until late at night. The prosecutor says that Dmitri gave way to every wish, and that the letter proves everything. Then Fetyukovitch, the famous lawyer who defends him, says that every fact can be read in two ways. He shows that nobody has proved there was any money to steal. But at the end he turns, and he speaks as if Dmitri might have done it after all.
12.13 20-22
! If this is true
> Dmitri is allowed to say the last words.
12.14 7 45-49
But how shall I describe the state ~ reconsidered and reversed.
= A heavy cross
12.15 1-2
One of the two relations ~ probable end of the illness.
> Dmitri has been sentenced to twenty years of hard labor in Siberia. Before he fell ill, Ivan made a plan and left money to help him escape on the road. Dmitri is ill too, in the prison hospital, and he is asking for Katerina.
12.15 12-14 16-20 22-24
> Alyosha goes to the hospital first. Dmitri is ashamed that he wants to escape. He had wanted to suffer and to become a new man.
12.16 19 21-22 24
But they declare ~ get off easily.
That’s how the Jesuits talk ~ doing?
So I’ve caught ~ for that.
, damn it, already
, damn them, 
I am told there are still ~ Last of the Mohicans, and there
The doctors shall make me ~ all my life.
12.16 33-41 43-51 54-55 57
, to press your hands like this, till it hurts—you remember how in Moscow I used to squeeze them—to tell you again that you are my god, my joy
= The speech at the stone
12.17 1-5 13-19 22-25
, and strange to say there was no smell of decay from the corpse
But her head still twitched like an automaton ~ beating her breast with her fist.
There was something crazy about his gestures ~ broke from him.
Snegiryov ran fussing and distracted ~ his hand.
12.17 27-32 34-35
At one moment he went up to the coffin ~ uneasiness and perplexity.
Some one called to him to put on his hat ~ carried it after him.
After the Epistle ~ to the end.
He did not seem to understand fully ~ stopped suddenly.
The distracted father began ~ prayers moved and roused his soul.
! , and Kolya and the boy who
12.17 37-39 41-42 48 52-57 59-76
Just now Kolya said to Kartashov ~ my dear boys,
 (though he will be ever so much cleverer when he is grown up)
My little doves—let me call ~ good dear faces.
= A lady of little faith
> This talk belongs near the beginning of the book, on the day when the family met in the monastery. We have kept it for the end. A rich lady, Madame Hohlakov, has brought her sick daughter Lise to Father Zossima, and she has a question.
2.4 27-45
No wounds, no festering ~ kiss such wounds.'''
src=sys.argv[1]
raw=open(os.path.join(src,'28054.txt'),encoding='utf-8-sig').read().replace('\r','')
raw=raw[raw.index('\nPART I\n'):raw.index('*** END OF')]
def tidy(x):
    x=re.sub(r'\s+',' ',re.sub(r'\[\d+\]','',x).replace('_','').replace('--','—'))
    x=re.sub(r'(\w)- (\w)',r'\1-\2',x)
    return re.sub(r'\s+',' ',x).strip()
C={}
for b,x in enumerate(re.split(r'\nBook [IVX]+\. [^\n]*\n',raw)[1:],1):
    for n,c in enumerate(re.split(r'\nChapter [IVXL]+\.\n',x)[1:],1):
        C[f'{b}.{n}']=[tidy(p) for p in re.split(r'\n\s*\n',c) if p.strip()]
norm=lambda x:re.sub(r'[^a-zà-ÿ]+',' ',x.lower()).strip()
R=norm(' '.join(' '.join(c) for c in C.values()))
P=[];k=0;T={};cur=[];last=None
def find(x):
    h=[p for p in cur if x in p[1]]
    assert len(h)==1 and h[0][1].count(x)==1,('found %d times'%sum(p[1].count(x) for p in h),k,x)
    return h[0]
for ln in CUT.strip().split('\n'):
    if ln[0]=='=': k+=1;T[k]=ln[2:];last=None
    elif ln[0]=='>': P.append(['s',ln[2:].replace("'",'’'),k]);cur=[];last=None
    elif ln[0]=='^': p=find(ln[2:]);p[1]=p[1].replace(ln[2:],'\1'+ln[2:])
    elif ln[0]=='!': p=find(ln[2:]);p[1]=p[1][:p[1].index(ln[2:])]+'\0'
    elif ln[0]=='@': p=find(ln[2:]);p[1]='\0'+p[1][p[1].index(ln[2:]):]
    elif re.fullmatch(r'\d+\.\d+( \d+(-\d+)?)+',ln):
        c,*r=ln.split();cur=[]
        for a in r:
            a,_,z=a.partition('-')
            for i in range(int(a),int(z or a)+1):
                if last and (c,i)!=(last[0],last[1]+1): P.append(['g','',k])
                p=['p',C[c][i],k];P.append(p);cur.append(p);last=(c,i)
    else:
        a,_,z=ln.partition(' ~ ');p=find(a);i=p[1].index(a)
        j=p[1].index(z,i)+len(z) if z else i+len(a)
        p[1]=p[1][:i]+' \0 '+p[1][j:]
S={};tot={}
for t,x,q in P:
    L=S.setdefault(q,[])
    if t=='g': L.append([0,'. . .']);continue
    if t=='s': L.append([0,x,'Our summary']);tot[q]=tot.get(q,0)+len(x.split());continue
    for y in x.split('\0'):
        assert norm(y) in R,(q,y[:80])
    x=re.sub(r'\s*(\0\s*)+',' . . . ',x).strip()
    for y in x.split('\1'):
        # a very long paragraph is divided after a full sentence
        parts=[];w=''
        for s in re.split(r'(?<=[.!?’”]) (?=[A-Z“‘])',y.strip()):
            if len(w.split())>=150 and re.search(r'[.!?][’”]*$',w) and not w.endswith(' .') and not s.startswith('. . .'): parts.append(w);w=''
            w=(w+' '+s).strip()
        if parts and len(w.split())<60: parts[-1]+=' '+w
        else: parts.append(w)
        for w in parts:
            L.append([0,w]);tot[q]=tot.get(q,0)+len(w.split())
open('karamazov.js','w',encoding='utf-8').write('// The Brothers Karamazov, chosen parts. Made by karamazov.py.\nTEXTS.karamazov='+json.dumps(S,ensure_ascii=False,separators=(',',':'))+';\n')
for q in T: print(f'# part {q} {T[q]} | {tot[q]}')
print(sum(tot.values()),'words')
