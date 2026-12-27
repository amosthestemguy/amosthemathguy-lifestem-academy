"""The theme series. One entry per book: title, subtitle, icons, cover text, and the chapters.
Chapter line:  Chapter title | the big question | lessons
Lesson codes:  f10-03 Volume 1 / Primary 1 to JSS 3    a047 Volume 2    g005 Volume 3    s04-02 SS 1 to SS 3
               c05-06 calculus   p02-01 precalculus   l08-03 college algebra   t02-03 statistics   m05-02 college mathematics
a042~f10-03 means: teach a042, and take its Mastery Test question from the workbook sheet of f10-03."""
T={}
def theme(slug,title,sub,icons,head,back,chapters): T[slug]=dict(title=title,sub=sub,icons=icons.split(),head=head,back=back,ch=[[p.strip() for p in l.split('|')] for l in chapters.strip().split('\n')])

theme('polynomials','Polynomials','From Like Terms to Zeros, Graphs and Beyond','puzzle-piece rocket gear chart-increasing bridge-at-night triangular-ruler',
'One pattern runs from the area of a room to the path of a rocket.',
'Students meet polynomials in pieces: a little in one year, a little in the next. This book puts the whole theme in one place. It starts with like terms. It ends with zeros, graphs and the first step into calculus.','''
Terms and Expressions|How can letters and numbers say what a whole paragraph says?|f03-01 f03-03 f03-04 a038~f09-01 a041
Multiplying Polynomials|What does the area of a room have to do with algebra?|f10-01 a042~f10-03 a043 a101
Factoring|If you know the answer to a multiplication, can you find the question?|a045 a046~f10-02 a047~f10-04 a048~f10-05 a049
Solving by Factoring|When does a product equal zero?|a050~f10-07 a051 a073
Dividing Polynomials|How is dividing polynomials like dividing 95 by 4?|a044 g005 s04-02
Zeros and Graphs|What can the shape of a curve tell you before you draw it?|g003 g004 p02-01 g006 g009
Beyond Algebra|What happens to a polynomial in calculus?|c02-05 c10-08''')

theme('graphing','Graphing','From the Number Line to Curve Sketching','chart-increasing world-map compass satellite mountain airplane',
'A graph lets you see what an equation is saying.',
'Many students can plot points but cannot read a graph. This book teaches graphing from end to end. It starts with the number line. It goes through lines, curves, waves and conic sections, and it ends with curve sketching in calculus.','''
The Number Line and the Plane|How can two numbers name any place on a map?|f00-02 f02-01 f08-01 a009 g046~s05-02
Straight Lines|What makes one road steeper than another?|f08-02 a010~g061 a011~s05-03 a012~g062 a013 a022
Graphs in Real Life|What story does this graph tell?|f08-03 f08-04 a017 a024 a111
Inequalities and Regions|How do you draw every answer when there are too many to list?|a025~f03-11 f08-05 a032 a033 a034~s05-08 a035 a036~s05-09
Systems of Equations|Where do two paths cross?|a028~f10-10 s05-06
Functions and Their Moves|If you change the rule a little, how does the picture move?|a014 a016 l09-01 m03-06 l09-05 a019 a020 l09-06
Parabolas and Polynomials|What path does a ball follow through the air?|a078~s05-05 g002 g003 g004
Rational, Exponential and Log Graphs|Can a curve come closer and closer to a line and never reach it?|p02-03 g007 a079~g012 a085~g014
Waves|What do music, tides and light have in common?|g023~s11-04 g024
Circles and Conic Sections|What shapes can you cut from a cone?|a067~g111 g039 g040 g041 g042 g043
Polar and Parametric Graphs|How does a radar screen name a place?|g033 g034 g037
Graphs in Calculus|What do slopes and bends tell you about a curve?|c05-03 c05-05 c05-06 c05-07''')

theme('equations-inequalities','Equations and Inequalities','From One Step to Every Kind of Equation','balance-scale key magnifying-glass-tilted-left puzzle-piece shopping-cart rocket',
'Every equation asks one question: what number makes this true?',
'Each year of school adds a new kind of equation, and students feel that they are starting again. They are not. The idea never changes: keep both sides equal and get the unknown alone. This book follows that idea from the first one-step equation to logarithms and trigonometry.','''
The Language of Algebra|How do you write a number that you do not know yet?|f03-01 f03-02 f03-03 f03-04
First Equations|What keeps a scale in balance?|f01-06 f01-07 f02-06 a001 a002 a003~f03-05
Fractions, Formulas and Words|How do you turn a sentence into an equation?|f04-08 f05-06 a004~f03-06 a005~f03-10 f03-07
Absolute Value|How can two different numbers be the same distance from zero?|l01-03 a006
Inequalities|What if there is more than one right answer?|a025~f03-11 a026 a027
Systems of Equations|How do you find two unknowns at once?|a028~f10-10 a029~f10-08 a030~f10-09 a031~f10-11 l07-03
Systems of Inequalities|Which choices obey every rule?|a032~f08-05 a034~s05-08 a036~s05-09
Quadratic Equations|What do you do when the unknown is squared?|a050~f10-07 a071~s04-04 a072~s04-05 a073 s04-06
Rational and Radical Equations|When is an answer not an answer?|a058 a069 a070
Exponential and Log Equations|How do you find an unknown that is up in the exponent?|a086~g016 a087~s02-02
Harder Inequalities|Where is a curve above zero?|g009 g010
Trigonometric Equations|What if an equation has answers that repeat forever?|g026 g030''')

theme('arithmetic','Fundamentals of Arithmetic','Whole Numbers, Integers and the Rules Behind Them','abacus coin red-apple label brick key',
'Strong arithmetic makes everything after it easier.',
'When a student struggles in algebra, the missing piece is often arithmetic. This book builds it again from the first count. It covers place value, the four operations, prime numbers, integers and the order of operations, one short lesson at a time.','''
Counting and Place Value|How can ten small signs write every number there is?|f00-01 f00-02 f00-03 f01-01 f01-09 f01-10
Adding and Subtracting|What are you doing when you carry or borrow?|f00-04 f01-02
Multiplying and Dividing|How are a times table and a sharing problem the same thing?|f00-05 f00-06 f01-03 f01-13
Factors, Primes and Powers|What are the building blocks of every number?|f01-11 f01-04 f01-12 f01-14
Order of Operations|Why does everyone need to get the same answer?|f01-05
Integers|What is less than nothing?|f02-01 f02-02 f02-03 f02-04 f02-05
Solving for the Unknown|If you know the total, can you find the missing part?|f01-06 f01-07 f02-06
The Families of Numbers|Which numbers can be written as fractions, and which cannot?|f05-07 f05-10 l01-01 l01-02''')

theme('fractions-decimals-percents','Fractions, Decimals and Percents','Three Ways to Write the Same Number','pizza chocolate-bar label coin chart-increasing shopping-cart',
'One half, 0.5 and 50\\% are the same number.',
'Many students fear fractions for years. This book fixes that. It begins with halves and quarters. It ends with percents, profit and repeated change. At every step it shows how the three ways of writing a number fit together.','''
Meeting Fractions|How do you share one pizza fairly?|f00-07 f04-01 f04-09
Multiplying and Dividing Fractions|What is half of a half?|f04-02 f04-03 f04-05
Adding and Subtracting Fractions|Why must the pieces be the same size?|f04-04 f04-06 f04-07 f04-10
Decimals|What comes between 1 and 2?|f05-01 f05-02 f05-03 f05-04 f05-09
Fractions and Decimals Together|Which one is bigger, and how do you know?|f05-05 f04-08 f05-06
Percents|What does "out of a hundred" tell you?|f07-01 f07-02 f07-03 f07-04 f07-06
Percents at Work|How do shops, banks and towns use percent?|f07-07 f07-08 f07-09''')

theme('ratio-proportion','Ratio, Rates, Proportion and Variation','Comparing and Scaling, Step by Step','balance-scale bicycle world-map test-tube stopwatch globe-showing-europe-africa',
'If you know how one thing changes, you can find the other.',
'Recipes, maps, medicine, speed and money all use the same idea: two amounts that change together. This book teaches that idea from the first ratio to joint variation and similar figures.','''
Ratios|How do you compare two amounts?|f06-01 f06-02 a057
Sharing and Scaling|How do you share fairly when the shares are not equal?|f06-06 f06-07 f06-09
Speed and Units|How long will the trip take?|f06-08 f06-03 f06-04 f06-05 a059 a008
Variation|When one amount doubles, what happens to the other?|f06-10~a007 f06-11~s06-01
Percent as a Ratio|How is a percent like a proportion?|f07-02 f07-04
Similar Shapes|How do you measure a tree without climbing it?|f11-12 f11-13 g078 g079''')

theme('exponents-radicals','Exponents and Radicals','From Squares and Cubes to Rational Exponents','seedling telescope microscope gear puzzle-piece rocket',
'One small raised number can describe an atom or a galaxy.',
'Exponents and roots undo each other, as adding and subtracting do. This book teaches them side by side, from square numbers to rational exponents and radical equations.','''
Powers and Roots|What is the side of a square when you know its area?|f01-14 f05-07 f05-08
The Laws of Exponents|Why does multiplying powers mean adding exponents?|f09-01~a038 f09-02 a039
Very Large and Very Small|How do scientists write the size of an atom?|f09-03~a040 f05-09
Radicals|Can a root be made simpler?|a060 a061 a062 a063 a064 s02-04
Rational Exponents|What could a power of one half mean?|a065 a066
Solving Equations|How do you free an unknown from a root or a power?|a069 a070 s02-01''')

theme('exponential-log','Exponential Functions and Logarithms','Growth, Decay and the Question They Ask','seedling bank microscope chart-increasing fire milky-way',
'A logarithm asks one question: what is the exponent?',
'Money, bacteria, medicine and earthquakes all follow exponential patterns. This book starts with the laws of exponents, teaches logarithms as one simple question, and ends with derivatives and growth equations.','''
Before You Begin|What does an exponent count?|a038~f09-01 a039~f09-02
Exponential Functions|What does it mean to grow by a percent?|a079~g012 g011 a080 a081
Logarithms|What exponent gives this number?|a082~f09-07 a083~g013 a084~f09-08 g015
Graphs and Models|How do you read a scale that jumps by tens?|a085~g014 g017 p03-04
Equations|How do you solve for an exponent?|a086~f09-09 a087~s02-02 g016
Money and Nature|How long until it doubles?|a088 m05-03 m05-04 p03-02
Into Calculus|What is special about the number e?|c02-06 c03-06 c07-05''')

theme('quadratics','Quadratics','Factoring, Formula, Graphs and Applications','rocket bridge-at-night trophy triangular-ruler soccer-ball gear',
'A ball in the air follows a quadratic. So does a bridge.',
'There are four ways to solve a quadratic equation, and students rarely learn when to use each one. This book teaches all four, joins them to the graph, and puts them to work.','''
Building Quadratics|What happens when you multiply two sums?|a042~f10-03 a043
Factoring Quadratics|Which two numbers multiply to this and add to that?|a045 a047~f10-04 a048~f10-05 a049
Solving Quadratics|Which method should you choose?|a050~f10-07 a070 a071~s04-04 a072~s04-05 a073
Graphs|Where is the highest point?|a078~s05-05 g002
Quadratics at Work|How long, how far, how much?|a051 a074 a076 a077
Going Further|What if there is no real answer?|a068~g001 s04-06 l07-03 g009''')

theme('rational-expressions','Rational Expressions and Equations','Fractions with Variables, from Start to Finish','puzzle-piece gear light-bulb balance-scale key triangular-ruler',
'If you can add one half and one third, you can learn this.',
'A rational expression is a fraction with variables in it. The rules are the rules of ordinary fractions. This book starts there, then teaches expressions, equations, inequalities, graphs and partial fractions.','''
Fractions First|What do you do when the bottoms are different?|f04-01 f04-02 f04-03 f04-04
Factoring You Will Need|How do you find what cancels?|a045 a047 a049
Rational Expressions|What can you cancel, and what can you not?|a052~f10-06 a053 a054 a055~s04-01 a056
Rational Equations|When is an answer not an answer?|a057 a058 a075
Graphs and Inequalities|What happens near a number you cannot use?|p02-03 g007 p02-02 g010
Into Calculus|How do you take a fraction apart?|c06-12''')

theme('functions','Functions','One Input, One Output, and Where It Leads','gear robot thermometer key abacus chart-increasing',
'A function is a machine with a rule.',
'The idea of a function joins algebra, science and computing. This book teaches it from the first input and output to limits. It covers notation, domain, graphs, composition, inverses and models.','''
What Is a Function?|What goes in, and what comes out?|a015 a016 s05-01
Reading a Function|Is it rising, falling or level?|a014 a017 p01-01 l09-01 m03-06
A Family of Functions|What shape does each rule make?|a022 l09-05 a020 l09-06 p01-04
Moving Graphs|What changes when you add a number inside or outside?|a019 p02-05
Combining and Undoing|How do you run a machine backward?|l08-03 a018 a021 g008
Models|Which function fits the data?|a023 a024 p02-06 p03-02
Into Calculus|What is the function doing near this point?|c01-01 c01-05''')

theme('systems-matrices','Systems and Matrices','Many Unknowns, One Organized Table','abacus puzzle-piece laptop satellite shopping-cart factory',
'A matrix is a table that can calculate.',
'Two unknowns need two equations. A computer may need a million of each. This book goes from two lines on a graph to matrices, the mathematics behind maps, games and artificial intelligence.','''
Two Unknowns|Where do two lines meet?|a028~f10-10 a029~f10-08 a030~f10-09 a031~f10-11
Curves and Regions|What if one equation is not a line?|s04-06 a034 a036 a037
Meeting Matrices|How can a table of numbers be added?|a089~s08-01 a090 a091~s08-02
Determinants and Inverses|How do you undo a matrix?|a092~s08-03 a093
Solving with Matrices|How does a computer solve a large system?|a094~s08-04 a095 a096
Matrices That Move Shapes|How does a video game turn a picture?|g099''')

theme('word-problems','Word Problems','Turn Words into Mathematics','magnifying-glass-tilted-left open-book shopping-cart bus house light-bulb',
'Read it. Name the unknown. Write it. Solve it. Check it.',
'Students often know the mathematics but cannot start the problem. This book teaches how to start. It works through every main type of word problem, from choosing the operation to maximum and minimum.','''
Choosing the Operation|Do you add, subtract, multiply or divide?|f01-13 f01-12 f04-10
From Words to Equations|What does the sentence say in symbols?|f03-01 f03-07 a023
Rates, Shares and Travel|Who gets how much, and who gets there first?|f06-06 f06-07 f06-08 a008
Money|What will it really cost?|f07-03 f07-08 f07-09
Two Unknowns|What if there are two things you do not know?|f10-11 a031
Working Together|How long does it take two people?|a075 a077
Shapes and Areas|What size should it be?|a051 a074
Growing, Measuring and Choosing|How do you find the best answer?|a088 f13-04 a037 s13-06''')

theme('money-mathematics','Money Mathematics','Buying, Saving, Borrowing and Giving','coin bank money-bag shopping-cart calendar credit-card',
'Everyone needs this part of mathematics.',
'Few students leave school knowing what a loan really costs. This book teaches money mathematics from coins to loans, taxes and shares, so a family can plan, save and give.','''
Everyday Money|What change should you get?|f00-09 f05-02 f05-03
Percents|What does 20\\% off really save you?|f07-01 f07-02 f07-04 m04-03
Buying and Selling|Did the shop make money or lose it?|f07-08~m04-04 f07-07 f06-09
Interest|How does money grow?|f07-05 m05-02 m05-03 m05-04
Borrowing|What does it cost to pay later?|f07-10 s07-01 s07-02
Planning Ahead|How much must you save today?|f07-11 f07-09 m05-05
Taxes and Shares|Where does the money go?|s07-03 s07-05''')

theme('angles-triangles-proof','Angles, Triangles and Proof','From Naming an Angle to Writing a Proof','triangular-ruler straight-ruler bridge-at-night classical-building compass pencil',
'A proof shows that something must be true.',
'Euclid wrote the Elements about 2,300 years ago, and we still follow his plan: definitions first, then reasons. This book takes a student from naming angles to writing complete proofs about triangles.','''
Lines and Angles|What do you call it, and how do you measure it?|g044 g045 g047 g048~f11-02
Reasoning|How do you know that it is always true?|g051 g052 g053 g054 g055
First Proofs|How do you write down your reasons?|g056 g057
Parallel Lines|What do two lines that never meet tell you?|g058 g059~f11-03 g060 g063
Congruent Triangles|How much must you know to be sure two triangles match?|g064~f11-04 g065~f11-11 g066 g067 g068 g069 g070
Inside a Triangle|Where is the balance point?|g072 g073 g074 g075 g076 g077''')

theme('polygons-similarity-transformations','Shapes, Similarity and Transformations','Polygons, Scale and Moving Figures','puzzle-piece triangular-ruler kite world-map full-moon artist-palette',
'Slide it, turn it, flip it, scale it.',
'Artists, builders and game makers use the same few ideas: symmetry, scale and motion. This book teaches polygons, similar figures and transformations in one place.','''
Polygons|How many degrees are inside a shape?|f11-05 f11-06~g092 g093 g094 g095 g096 g097
Similar Figures|When are two shapes the same shape but not the same size?|g078 g080~f11-12 g081 g082 g083 g114~f11-13
Moving Figures|How do you slide, flip and turn a shape?|g071 g098 g100~s09-04 g101~s09-05 g102
Symmetry and Scale|What stays the same when a shape changes?|g103~f11-07 g104 g084 f11-10''')

theme('area-volume','Perimeter, Area and Volume','Measuring Flat Shapes and Solids','house package bucket straight-ruler classical-building fuel-pump',
'How much fence, how much paint, how much water?',
'Every builder, farmer and nurse measures. This book starts with length. It ends with solids of revolution in calculus. It shows where each formula comes from, so students do not have to guess which one to use.','''
Length and Perimeter|How far is it around?|f12-01 f12-03
Area|How much paint do you need?|f12-04 f12-05~g112 g113 g117
Circles|Why does every circle use the same number?|f12-06~g115 f12-07~g116
Surface Area|How much paper wraps the box?|f12-08 f12-09~g120 g121
Volume|How much water does it hold?|f12-10 f12-11~g122 f12-12~g123 f12-13~g124
Harder Solids|What if the top is cut off, or two solids are joined?|s10-02 s10-04 s10-05 g125
Into Calculus|How do you measure a shape with a curved side?|c08-04 c08-07''')

theme('circles-conics','Circles and Conic Sections','From the Compass to Planetary Orbits','ringed-planet satellite-antenna compass bicycle telescope ferris-wheel',
'Cut a cone four ways and you get four famous curves.',
'Circles sit at the center of geometry, and conic sections carry them into space. This book covers circle parts, circle theorems, equations and all four conics.','''
Measuring Circles|How far does a wheel roll in one turn?|f12-06~g115 f12-07~g116
Lines and Circles|Where does a line touch a circle?|g105 g106 g107
Angles in Circles|What angle does an arc make?|g108~s09-02 g109 g110
Equations of Circles|How do you write a circle in symbols?|a071 a067~g111 g039
Conic Sections|What path does a planet follow?|g042 g040 g041 g043
Other Ways to Draw Them|How else can you describe a curve?|g036 g037 g034''')

theme('trigonometry','Trigonometry','From Right Triangles to Waves and Identities','triangular-ruler water-wave mountain satellite sailboat musical-notes',
'Trigonometry began with the stars. Now it is in every phone.',
'Sine, cosine and tangent start as ratios in a triangle and become waves. This book makes that step clear. It covers right triangles, the unit circle, graphs, identities, equations and the laws of sines and cosines.','''
Right Triangles|How tall is it, if you cannot reach the top?|g085~f05-08 g088 f13-02~g090 f13-03 f13-04
Angles and the Unit Circle|How can an angle be bigger than a full turn?|g019 g020~s11-02 g021 g022
Graphs|What does going around a circle look like as a wave?|g023~s11-04 g024 p04-01
Any Triangle|What if there is no right angle?|g031~s11-05 g032 f13-01 s11-06
Identities|What is always true about sine and cosine?|g026 g027 g028 g029
Inverses and Equations|What angle gives this ratio?|g025 g030 p04-03
Into Calculus|How fast does a wave rise?|c02-06 c02-08''')

theme('complex-vectors-polar','Complex Numbers, Vectors and Polar Coordinates','New Ways to Say Where and How Much','compass airplane sailboat satellite world-map milky-way',
'A new kind of number can turn a shape.',
'This book joins ideas that students often meet in separate places: complex numbers, vectors, polar coordinates and parametric curves. All of them describe position, size and direction.','''
Complex Numbers|What number times itself gives a negative number?|a068~g001 l05-02
Vectors|How do you add two directions?|s09-06 s09-07 g038
Polar Coordinates|How far, and in what direction?|g033 g034 g035
Parametric Curves|Where is it now, and where is it going?|g036 g037
Into Calculus|How fast is a point moving along a curve?|c09-01 c09-03 c09-04 c09-05''')

theme('sequences-series','Sequences and Series','From Number Patterns to Infinite Sums','sunflower brick bank honeybee musical-notes chart-increasing',
'Look for the pattern. Then write the rule.',
'Every pattern has a rule. This book starts with the next number in a list. It ends with infinite sums that give the values of sine and e.','''
Patterns|What comes next, and why?|f03-08 a097
Arithmetic Sequences|How do you add the numbers from 1 to 100 quickly?|a098~s06-02 a100
Geometric Sequences|What happens when you keep doubling?|a099~s06-03 s06-04
Patterns in Powers|What numbers hide in Pascal's triangle?|a101
Money|How do small regular savings grow?|m05-02 s07-02
Infinite Series|Can you add forever and get a number?|c10-01 c10-02 c10-03 c10-04 c10-05 c10-06
Power Series|How does a calculator find a sine?|c10-08 c10-10 c10-11''')

theme('statistics','Statistics','From Tally Marks to Testing a Claim','bar-chart clipboard magnifying-glass-tilted-left hospital chart-increasing open-book',
'Data can mislead you. Learn how to ask it questions.',
'We meet statistics every day in the news, in medicine and in business. This book starts with tally marks. It ends with confidence intervals and tests, so a reader can judge a claim fairly.','''
Collecting and Showing Data|How do you turn a pile of answers into a picture?|f14-01 f14-02 f07-06 a102 a103
Averages|What is a typical value?|a104~f01-08 f14-03 f14-04
Spread|Are the values close together or far apart?|a105 a106~s12-02 s12-03 t02-04
The Normal Curve|How unusual is this value?|a107 t05-05
Two Variables|Do these two things go together?|a111 t09-01 t09-02
Good Studies|Whom did they ask, and how?|t03-02 t03-03 t03-04 t03-05
From a Sample to Everyone|How sure can you be?|t05-07 t06-02 t06-04 t06-05 t08-02''')

theme('probability-counting','Probability and Counting','How Many Ways, and How Likely?','umbrella puzzle-piece label magnifying-glass-tilted-left chart-increasing hospital',
'How likely is it? Count first.',
'Probability is counting with care. This book teaches how to count without listing, then how to use the count to measure chance in weather, medicine and science.','''
Sets|How do you sort without counting anyone twice?|f14-05 m07-03
Counting|How many ways are there?|l05-03 a108~s12-04 a101
Probability|How likely is it?|f14-06 f14-07~s12-05 a109
Linked Events|What if one event changes the next?|a110 t04-04 t04-05
Random Variables|What should you expect on average?|m09-05 t05-01 t05-02 t05-03
The Normal Curve|Why do so many things follow one shape?|a107 t05-05''')

theme('number-theory','Number Theory and Number Bases','Primes, Remainders and How Computers Count','abacus laptop laptop key abacus stopwatch',
'Prime numbers guard your messages.',
'Whole numbers look simple, but they hide deep ideas. This book covers divisibility, primes, number bases and clock arithmetic, the mathematics behind computers and secret codes.','''
Even, Odd and Divisible|Can you tell without dividing?|f00-03 f01-11
Primes|What are the building blocks of numbers?|f01-04 f01-12 f01-14
Number Bases|How does a computer count with only 0 and 1?|f09-04 f09-05 f09-06 s01-01
Remainders and Clocks|What day will it be in 100 days?|m01-05 s01-02
Kinds of Numbers|Which numbers never end and never repeat?|f05-10 l01-01
Patterns and Proof|How do you show it is always true?|f03-08 g051 m08-05''')

theme('sets-logic','Sets and Logic','Clear Thinking, Step by Step','magnifying-glass-tilted-left light-bulb puzzle-piece open-book laptop key',
'Clear words make clear thinking.',
'Sets and logic teach students to say exactly what they mean. This book starts with sorting. It goes on to truth tables and valid arguments, the rules behind computer programs and proofs.','''
Sets|What belongs, and what does not?|m07-01 m07-02 f14-05
Counting with Sets|How many are in both?|m07-03~s03-01 m07-04~s03-02
Statements|Is it true, false or neither?|m08-01 m08-02 m08-03 m08-04
Arguments|Does the conclusion follow?|m08-05 g051 g052 g053 s03-03
Rules and Relations|What makes a rule a function?|s03-04 s05-01 a015''')

theme('derivatives','Limits and Derivatives','The Mathematics of Change','rocket automobile stopwatch mountain trophy chart-increasing',
'How fast is it changing right now?',
'Calculus begins with one question about change. This book starts with a quick review of slope and functions. It then teaches limits, every derivative rule and the main applications, one clear lesson at a time.','''
Before You Begin|What does slope tell you?|a010 a015 a017
Limits|What happens as you get closer?|c01-01 c01-02 c01-03 c01-05 c01-07
What a Derivative Is|How steep is a curve at one point?|c02-01 c02-02 c02-04
The Rules|Is there a quicker way?|c02-05 c02-06 c02-07 c02-08 c03-01
More Rules|What if you cannot solve for y?|c03-03 c03-04 c03-05 c03-06 c03-07
Derivatives at Work|How fast does the water rise?|c02-09 c04-02 c04-03 c04-05 c04-06
Studying Curves|Where is the best point?|c05-01 c05-02 c05-03 c05-05 c05-07 c05-08''')

theme('integrals','Integrals and Differential Equations','Adding Up Change','water-wave bucket seedling bank rocket classical-building',
'If you know the speed, you can find the distance.',
'An integral adds up change. This book teaches it from areas under a graph to volumes, growth and differential equations. It starts with a short review of the derivative rules you will need.','''
Before You Begin|Which rules will you run backward?|c02-05 c02-06 c03-01
What an Integral Is|How do you add up something that keeps changing?|c06-01 c06-02 c06-04
The Fundamental Theorem|How are slope and area joined?|c06-05 c06-07 c06-08
Methods|How do you integrate a harder function?|c06-09 c06-10 c06-11 c06-12 c06-13
Areas and Volumes|How do you measure a curved shape?|c08-01 c08-02 c08-04 c08-06 c08-07 c08-08 c08-10
Differential Equations|If you know how it changes, can you find what it is?|c07-01 c07-02 c07-03 c07-04 c07-05 c07-06 c07-07''')

# ---------- Amazon: colour family and cover drawing (x 0 to 6.8, y 0 to 4.4 inches; colours gold, soft, white, tile)
FAM={'number':('14623B','0E4529'),'algebra':('0F5560','083840'),'function':('14335C','0C2140'),'geometry':('4A2A5E','301A3F'),'data':('A8431A','7C2F10'),'calculus':('1B2A6B','111B47')}
KIND={'arithmetic':'number','fractions-decimals-percents':'number','ratio-proportion':'number','money-mathematics':'number','number-theory':'number','word-problems':'number',
 'polynomials':'algebra','equations-inequalities':'algebra','quadratics':'algebra','exponents-radicals':'algebra','rational-expressions':'algebra','systems-matrices':'algebra',
 'graphing':'function','functions':'function','exponential-log':'function','sequences-series':'function','trigonometry':'function','complex-vectors-polar':'function',
 'angles-triangles-proof':'geometry','polygons-similarity-transformations':'geometry','area-volume':'geometry','circles-conics':'geometry',
 'statistics':'data','probability-counting':'data','sets-logic':'data','derivatives':'calculus','integrals':'calculus'}
import math
def _art(k):
    o=[];a=o.append
    def grid(ox=None,oy=None):
        for i in range(18): a(rf'\draw[tile,line width=.8pt] ({i*.4},0)--++(0,4.4);')
        for i in range(12): a(rf'\draw[tile,line width=.8pt] (0,{i*.4})--++(6.8,0);')
        if oy is not None: a(rf'\draw[soft,line width=1.6pt] (0,{oy})--(6.8,{oy});')
        if ox is not None: a(rf'\draw[soft,line width=1.6pt] ({ox},0)--({ox},4.4);')
    def plot(f,lo,hi,col='gold',w=5,ox=0,oy=0,sx=1,sy=1,n=160):
        pts=[(ox+sx*(lo+(hi-lo)*i/n),oy+sy*f(lo+(hi-lo)*i/n)) for i in range(n+1)]
        a(rf'\draw[{col},line width={w}pt,line join=round] '+'--'.join(f'({p:.3f},{q:.3f})' for p,q in pts if -3<q<8)+';')
    def dot(x,y,c='white',r=.1): a(rf'\fill[{c}] ({x:.3f},{y:.3f}) circle ({r});')
    def txt(x,y,s,c='white',f='Huge'): a(rf'\node[{c},font=\sffamily\bfseries\{f}] at ({x},{y}) {{{s}}};')
    def box(x,y,w,h,c,lab='',lc='dark',f='LARGE'): a(rf'\fill[{c},rounded corners=3pt] ({x:.3f},{y:.3f}) rectangle ({x+w:.3f},{y+h:.3f});'); lab and a(rf'\node[{lc},font=\sffamily\bfseries\{f}] at ({x+w/2:.3f},{y+h/2:.3f}) {{{lab}}};')
    if k=='polynomials':
        grid(3.4,2.2)
        for c,col,w in ((.35,'soft',2),(.6,'soft',2),(1,'gold',5.5)): plot(lambda x:c*(x+2)*(x-.5)*(x-2)*.35,-3.4,3.4,col,w,3.4,2.2)
        [dot(3.4+r,2.2) for r in (-2,.5,2)]
    elif k=='graphing':
        grid(3.4,1.6);plot(lambda x:.7*x*x-1,-3.4,3.4,'gold',5,3.4,1.6);plot(lambda x:.5*x+.4,-3.4,3.4,'white',3,3.4,1.6);plot(lambda x:.7*math.sin(2*x)+1.9,-3.4,3.4,'soft',2.4,3.4,1.6)
        for r in ((.5+math.sqrt(.25+4*.7*1.4))/1.4,(.5-math.sqrt(.25+4*.7*1.4))/1.4): dot(3.4+r,1.6+.5*r+.4)
    elif k=='equations-inequalities':
        a(r'\draw[gold,line width=6pt] (.9,3.3)--(5.9,3.3);\draw[soft,line width=6pt] (3.4,3.3)--(3.4,.5);\fill[soft] (2.3,.3) rectangle (4.5,.55);\fill[gold] (3.4,3.3) circle (.17);')
        for x in (.9,5.9): a(rf'\draw[soft,line width=1.6pt] ({x},3.3)--({x-.85},1.5) ({x},3.3)--({x+.85},1.5);\fill[white] ({x-1},1.36) rectangle ({x+1},1.52);')
        for i in range(2): box(.17+i*.76,1.55,.7,.7,'gold','x')
        box(5.05,1.55,1.7,.7,'white','6')
        a(r'\fill[white] (3.1,3.78) rectangle (3.7,3.87) (3.1,3.98) rectangle (3.7,4.07);')
    elif k=='arithmetic':
        for i,c in enumerate(('gold','white','white','gold')):
            box(i*1.75,2.45,1.55,1.55,c);x,y=i*1.75+.775,3.225
            for (p,q,u,v) in (((-.45,0,.45,0),(0,-.45,0,.45)),((-.45,0,.45,0),),((-.36,-.36,.36,.36),(-.36,.36,.36,-.36)),((-.45,0,.45,0),))[i]: a(rf'\draw[dark,line width=11pt] ({x+p:.3f},{y+q:.3f})--({x+u:.3f},{y+v:.3f});')
            if i==3: dot(x,y+.36,'dark',.11);dot(x,y-.36,'dark',.11)
        a(r'\draw[gold,line width=4pt] (0,1.1)--(6.8,1.1);')
        for i in range(11): a(rf'\draw[white,line width=2.5pt] ({.4+i*.6},.92)--++(0,.36);\node[white,font=\sffamily\bfseries\Large] at ({.4+i*.6},.5) {{{i-5 if i>4 else "$-$"+str(5-i)}}};')
    elif k=='fractions-decimals-percents':
        for r,n in enumerate((1,2,3,4,6,8)):
            for i in range(n): box(6.8*i/n+.02,3.7-r*.73,6.8/n-.04,.66,'gold' if i==0 else 'soft' if r%2 else 'tile2','1' if n==1 else rf'1/{n}','dark' if i==0 or r%2 else 'white','Large')
    elif k=='ratio-proportion':
        for i in range(4):
            s=.62+.38*i;x=(0,.97,2.46,4.4)[i];a(rf'\fill[{"gold" if i==3 else "soft"}] ({x},.4)--({x+1.36*s:.3f},.4)--({x+1.36*s:.3f},{.4+2.2*s:.3f})--cycle;' )
        a(r'\draw[white,line width=2pt] (0,.4)--(6.8,.4);')
    elif k=='exponents-radicals':
        for i in range(7): box(i*.98,.2,.86,.06*2**i,'gold' if i==6 else 'soft'); a(rf'\node[white,font=\sffamily\bfseries\Large] at ({i*.98+.43},{.2+.06*2**i+.28:.3f}) {{2\textsuperscript{{{i}}}}};')
    elif k=='exponential-log':
        grid(2.6,1.4);plot(lambda x:2**x*.8,-2.6,2,'gold',5.5,2.6,1.4);plot(lambda x:x,-1.4,3,'soft',2,2.6,1.4);plot(lambda x:math.log2(x/.8),.27,4.2,'white',4,2.6,1.4)
    elif k=='quadratics':
        a(r'\begin{scope}\clip (0,0) rectangle (6.8,4.4);');grid(None,.6)
        for i in range(5): plot(lambda x:.6+(3.4-.0*i)*(1-((x-3.4)/(1.2+.5*i))**2)*(1-.13*i),0,6.8,'gold' if i==2 else 'soft',5.5 if i==2 else 2)
        a(r'\end{scope}');dot(3.4,.6+3.4*.74)
    elif k=='rational-expressions':
        grid(3.4,2.2);[plot(lambda x:c/x,.35 if c<.9 else .5,3.4,col,w,3.4,2.2) or plot(lambda x:c/x,-3.4,-.35 if c<.9 else -.5,col,w,3.4,2.2) for c,col,w in ((.35,'soft',2),(1,'gold',5.5))]
        a(r'\draw[white,line width=2.4pt,dash pattern=on 7pt off 5pt] (3.4,0)--(3.4,4.4) (0,2.2)--(6.8,2.2);')
    elif k=='functions':
        box(2.3,1.1,2.2,2.2,'gold');a(r'\node[dark,font=\sffamily\bfseries\fontsize{44}{44}\selectfont] at (3.4,2.2) {\textit{f}\,(x)};')
        for i,(p,q) in enumerate(((3,9),(2,4),(1,1))): y=1.3+.9*i;a(rf'\draw[soft,line width=3pt,->] (.85,{y})--(2.1,{y});\draw[soft,line width=3pt,->] (4.7,{y})--(5.95,{y});');txt(.45,y,p);txt(6.35,y,q)
    elif k=='systems-matrices':
        a(r'\draw[gold,line width=6pt] (.75,.3)--(.3,.3)--(.3,4.1)--(.75,4.1) (6.05,.3)--(6.5,.3)--(6.5,4.1)--(6.05,4.1);')
        for r,w in enumerate(((1,0,0,3),(0,1,0,5),(0,0,1,8))):
            for c,v in enumerate(w): a(rf'\node[{"gold" if c==3 else "white" if v else "soft"},font=\sffamily\bfseries\fontsize{{46}}{{46}}\selectfont] at ({1.35+c*1.36},{3.45-r*1.25}) {{{v}}};')
        a(r'\draw[soft,line width=2pt] (4.75,.5)--(4.75,3.9);')
    elif k=='word-problems':
        for i,w in enumerate(('Read it.','Name it.','Write it.','Solve it.','Check it.')): box(i*.55,3.62-i*.86,4.6,.74,'gold' if i==4 else 'white',w,'dark','huge')
    elif k=='money-mathematics':
        for i in range(10): h=.75*1.18**i; box(i*.69,.2,.58,h,'soft');box(i*.69,.2+.75,.58,max(h-.75,.01),'gold')
        a(r'\draw[white,line width=2pt] (0,.2)--(6.8,.2);')
    elif k=='angles-triangles-proof':
        a(r'\draw[soft,line width=2pt] (0,3.7)--(6.8,3.7) (0,.5)--(6.8,.5);\draw[gold,line width=5pt,line join=round] (.7,.5)--(4.3,3.7)--(6.1,.5)--cycle;\draw[white,line width=2.6pt] (1.45,.5) arc (0:41.6:.75) (5.35,.5) arc (180:119.4:.75) (3.74,3.2) arc (221.6:299.4:.75);\draw[soft,line width=2.6pt] (3.55,3.7) arc (180:221.6:.75) (5.05,3.7) arc (0:-60.6:.75);')
    elif k=='polygons-similarity-transformations':
        for i in range(9): s=2.15*.86**i;a(rf'\draw[{"gold" if i%2==0 else "soft"},line width=2.6pt,line join=round] '+'--'.join(f'({3.4+s*math.cos(math.radians(60*j+9*i)):.3f},{2.2+s*math.sin(math.radians(60*j+9*i)):.3f})' for j in range(6))+'--cycle;')
    elif k=='area-volume':
        for x,s,c in ((.1,1.1,'soft'),(1.75,1.6,'white'),(4.0,2.15,'gold')):
            d=s*.35;a(rf'\fill[{c}] ({x},.4) rectangle ({x+s},{.4+s});\fill[{c}!70!base] ({x},{.4+s})--({x+d},{.4+s+d})--({x+s+d},{.4+s+d})--({x+s},{.4+s})--cycle;\fill[{c}!45!base] ({x+s},.4)--({x+s+d},{.4+d})--({x+s+d},{.4+s+d})--({x+s},{.4+s})--cycle;')
            n=round(s/.54);[a(rf'\draw[base,line width=1pt] ({x+s*i/n:.3f},.4)--++(0,{s}) ({x},{.4+s*i/n:.3f})--++({s},0);') for i in range(1,n)]
    elif k=='circles-conics':
        a(r'\begin{scope}\clip (0,0) rectangle (6.8,4.4);')
        for i in range(7): a(rf'\draw[soft,line width=1.6pt] (3.4,2.2) ellipse ({.6+.42*i} and {.4+.27*i});')
        a(r'\draw[gold,line width=5pt] (3.4,2.2) ellipse (3.12 and 2.02);\fill[gold] (5.2,2.2) circle (.3);\end{scope}');dot(3.4+3.12*math.cos(2.2),2.2+2.02*math.sin(2.2),'white',.16)
    elif k=='trigonometry':
        X=3.15;R=1.4;a(rf'\draw[soft,line width=1.4pt] (0,2.2)--(6.8,2.2) (1.5,.6)--(1.5,3.8);\draw[white,line width=3.5pt] (1.5,2.2) circle ({R});');plot(lambda x:R*math.sin(x),0,2*math.pi,'gold',5.5,X,2.2,3.6/(2*math.pi),1)
        t=math.pi/4;px,py=1.5+R*math.cos(t),2.2+R*math.sin(t);q=X+3.6/8;a(rf'\draw[gold,line width=3pt] (1.5,2.2)--({px:.3f},{py:.3f});\draw[gold,line width=1.6pt,dash pattern=on 5pt off 4pt] ({px:.3f},{py:.3f})--({q:.3f},{py:.3f});');dot(px,py);dot(q,py)
    elif k=='complex-vectors-polar':
        for r in range(1,6): a(rf'\draw[tile2,line width=1pt] (3.4,2.2) circle ({r*.42});')
        for d in range(0,180,30): c,s=2.1*math.cos(math.radians(d)),2.1*math.sin(math.radians(d));a(rf'\draw[tile2,line width=1pt] ({3.4-c:.3f},{2.2-s:.3f})--({3.4+c:.3f},{2.2+s:.3f});')
        a(r'\draw[gold,line width=4.5pt] '+'--'.join(f'({3.4+2.1*math.cos(3*t)*math.cos(t):.3f},{2.2+2.1*math.cos(3*t)*math.sin(t):.3f})' for t in [math.pi*i/180 for i in range(181)])+r';\draw[white,line width=4pt,->] (3.4,2.2)--(5.1,3.35);')
    elif k=='sequences-series':
        x=0
        for n in range(1,6):
            for r in range(n):
                for c in range(n-r): dot(x+.16+c*.36+r*.18,.5+r*.36*.95,'gold' if n==5 else 'white' if n%2 else 'soft',.14)
            a(rf'\node[white,font=\sffamily\bfseries\LARGE] at ({x+.16+(n-1)*.18},{.5+n*.36+.12}) {{{n*(n+1)//2}}};');x+=n*.36+.33
    elif k=='statistics':
        f=lambda x:3.7*math.exp(-((x-3.4)/1.35)**2/2)+.2
        for i in range(17): h=f(.2+i*.4);box(i*.4+.02,.2,.36,h-.2,'soft')
        plot(f,0,6.8,'gold',5.5);a(r'\draw[white,line width=2pt] (0,.2)--(6.8,.2);')
    elif k=='probability-counting':
        for n in range(6):
            for c in range(n+1): v=math.comb(n,c);x=3.4+(c-n/2)*1.05;a(rf'\fill[{"gold" if c in(0,n) else "white"}] ({x},{4.0-n*.74}) circle (.33);\node[dark,font=\sffamily\bfseries\Large] at ({x},{4.0-n*.74}) {{{v}}};')
    elif k=='number-theory':
        s=.49
        for i in range(1,113):
            r,c=divmod(i-1,14);p=i>1 and all(i%d for d in range(2,int(i**.5)+1));x,y=c*s,3.75-r*s;box(x+.02,y+.02,s-.04,s-.04,'gold' if p else 'tile',i,'dark' if p else 'soft','normalsize')
    elif k=='sets-logic':
        for c,x,y in (('gold',2.6,2.75),('white',4.2,2.75),('soft',3.4,1.5)): a(rf'\fill[{c},opacity=.55] ({x},{y}) circle (1.35);\draw[{c},line width=3pt] ({x},{y}) circle (1.35);')
    elif k=='derivatives':
        f=lambda x:2.2+1.5*math.sin(1.05*x-.4)*.95+.12*(x-3.4);g=lambda x:1.5*.95*1.05*math.cos(1.05*x-.4)+.12
        grid(None,.4)
        for x in (.8,1.9,3.0,4.2,5.4): m=g(x);d=.85/math.sqrt(1+m*m);a(rf'\draw[white,line width=2.4pt] ({x-d:.3f},{f(x)-m*d:.3f})--({x+d:.3f},{f(x)+m*d:.3f});')
        plot(f,0,6.8);[dot(x,f(x)) for x in (.8,1.9,3.0,4.2,5.4)]
    elif k=='integrals':
        f=lambda x:1.9+1.1*math.sin(.95*x)+.16*x
        for i in range(17): x=i*.4;box(x+.01,.3,.38,f(x+.2)-.3,'soft')
        plot(f,0,6.8);a(r'\draw[white,line width=2pt] (0,.3)--(6.8,.3);')
    return [r'\begin{scope}\clip (-.06,-.06) rectangle (6.86,4.5);']+o+[r'\end{scope}']
def kdp_books():
    """records for kdp/books.py"""
    import os
    B={}
    for k,v in T.items():
        c,l,e,p,ns=([int(z) for z in open(f'out/theme-{k}.stat').read().split()]+[0])[:5] if os.path.exists(f'out/theme-{k}.stat') else (0,)*5
        f=FAM[KIND[k]];w=v['title'].split();lines=[];line=''
        for i in w:
            if len(line)+len(i)+1>17 and line: lines.append(line);line=i
            else: line=(line+' '+i).strip()
        lines.append(line)
        B['theme-'+k]=dict(file='Theme-'+v['title'].replace(',','').replace(' ','-'),brand='Tools for Mastering Mathematics',tag='',title=f"{v['title']}: {v['sub']}",big=r'\\'.join(lines),spine=v['title'],sub=v['sub'],bleed=True,base=f[0],dark=f[1],motif='theme',art=_art(k),problems=p,
          strip=rf'Textbook and workbook in one\quad {l} lessons' if ns>l//2 else rf'Lessons, examples and practice\quad {l} lessons',head=v['head'],back=v['back'],
          pts=[f'{l} short lessons: definitions, one key idea, then example after example','More than %s worked examples, with a reason beside the steps'%f'{e//50*50:,}' if not ns else 'Two workbook pages for '+('every lesson' if ns==l else f'{ns} of the lessons')+', with room to write','More than {pr} problems, all with answers','A short test that shows you where to begin','Power Practice, mixed reviews and a Mastery Test'],
          who='For students from school to college, homeschool families, teachers, and adults who want to learn this theme well.')
    return B
