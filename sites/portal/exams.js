// Every AP and CLEP exam that does not have full lessons yet, and the LeTourneau University dual credit list.
// "@ id|AP or CLEP|name|page on the College Board site|facts|our courses|free books (OpenStax page names)|note" starts an exam. "= id" copies the units of another exam.
// Then one line for each unit: "Unit title [share of the exam]: topic; topic". Unit titles and shares come from the College Board pages (read 29 December 2026). The topics are our own words.
// In LETU: "code|name|credits|grades|needed first|terms|exams or courses that match|topics". From LeTourneau's Summer 2026 and Fall 2026 online lists. The topics are our estimate.
const EXAMSITE=(()=>{const TEXT=String.raw`
@ ap-art2|AP|2-D Art and Design|ap-2-d-art-and-design|Portfolio due May 7, 2027|||
Investigate materials, processes and ideas: Keeping a sketchbook; Asking a question to explore; Trying materials; Looking at master works; Recording what you learn
Make art and design: Composition; Line, shape and space; Color and value; Practice, test and revise; A body of work on one question
Present art and design: Choosing your best works; Photographing your work; Writing about your ideas and process; Portfolio check
@ ap-art3|AP|3-D Art and Design|ap-3-d-art-and-design|Portfolio due May 7, 2027|||
Investigate materials, processes and ideas: Keeping a sketchbook; Asking a question to explore; Clay, wood, metal, paper and digital models; Looking at sculpture and buildings; Recording what you learn
Make art and design: Form, volume and mass; Space and balance; Texture and light; Practice, test and revise; A body of work on one question
Present art and design: Choosing your best works; Photographing from two views; Writing about your ideas and process; Portfolio check
@ ap-draw|AP|Drawing|ap-drawing|Portfolio due May 7, 2027|||
Investigate materials, processes and ideas: Daily drawing from life; Asking a question to explore; Pencil, ink, charcoal and paint; Studying the great draftsmen; Recording what you learn
Make art and design: Line and contour; Light and shade; Perspective; Mark-making and surface; A body of work on one question
Present art and design: Choosing your best works; Photographing your work; Writing about your ideas and process; Portfolio check
@ ap-arth|AP|Art History|ap-art-history|Exam May 12, 2027|his9 his10 his11 his12||family
Global prehistory [about 4%]: Cave painting; Carved figures; Standing stones; How we study art without writing
Ancient Mediterranean [about 15%]: Mesopotamia; Egypt; Greek temples and sculpture; Etruscan and Roman art; Roman engineering
Early Europe and colonial Americas [about 21%]: Early Christian and Byzantine art; Romanesque and Gothic churches; Islamic art in Spain; Renaissance; Baroque; Art of the Spanish colonies
Later Europe and Americas [about 21%]: Neoclassicism and Romanticism; Realism; Impressionism; Modern movements; Modern architecture
Indigenous Americas [about 6%]: Chavín and Maya; Aztec and Inka; North American peoples; Materials and meaning
Africa [about 6%]: Great Zimbabwe; Benin bronzes; Masks and ceremony; Art and leadership
West and Central Asia [about 4%]: Petra; Mosques; Calligraphy; Carpets and manuscripts
South, East and Southeast Asia [about 8%]: Buddhist and Hindu temples; Chinese painting and porcelain; Japanese screens and prints; Angkor and Borobudur
The Pacific [about 4%]: Nan Madol; Rapa Nui; Bark cloth; Navigation charts
Global contemporary [about 11%]: New materials; Installation; Art and identity; Buildings of today
@ ap-music|AP|Music Theory|ap-music-theory|Exam May 10, 2027|||
Fundamentals 1: Staff, clefs and pitch; Major scales; Key signatures; Rhythm and meter; Tempo and dynamics
Fundamentals 2: Minor scales; Intervals; Melody; Timbre; Texture
Triads and seventh chords: Building triads; Inversions; Seventh chords; Roman numerals; Hearing chord quality
Harmony 1, chord function: Four-part writing; Voice leading rules; Cadences; Phrases
Harmony 2, progressions: Predominant chords; Common progressions; Cadential six-four; Harmonizing a melody
Harmony 3, embellishments: Passing and neighbor tones; Suspensions; Motives; Sequences
Harmony 4, secondary function: Secondary dominants; Secondary leading-tone chords; Tonicization
Modes and form: The seven modes; Phrase relationships; Common song forms; Sight-singing and dictation review
@ ap-lang|AP|English Language and Composition|ap-english-language-and-composition|Exam May 12, 2027|eng11 lit11|writing-guide|
Writer, audience and purpose: Who is speaking, to whom and why; Claims; Evidence
Building a paragraph: One claim for one paragraph; Choosing evidence for an audience; Thesis statements
Lines of reasoning: Ordering reasons; Weaving in sources; Giving credit; Methods of development
Beginnings and endings: Introductions; Conclusions; Comparison; Definition
Holding it together: Transitions; Coherence; Word choice
Position and bias: Position and perspective; Tone; Judging a source
Handling complexity: Counterarguments; Qualifying a claim; Sentence structure for emphasis
Style: Figurative language; Irony; Diction and syntax; Audience and occasion
The three essays: Synthesis; Rhetorical analysis; Argument; Timed practice with great speeches
@ ap-lit|AP|English Literature and Composition|ap-english-literature-and-composition|Exam May 5, 2027|lit11 lit12 lit9|writing-guide|
Short fiction 1: Character; Setting; Plot; Narrator
Poetry 1: Reading a poem slowly; Line, stanza and sound; Word choice; Contrast
Longer fiction or drama 1: How a character changes; Conflict; Setting and values; Writing a claim with proof
Short fiction 2: Point of view; Pace; Tension
Poetry 2: Metaphor and simile; Symbols; Personification; Allusion; The sonnet
Longer fiction or drama 2: Foils; Unreliable narrators; Time and order; Symbols in a long work
Short fiction 3: Sudden change and epiphany; Ambiguity; Setting against character
Poetry 3: Extended metaphor; Irony and paradox; Two meanings at once
Longer fiction or drama 3: Theme; Moral choices; The three timed essays; Choosing a great book to write about
@ ap-afam|AP|African American Studies|ap-african-american-studies|Exam May 6, 2027|his11 his12 lit8|us-history|family
Origins of the African diaspora [20 to 25%]: African geography and peoples; Mali, Ghana and Songhai; Learning and trade at Timbuktu; Kongo and Christianity; Africans in early Europe
Freedom, enslavement and resistance [30 to 35%]: The Atlantic slave trade; Slavery in law; Faith, family and song; Revolts and escapes; Frederick Douglass and Harriet Tubman; The Civil War and emancipation
The practice of freedom [20 to 25%]: Reconstruction and its end; Black churches, schools and colleges; Booker T. Washington and W. E. B. Du Bois; The Great Migration; The Harlem Renaissance
Movements and debates [20 to 25%]: Civil rights; Leaders who disagreed; Music and art; Science and medicine; Life today
@ ap-comp|AP|Comparative Government and Politics|ap-comparative-government-and-politics|Exam May 14, 2027|his12|introduction-political-science|
Political systems, regimes and governments [18 to 27%]: Six countries, including Nigeria and the United Kingdom; State, nation and regime; Democracy and authoritarian rule; Legitimacy; Reading data
Political institutions [22 to 33%]: Parliamentary and presidential systems; Executives; Legislatures; Courts
Political culture and participation [11 to 18%]: Civil society; Beliefs; Rights and freedoms; Religious and ethnic divisions
Parties, elections and citizen groups [13 to 18%]: Election rules; Party systems; Interest groups; Social movements
Change and development [16 to 24%]: Global trade; Economic reform; Population change; Natural resources
@ ap-euro|AP|European History|ap-european-history|Exam May 4, 2027|his11 his12|world-history-volume-2|
Renaissance and exploration [10 to 15%]: Italy and the North; Printing; Voyages; Trade and the Columbian Exchange
Age of Reformation [10 to 15%]: Luther; Calvin and other reformers; The Catholic Reformation; Wars of religion
Absolutism and constitutionalism [10 to 15%]: The English Civil War; Louis XIV; The Dutch Republic; Balance of power
Scientific, philosophical and political developments [10 to 15%]: Copernicus to Newton; The Enlightenment; Population; Enlightened rulers
Conflict in the late 18th century [10 to 15%]: Trade rivalry; The French Revolution; Napoleon; Congress of Vienna
Industrialization [10 to 15%]: Factories and railways; Cities and family life; New ideologies; Reform
19th-century politics [10 to 15%]: Unification of Italy and Germany; Darwin and new ideas; Imperialism; Art and thought
20th-century conflicts [10 to 15%]: World War I; The Russian Revolution; Fascism; World War II; The Holocaust
Cold War and today [10 to 15%]: Two superpowers; Rebuilding; The fall of communism; The European Union
@ ap-geo|AP|Human Geography|ap-human-geography|Exam May 3, 2027|his12||family
Thinking geographically [8 to 10%]: Maps; Geographic data; Scale; Regions
Population and migration [12 to 17%]: Where people live; Population pyramids; Aging and growth; Why people move
Culture [12 to 17%]: Language; Religion; How ideas spread; The cultural landscape
Politics [12 to 17%]: States and nations; Boundaries; Voting districts; Federal and unitary states
Farming and rural land [12 to 17%]: The agricultural revolutions; Crops and climate; Land-use models; Feeding the world
Cities [12 to 17%]: How cities grow; City models; Transport and services; Housing problems and solutions
Industry and development [12 to 17%]: The Industrial Revolution; Measures of development; Trade; Development that lasts
@ ap-macro|AP|Macroeconomics|ap-macroeconomics|Exam May 7, 2027|eco|principles-macroeconomics-3e|
Basic economic concepts [5 to 10%]: Scarcity and choice; Opportunity cost; Comparative advantage; Supply and demand
Indicators and the business cycle [12 to 17%]: GDP; Unemployment; Inflation and price indexes; Real and nominal; The business cycle
National income and prices [17 to 27%]: Aggregate demand; Multipliers; Aggregate supply; Equilibrium; Fiscal policy
Financial sector [18 to 23%]: Interest rates; Money and banks; Central banks; Money market; Loanable funds
Long-run results of policy [20 to 30%]: The Phillips curve; Money growth and inflation; Deficits and debt; Crowding out; Economic growth
Open economy [10 to 13%]: Balance of payments; Exchange rates; Foreign exchange market; Net exports
@ ap-micro|AP|Microeconomics|ap-microeconomics|Exam May 4, 2027|eco|principles-microeconomics-3e|
Basic economic concepts [12 to 15%]: Scarcity; Economic systems; Trade; Costs and benefits; Marginal thinking
Supply and demand [20 to 25%]: Demand; Supply; Elasticity; Surplus; Price controls, taxes and trade
Production, cost and perfect competition [22 to 25%]: Production function; Short-run and long-run costs; Profit; Entering and leaving a market
Imperfect competition [15 to 22%]: Monopoly; Price discrimination; Monopolistic competition; Oligopoly and simple game theory
Factor markets [10 to 13%]: Demand for workers; Wages; Hiring in different markets
Market failure and government [8 to 13%]: Externalities; Public goods; Competition policy; Income and inequality
@ ap-psych|AP|Psychology|ap-psychology|Exam May 14, 2027||psychology-2e|family
Biological bases of behavior [15 to 25%]: Heredity and environment; Neurons; The brain; Sleep; The senses
Cognition [15 to 25%]: Perception; Thinking and judgment; Memory; Forgetting; Intelligence and testing
Development and learning [15 to 25%]: Childhood to old age; Thinking and language; Family bonds; Conditioning; Learning by watching
Social psychology and personality [15 to 25%]: How we judge others; Attitudes; Groups and obedience; Theories of personality; Motivation and emotion
Mental and physical health [15 to 25%]: Stress and coping; What helps people flourish; Disorders; Treatment; Research skills
@ ap-gov|AP|United States Government and Politics|ap-united-states-government-and-politics|Exam May 4, 2027|his12|american-government-4e|
Foundations of American democracy [15 to 22%]: The Declaration; Articles of Confederation; The Constitution; Federalist 10 and 51; Federalism
Interactions among branches [25 to 36%]: Congress; The president; The courts; The bureaucracy; Checks and balances
Civil liberties and civil rights [13 to 18%]: The Bill of Rights; Religion and speech; Due process; Equal protection; Required court cases
Ideologies and beliefs [10 to 15%]: Where beliefs come from; Polling; Parties and platforms; Views on the economy
Political participation [20 to 27%]: Voting; Parties; Interest groups; Campaigns and money; The media
@ ap-ush|AP|United States History|ap-united-states-history|Exam May 7, 2027|his7 his8 his11 his12|us-history|
1491 to 1607 [4 to 6%]: Native societies; European arrival; The Columbian Exchange
1607 to 1754 [6 to 8%]: Thirteen colonies; Puritans and Quakers; Slavery; The Great Awakening
1754 to 1800 [10 to 17%]: The French and Indian War; Revolution; The Constitution; Washington and Adams
1800 to 1848 [10 to 17%]: Jefferson and Jackson; The market revolution; Revivals and reform; Westward movement
1844 to 1877 [10 to 17%]: War with Mexico; Slavery divides the nation; The Civil War; Reconstruction
1865 to 1898 [10 to 17%]: Railroads and industry; Immigration; The West; Farmers and workers
1890 to 1945 [10 to 17%]: Progressives; World War I; The 1920s; Depression and New Deal; World War II
1945 to 1980 [10 to 17%]: Cold War; Civil rights; Vietnam; The 1970s
1980 to today [4 to 6%]: Reagan; End of the Cold War; Computers and trade; September 11 and after
@ ap-world|AP|World History: Modern|ap-world-history-modern|Exam May 6, 2027|his10 his11 his12|world-history-volume-2|
The global tapestry [8 to 10%]: Song China; The Islamic world; India; The Americas; African states; Europe
Networks of exchange [8 to 10%]: Silk Roads; Mongols; The Indian Ocean; Trans-Saharan trade; Travelers and plague
Land-based empires [12 to 15%]: Ottomans, Safavids and Mughals; Qing and Russia; How rulers governed; Belief and reform
Transoceanic links [12 to 15%]: Ships and tools; Columbian Exchange; Sea empires; Slavery and labor; Social change
Revolutions [12 to 15%]: Enlightenment ideas; Atlantic revolutions; Industry begins; Railways and factories; Economic ideas
Results of industrialization [12 to 15%]: Empire; Resistance; Global trade; Migration
Global conflict [8 to 10%]: World War I; Between the wars; World War II; Mass atrocities
Cold War and decolonization [8 to 10%]: Two blocs; China; New nations in Africa and Asia; The end of the Cold War
Globalization [8 to 10%]: Technology and disease; Economy; Environment; Reform and culture
@ ap-csa|AP|Computer Science A|ap-computer-science-a|Exam May 12, 2027|engf dat|introduction-computer-science|
Using objects and methods [15 to 25%]: Java basics; Variables and types; Expressions; Calling methods; Strings; The Math class
Selection and iteration [25 to 35%]: True and false; If statements; While loops; For loops; Nested loops; Tracing code
Class creation [10 to 18%]: Designing a class; Constructors; Methods; Private and public; Responsible programming
Data collections [30 to 40%]: Arrays; ArrayLists; 2D arrays; Reading files; Searching; Sorting; Recursion
@ ap-csp|AP|Computer Science Principles|ap-computer-science-principles|Exam May 14, 2027. Project due April 30, 2027|ai7 aie dat|introduction-computer-science introduction-python-programming|
Creative development [10 to 13%]: Working together; Planning a program; Testing; Fixing errors
Data [17 to 22%]: Binary numbers; Compression; Finding patterns; Cleaning data
Algorithms and programming [30 to 35%]: Variables; Lists; Conditions; Loops; Procedures; Simulations; What computers cannot do
Computer systems and networks [11 to 15%]: The Internet; Packets; Fault tolerance; Parallel computing
Impact of computing [21 to 26%]: Good and harm; Bias; Privacy; Safe computing; Law and honesty
@ ap-cyber|AP|Cybersecurity|ap-cybersecurity|Exam May 5, 2027. New course|ai7 aie|foundations-information-systems|
Introduction to security: Why security matters; Attackers and their tricks; Phishing; Risk; Ethics and law
Securing physical spaces: Locks and access; Threats to a building; Detecting a break-in; Layers of defense
Securing networks: How networks work; Common attacks; Firewalls; Safe Wi-Fi; Watching traffic
Securing devices: Passwords; Two-step login; Malware; Updates; Reading logs
Securing applications and data: Encryption; Permissions; Safe programs; Backups; Responding to an attack
@ ap-biz|AP|Business with Personal Finance|ap-business-personal-finance|Exam May 4, 2027. New course|ent pfin acc mkt mgt|introduction-business-2e entrepreneurship|
Businesses, competition and new ideas [20 to 30%]: What a business does; Kinds of ownership; Competition; Finding a problem to solve; Testing an idea
Marketing [20 to 30%]: Customers; Market research; Product and price; Place and promotion; Brand
Personal saving and borrowing [25 to 35%, with the next unit]: Banks; Interest; Credit; Loans; Avoiding debt traps
Business finance and accounting [part of the 25 to 35%]: Revenue and cost; Break-even; Income statement; Balance sheet; Raising money
Management and strategy [15 to 20%]: Planning; Leading people; Operations; Ethics; Measuring results
Personal goals, budgeting and investing: Goals; A budget that works; Taxes and pay; Insurance; Investing for the long term; Giving
@ ap-spa|AP|Spanish Language and Culture|ap-spanish-language-and-culture|Exam May 13, 2027|spa1||
Families and communities: Talking about family; Customs; Asking and answering; Past tenses
Language and culture: Identity; Holidays; Comparing cultures; Pronouns
Art and creativity: Music and art; Describing; Giving opinions; Architecture
Science and technology: Health; Inventions; The Internet; Future and conditional
Contemporary life: School and work; Travel; Housing; An email reply
Global contexts: Environment; Economy; An argument essay; A cultural comparison
@ ap-fre|AP|French Language and Culture|ap-french-language-and-culture|Exam May 6, 2027|fre1||
= ap-spa
@ ap-ger|AP|German Language and Culture|ap-german-language-and-culture|Exam May 7, 2027|||
= ap-spa
@ ap-ita|AP|Italian Language and Culture|ap-italian-language-and-culture|Exam May 3, 2027|||
= ap-spa
@ ap-chi|AP|Chinese Language and Culture|ap-chinese-language-and-culture|Exam May 13, 2027|||
Families and communities: Talking about family; Respect and customs; Asking and answering; Measure words
Language and culture: Characters and radicals; Festivals; Comparing cultures; Tones
Art and creativity: Calligraphy; Music and painting; Describing; Giving opinions
Science and technology: Health; Inventions; The Internet; Talking about time
Contemporary life: School and work; Travel; Food; An email reply
Global contexts: Environment; Economy; Telling a story; A cultural presentation
@ ap-jpn|AP|Japanese Language and Culture|ap-japanese-language-and-culture|Exam May 11, 2027|||
Families and communities: Talking about family; Polite speech; Asking and answering; Particles
Language and culture: Hiragana, katakana and kanji; Festivals; Comparing cultures; Verb forms
Art and creativity: Calligraphy; Music and painting; Describing; Giving opinions
Science and technology: Health; Inventions; The Internet; Talking about time
Contemporary life: School and work; Travel; Food; A text chat
Global contexts: Environment; Economy; Comparing two things in writing; A cultural presentation
@ ap-latin|AP|Latin|ap-latin|Exam May 14, 2027|lit9 his9||
Latin prose, teacher's choice: Cases and endings; Verbs; Reading in word order; Caesar, Cicero or the Vulgate Bible
Pliny and Mount Vesuvius: Two letters about the eruption; Participles; Indirect speech
Pliny's other letters: A ghost story; Letters to Trajan; Letters to Calpurnia; The subjunctive
Vergil, Aeneid 1 and 2, with other poetry: Dactylic hexameter; Poetic devices; The storm; The fall of Troy
Vergil, Aeneid 4, 6, 7, 11 and 12: Dido; The underworld; War in Italy; The last duel
Course project and review: Reading at sight; Translating exactly; Writing with Latin proof
@ ap-spalit|AP|Spanish Literature and Culture|ap-spanish-literature-and-culture|Exam May 14, 2027|spa1 lit11||
La época medieval: Conde Lucanor; Ballads; Life in medieval Spain
El siglo XVI: Lazarillo de Tormes; Garcilaso; Voices of the conquest
El siglo XVII: Don Quijote; Góngora and Quevedo; Sor Juana; Drama of the Golden Age
Romantic, realist and naturalist works: Bécquer; Heredia; Pardo Bazán
The Generation of 98 and Modernism: Machado; Unamuno; Martí; Darío
Drama and poetry of the 20th century: García Lorca; Neruda; Guillén; Burgos
The Latin American Boom: Borges; Rulfo; Cortázar; García Márquez
Writers of the United States and Spain today: Tomás Rivera; Memory and home; Comparing a text with a work of art
@ ap-sem|AP|Seminar|ap-seminar|Exam May 10, 2027. Tasks due April 30, 2027|eng10 phi9|writing-guide|
Question and explore: Finding a real problem; Asking a good question; Finding sources
Understand and analyze: Reading an argument; Claims and evidence; Limits of a source
Evaluate many perspectives: Comparing views fairly; Bias; Points of agreement
Synthesize ideas: Building your own argument; Citing sources; Avoiding plagiarism
Team, transform and transmit: Team report; Speaking to an audience; Answering questions; Reflection
@ ap-res|AP|Research|ap-research|Paper due April 30, 2027|cap eng12|writing-guide|
Question and explore: Choosing a question that matters; Reading what others found; Finding a gap
Understand and analyze: Choosing a method; Research ethics; Collecting data
Evaluate many perspectives: Testing your own results; Other explanations; Limits
Synthesize ideas: Writing 4,000 to 5,000 words; Tables and figures; Citations
Team, transform and transmit: The presentation; The oral defense; Reflection
@ clep-fa|CLEP|Financial Accounting|financial-accounting|About 75 questions, 90 minutes|acc|principles-financial-accounting|
General topics [20 to 30%]: Accounting rules; Debits and credits; Journal entries; Adjusting and closing; Ethics
The income statement [20 to 30%]: Revenue; Cost of goods sold; Expenses; Profit; Earnings per share
The balance sheet [30 to 40%]: Cash and receivables; Inventory; Property and depreciation; Liabilities; Owner's equity
Cash flows [5 to 10%]: Operating; Investing; Financing; Reading the statement
Other topics [less than 5%]: Investments; Contingent liabilities
@ clep-is|CLEP|Information Systems|information-systems|About 100 questions, 90 minutes|mgt dat|foundations-information-systems|
Office and technology applications [20%]: Spreadsheets; Word processing; Presentations; Email and calendars; Business systems
Internet and the web [15%]: Networks; Browsers and servers; Online business; Cloud services
Security [10 to 15%]: Threats; Passwords and encryption; Backup; Recovery plans
Hardware and systems [15%]: Parts of a computer; Storage; Operating systems; Processing
Software development [10%]: Life cycle of a system; Project management; Testing
Data and programming ideas [15%]: Databases; Queries; Data types; Program logic
Social and ethical issues [10 to 15%]: Privacy; Copyright; Access; Jobs and technology
@ clep-law|CLEP|Introductory Business Law|introductory-business-law|About 100 questions, 90 minutes|blaw|business-law-i-essentials-2e|
History and sources of American law [5 to 10%]: Common law; The Constitution; Statutes and rules
Legal systems and procedures [5 to 10%]: State and federal courts; How a case moves; Settling without a trial
Contracts [30 to 40%]: Offer and acceptance; Consideration; Who can make a contract; Written contracts; Breaking a contract; Remedies
Legal environment [20 to 25%]: Ethics; Business organizations; Jobs law; Consumer protection; Competition; Environment
Torts [10 to 15%]: Intentional wrongs; Negligence; Product liability; Defenses
Other topics [5 to 10%]: Agency; Sales law; Property and ideas
@ clep-mgt|CLEP|Principles of Management|principles-management|About 100 questions, 90 minutes|mgt|principles-management organizational-behavior|
Organization and people [15 to 25%]: Hiring; Training; Pay and benefits; Motivation; Reviewing work; Unions
Operations [10 to 20%]: Planning work; Quality; Schedules; Productivity; Strategy
Planning, organizing, leading, controlling [45 to 55%]: Goals and plans; Structure; Leadership styles; Decisions; Budgets; Teams; Conflict; Communication
World business and issues today [10 to 20%]: Ethics; Social responsibility; Trade; Great management thinkers; Innovation
@ clep-mkt|CLEP|Principles of Marketing|principles-marketing|About 100 questions, 90 minutes|mkt|principles-marketing|
Marketing in society [8 to 13%]: Ethics; Nonprofit marketing; World markets
Marketing in an organization [17 to 24%]: The marketing concept; Strategy; The environment; Decisions
Target markets [22 to 27%]: Customer behavior; Segments; Research; Positioning
The marketing mix [40 to 50%]: Product and brand; Price; Channels; Advertising and selling; Online marketing
@ clep-macro|CLEP|Principles of Macroeconomics|principles-macroeconomics|About 80 questions, 90 minutes|eco|principles-macroeconomics-3e|
Basic economic concepts [12 to 15%]: Scarcity; Opportunity cost; Comparative advantage; Supply and demand
Measuring the economy [12 to 16%]: GDP; Inflation; Unemployment; Real and nominal
National income and prices [15 to 20%]: Aggregate demand; Aggregate supply; Multipliers; Equilibrium
Financial sector [15 to 20%]: Money; Banks; Central bank; Loanable funds
Inflation, unemployment and policy [20 to 25%]: Fiscal policy; Monetary policy; Phillips curve; Deficits
Growth and productivity [5 to 10%]: Human capital; Technology; Growth policy
Open economy [5 to 10%]: Balance of payments; Exchange rates; Trade
@ clep-micro|CLEP|Principles of Microeconomics|principles-microeconomics|About 80 questions, 90 minutes|eco|principles-microeconomics-3e|
Basic economic concepts [10 to 16%]: Scarcity; Trade; Marginal thinking; Economic systems
Product markets [55 to 70%]: Supply and demand; Elasticity; Consumer choice; Costs; Competition; Monopoly; Oligopoly
Factor markets [6 to 12%]: Demand for labor; Wages; Rent and capital
Market failure and government [8 to 14%]: Externalities; Public goods; Competition policy; Income
@ clep-gov|CLEP|American Government|american-government|About 100 questions, 90 minutes|his12|american-government-4e|
Institutions and policy [30 to 35%]: Congress; President; Bureaucracy; Courts; How a bill becomes law
Civil liberties and civil rights [10 to 15%]: Bill of Rights; Due process; Equal protection; Key cases
Parties and interest groups [15 to 20%]: Elections; Party history; Lobbying; Campaign money
Beliefs and behavior [15 to 20%]: Public opinion; Voting; How citizens learn politics
Constitutional foundations [15 to 20%]: The founders' ideas; Federalism; Separation of powers; Majority rule and rights
@ clep-us1|CLEP|History of the United States I|history-of-the-us-1|About 120 questions, 90 minutes. Early colonization to 1877|his7 his8 his11|us-history|
1500 to 1789 [30%]: Native peoples; Colonies; Religion and the Great Awakening; Slavery; Revolution; The Constitution
1790 to 1877 [70%]: The early republic; Jackson; Market revolution; Revival and reform; Westward movement; Civil War; Reconstruction
@ clep-us2|CLEP|History of the United States II|history-of-the-us-2|About 120 questions, 90 minutes. 1865 to today|his8 his12|us-history|
1865 to 1914 [30%]: Reconstruction; Industry; Immigration; The West; Progressives; Overseas empire
1915 to today [70%]: World War I; The 1920s; Depression; World War II; Cold War; Civil rights; Vietnam; Reagan to today
@ clep-wc1|CLEP|Western Civilization I|western-civilization-1|About 120 questions, 90 minutes. Ancient Near East to 1648|his9 his10 lit9 lit10|world-history-volume-1|
Ancient Near East [8 to 10%]: Sumer and Babylon; Egypt; The Hebrews; Persia
Ancient Greece [15 to 17%]: Homer; Athens and Sparta; Greek thinkers; Alexander
Ancient Rome [15 to 17%]: Republic; Empire; Law and roads; Early Christianity; The fall in the west
Middle Ages [23 to 27%]: Byzantium and Islam; Charlemagne; Feudal life; The Church; Universities; Plague
Renaissance and Reformation [13 to 17%]: Italy; Printing; Luther and Calvin; The Catholic Reformation
Early modern Europe, 1560 to 1648 [10 to 15%]: Overseas trade; New science; Wars of religion; Strong states
@ clep-wc2|CLEP|Western Civilization II|western-civilization-2|90 minutes. 1648 to today|his11 his12 lit11 lit12|world-history-volume-2|
Absolutism and constitutionalism [7 to 9%]: England; France; Prussia and Russia
Rivalry for empire [4 to 6%]: Trade; Colonies; Population
Scientific view of the world [5 to 7%]: Newton; New methods; Science and faith
Enlightenment [7 to 9%]: Locke; Voltaire; Enlightened rulers
Revolution and Napoleon [10 to 13%]: Causes; The Terror; Napoleon; Vienna
Industrial Revolution [7 to 9%]: Steam; Cities; Workers
1815 to 1848 [6 to 8%]: Conservatives and liberals; Romantics; Revolts
Nations, 1850 to 1914 [8 to 10%]: Italy; Germany; Alliances
Economy, culture and empire, 1850 to 1914 [7 to 9%]: New industry; New ideas; Africa and Asia
World War I and Russia [10 to 12%]: Trenches; Versailles; Lenin
Between the wars [7 to 9%]: Depression; Fascism; Stalin
World War II and after [8 to 10%]: War; Holocaust; Cold War; The European Union
@ clep-hgd|CLEP|Human Growth and Development|human-growth-development|About 90 questions, 90 minutes||lifespan-development|family
Theories [10%]: Learning, thinking and social theories; Famous names
Research [6%]: Case studies; Experiments; Ethics
Body [12%]: Before birth; Growth; Nutrition; Aging
Senses [6%]: Sight and hearing; Movement; Change with age
Thinking [12%]: Piaget and Vygotsky; Memory; Problem solving
Language [8%]: Sounds; First words; Grammar; Two languages
Intelligence [6%]: What tests measure; Heredity and environment
Social life [12%]: Attachment; Friends; Moral growth; Play
Family and society [8%]: Parenting; Marriage; Community; Faith and culture
Personality and emotion [8%]: Temperament; Self-control; Identity
School and work [6%]: Early education; Careers; Retirement
When development goes wrong [6%]: Learning disabilities; Autism; Anxiety; Getting help
@ clep-edp|CLEP|Introduction to Educational Psychology|introduction-educational-psychology|About 100 questions, 90 minutes|||family
How people think [15%]: Attention and memory; Problem solving; Transfer
Behavior [11%]: Conditioning; Reinforcement; Managing a classroom
Development [15%]: Thinking; Language; Social and moral growth
Motivation [10%]: Goals; Expectations; Effort
Individual differences [17%]: Ability; Giftedness; Special needs; Learning English
Testing [12%]: Reliability; Validity; Reading scores; Kinds of tests
Teaching [10%]: Planning; Direct teaching; Working in groups; Feedback
Research [5%]: Designs; Reading results
Culture and learning [5%]: Home and school; Language; Fairness
@ clep-psy|CLEP|Introductory Psychology|introductory-psychology|About 95 questions, 90 minutes||psychology-2e|family
History and methods [11 to 12%]: Schools of thought; Experiments; Ethics
Biology of behavior [8 to 9%]: Neurons; Brain; Hormones; Heredity
Senses [7 to 8%]: Sight; Hearing; Perception
States of mind [5 to 6%]: Sleep; Dreams; Drugs and their harm
Learning [8 to 9%]: Classical and operant conditioning; Learning by watching
Thinking [8 to 9%]: Memory; Language; Intelligence; Problem solving
Motivation and emotion [5 to 6%]: Needs; Theories of emotion; Stress
Growth across life [8 to 9%]: Childhood; Teen years; Old age
Personality [7 to 8%]: Theories; Traits; Tests
Disorders and health [8 to 9%]: Kinds of disorders; Causes
Treatment [6 to 7%]: Talking therapies; Medicine; Community care
Social psychology [9 to 10%]: Groups; Attitudes; Obedience; Helping
Statistics and tests [3 to 4%]: Averages; Correlation; Reliability
@ clep-soc|CLEP|Introductory Sociology|introductory-sociology|About 100 questions, 90 minutes||introduction-sociology-3e|family
Institutions [20%]: Family; Religion; Schools; Government; Work; Medicine
Social patterns [10%]: Community; Population; City and country
Social processes [25%]: Culture; Socialization; Groups; Crime; Social change
Social stratification [25%]: Class; Race and ethnic groups; Men and women; Age; Moving up or down
The sociological perspective [20%]: Founders; Theories; Research methods
@ clep-ssh|CLEP|Social Sciences and History|social-sciences-history|About 120 questions, 90 minutes. Worth up to 6 credits|his9 his10 his11 his12 eco||
History [40%]: United States; Western civilization; World history
Government [20%]: Systems of government; American institutions; International relations
Geography [20%]: Maps; Climate; Culture; Farming and cities
Economics [20%]: Scarcity; Markets; Money; Trade
@ clep-amlit|CLEP|American Literature|american-literature|About 100 questions, 90 minutes|lit8 lit12||
Beginnings to 1800 [15%]: Native stories; Bradford and Bradstreet; Jonathan Edwards; Franklin; Phillis Wheatley
Romantic period, 1800 to 1865 [20%]: Irving and Poe; Emerson and Thoreau; Hawthorne; Melville; Douglass; Whitman and Dickinson
Realism and naturalism, 1865 to 1910 [20%]: Mark Twain; Henry James; Crane; Chopin; Dunbar
Modernists, 1910 to 1945 [20%]: Frost; Eliot; Fitzgerald; Hemingway; Faulkner; Hughes and Hurston
1945 to today [25%]: Drama; The short story; Poetry; Southern writers; New voices
@ clep-ail|CLEP|Analyzing and Interpreting Literature|analyzing-interpreting-literature|About 80 questions, 98 minutes|lit9 lit10 lit11 lit12||
Poetry [35 to 45%]: Meaning line by line; Imagery; Sound and form; Tone
Prose [35 to 45%]: Narrator; Character; Style; Argument in an essay
Drama [15 to 30%]: Speech and action; Irony; Conflict; Staging
Reading across the ages: Renaissance; 18th and 19th centuries; 20th century; Works in translation
@ clep-cc|CLEP|College Composition|college-composition|Multiple-choice questions and two essays. Worth up to 6 credits|eng9 eng10 eng11|writing-guide|
Standard written English [10%]: Agreement; Verb tense; Punctuation; Modifiers
Revision [40%]: Organization; Clear sentences; Transitions; Audience and tone
Using sources [25%]: Finding sources; Judging them; Citing; Quoting fairly
Rhetorical analysis [25%]: Purpose; Appeals; Tone; Structure
The two essays: A position from your own reading and experience; An essay that uses two sources; Timed practice
@ clep-ccm|CLEP|College Composition Modular|college-composition-modular|About 90 questions, 95 minutes. Your college may add an essay|eng9 eng10 eng11|writing-guide|
Standard written English [10%]: Agreement; Verb tense; Punctuation; Modifiers
Revision [40%]: Organization; Clear sentences; Transitions; Audience and tone
Using sources [25%]: Finding sources; Judging them; Citing; Quoting fairly
Rhetorical analysis [25%]: Purpose; Appeals; Tone; Structure
@ clep-englit|CLEP|English Literature|english-literature|About 95 questions, 90 minutes. Worth up to 6 credits|lit10 lit11 lit12||
Middle Ages [10%]: Beowulf; Chaucer; Ballads; Sir Gawain
16th and early 17th century [15%]: Shakespeare; Spenser; Donne; The King James Bible
Restoration and 18th century [10%]: Milton to Pope; Swift; Johnson; Defoe
Romantics [20%]: Blake; Wordsworth and Coleridge; Keats; Austen; Mary Shelley
Victorians [20%]: Dickens; the Brontës; Tennyson; Browning; George Eliot
20th century to today [25%]: Yeats; Eliot; Joyce and Woolf; Orwell; New writers
@ clep-hum|CLEP|Humanities|humanities|About 140 questions, 90 minutes|lit9 lit10 lit11 lit12 phi9||
Drama and poetry [20 to 25%]: Greek tragedy; Shakespeare; Great poems; Verse forms
Fiction and nonfiction [25 to 30%]: Great novels; Philosophy; Essays
Painting, sculpture and architecture [25%]: Greece and Rome; Gothic; Renaissance; Baroque; Impressionists; Modern
Music [15%]: Bach and Handel; Mozart and Beethoven; Opera; Jazz; Musical terms
Film and dance [10%]: Ballet; Famous films; Terms
@ clep-spa|CLEP|Spanish Language|spanish-language|About 121 questions, 90 minutes. Levels 1 and 2, up to 9 credits|spa1||
Listening: short exchanges [15%]: Greetings; Questions; The best reply
Listening: dialogues and stories [25%]: Main idea; Details; Announcements
Reading [60%]: Vocabulary; Grammar in sentences; Filling gaps in a passage; Reading articles and signs
@ clep-spaw|CLEP|Spanish with Writing|spanish-with-writing|Listening, reading and writing. Up to 12 credits|spa1||
Listening: short exchanges [10%]: Greetings; Questions; The best reply
Listening: dialogues and stories [20%]: Main idea; Details; Announcements
Reading [45%]: Vocabulary; Grammar in sentences; Filling gaps; Reading articles
Writing [25%]: An email reply; An essay; Accents and spelling
@ clep-fre|CLEP|French Language|french-language|About 121 questions, 90 minutes. Levels 1 and 2, up to 9 credits|fre1||
= clep-spa
@ clep-ger|CLEP|German Language|german-language|About 120 questions, 90 minutes. Levels 1 and 2, up to 9 credits|||
= clep-spa
`,LT=String.raw`
BIOL 1014|Life Science with Lab|4|9 to 12||Fall|cbio sci9|Cells; Genes; Plants and animals; The human body; Ecology; Lab skills
COMM 1113|Introduction to Speech Communication|3|9 to 12||Summer, Fall|eng10|Overcoming fear; Outlining; Informing; Persuading; Listening; Visual aids
COSC 1003|Introduction to Computer Science|3|9 to 12||Fall|ap-csp clep-is|How computers work; Data; Simple programs; Networks; Computing and society
HLSC 2033|Medical Terminology|3|9 to 12||Fall|sci9|Roots, prefixes and suffixes; Body systems; Tests and treatments; Reading medical notes
HUMA 1443|Art Appreciation|3|9 to 12||Fall|ap-arth clep-hum|Elements of art; Materials; Periods and styles; Looking and describing
KINE 1273|Personal Wellness|3|9 to 12||Fall||Fitness; Sleep and stress; Food; Healthy habits; A personal plan
KINE 2913|Human Nutrition|3|9 to 12||Fall||Carbohydrates, fats and proteins; Vitamins; Digestion; Energy balance; Food through life
LETU 1071|Orientation and Strategies for Success|1|9 to 12||Summer, Fall||Planning time; Notes and reading; Preparing for tests; Finding help
MATH 0123|Intermediate Algebra|3|9 to 12||Summer, Fall|calg|Equations; Lines; Polynomials and factoring; Rational expressions; Radicals; Quadratics
MATH 1203|College Algebra|3|9 to 12|Intermediate Algebra|Summer, Fall|calg|Functions; Polynomials; Exponentials and logarithms; Systems; Modeling
MATH 1253|Trigonometry|3|9 to 12|Intermediate Algebra|Fall|cpre|Angles; Right triangles; Graphs; Identities; Law of Sines and Cosines
MATH 1303|Precalculus|3|9 to 12|Intermediate Algebra|Summer|cpre pc|Functions; Exponentials and logarithms; Trigonometry; Analytic geometry; Getting ready for limits
MATH 1423|Elementary Statistics|3|9 to 12|Intermediate Algebra|Summer, Fall|st|Describing data; Probability; Normal curve; Confidence intervals; Tests; Regression; Excel
MATH 1503|Calculus with Business Applications|3|9 to 12|College Algebra|Fall|ccal ab|Limits; Derivatives; Cost, revenue and profit; Best values; Integrals
MUSC 1303|Music Appreciation|3|9 to 12||Fall|clep-hum ap-music|Elements of music; Periods and composers; Instruments; Listening with a purpose
PHYS 1014|Physical Science with Lab|4|9 to 12|Intermediate Algebra|Summer, Fall|cnat sci8|Motion; Energy; Waves; Electricity; Atoms and reactions; Lab skills
SPAN 1113|Elementary Spanish I|3|9 to 12||Fall|spa1 clep-spa|Sounds; Greetings; Present tense; Family, food and school; Simple conversation
SPAN 2113|Intermediate Spanish I|3|9 to 12|Elementary Spanish II|Fall|spa1 clep-spa ap-spa|Past tenses; Commands; Longer reading; Short essays; Culture
BIBL 1033|Biblical Literature|3|11 and 12||Summer, Fall|lit5 lit9|The story of the Bible; Law, history and wisdom; Prophets; Gospels; Letters; Reading in context
BUSI 1173|Introduction to Business|3|11 and 12||Fall|ent ap-biz clep-mgt|Kinds of business; Entrepreneurs; Management; Marketing; Accounting and finance; Ethics
COSC 1303|Computer Science I|3|11 and 12||Summer, Fall|ap-csa|Variables; Conditions; Loops; Functions; Arrays; Testing
COSC 2103|Computer Science II|3|11 and 12|Computer Science I|Fall|ap-csa|Classes and objects; Lists and other structures; Recursion; Searching and sorting
CRIJ 1303|Introduction to Criminal Justice|3|11 and 12||Fall|clep-law|Law and crime; Police; Courts; Prisons; Justice and mercy; Ethics
ECON 2103|Macroeconomics|3|11 and 12||Fall|eco ap-macro clep-macro|Supply and demand; GDP; Inflation and jobs; Money and banks; Policy; Trade
ENGL 1013|English Composition I|3|11 and 12||Summer, Fall|clep-cc eng9 eng10|Thesis; Paragraphs; Essays of several kinds; Revision; Grammar
ENGL 1023|English Composition II|3|11 and 12|English Composition I|Summer, Fall|clep-cc ap-lang eng11|Research; Judging sources; Argument; Citation; The research paper
ENGL 2323|Survey of British Literature I|3|11 and 12|English Composition II|Fall|clep-englit lit10 lit11|Beowulf; Chaucer; Shakespeare; Donne; Milton; The 18th century
ENGR 1083|Should I Be an Engineer?|3|11 and 12||Summer, Fall|engf bld|What engineers do; Design; Problem solving; Kinds of engineering; Faith and work
HIST 2113|United States History I|3|11 and 12||Summer, Fall|clep-us1 ap-ush his11|Colonies; Revolution; Constitution; Early republic; Slavery; Civil War and Reconstruction
HIST 2213|Western Civilization I|3|11 and 12||Fall|clep-wc1 his9 his10|Ancient Near East; Greece; Rome; Early Church; Middle Ages; Reformation
PHYS 1113|General Physics I|3|11 and 12|College Algebra or Trigonometry, with the lab|Fall|ph1 sci11|Motion; Forces; Work and energy; Momentum; Rotation; Fluids or heat
PHYS 1111|General Physics I Lab|1|11 and 12|College Algebra, with General Physics I|Fall|ph1|Measuring; Error; Graphs; Motion, force and energy experiments; Lab reports
POLS 1003|State and Local Government|3|11 and 12||Summer, Fall|clep-gov|State constitutions; Governors and legislatures; Courts; Cities and counties; Budgets
POLS 2503|U.S. Government|3|11 and 12||Fall|clep-gov ap-gov|The Constitution; Congress; President; Courts; Elections; Rights
PSYC 2013|Introduction to Psychology|3|11 and 12||Fall|clep-psy ap-psych|Research; Brain; Learning; Memory; Personality; Disorders; Social life
PSYC 2143|Human Growth and Development|3|11 and 12||Fall|clep-hgd|Before birth; Childhood; Teen years; Adults; Old age; Theories
MATH 1903|Calculus I|3|12|College Algebra and Trigonometry|Fall|ab ccal|Limits; Derivatives; Rates; Best values; Integrals; The Fundamental Theorem
MATH 2003|Discrete Mathematics|3|12|College Algebra|Fall|dis|Logic; Proof; Sets; Counting; Graphs; Algorithms
`;
const L=[],by={};let e;TEXT.trim().split('\n').forEach(l=>{if(l[0]==='@'){const[id,kind,name,page,facts,ours,free,note]=l.slice(2).split('|');e=by[id]={id,kind,name,page,facts,note,ours:ours?ours.split(' '):[],free:free?free.split(' '):[],units:[]};L.push(e)}
 else if(l[0]==='=')e.units=by[l.slice(2)].units;
 else{const m=l.match(/^(.*?)(?: \[(.*?)\])?: (?=[^:]*$)(.*)$/);e.units.push({name:m[1],share:m[2],topics:m[3].split('; ')})}});
return{list:L,find:id=>by[id],LETU:LT.trim().split('\n').map(l=>{const[code,name,credits,who,first,terms,match,topics]=l.split('|');return{code,name,credits,who,first,terms,match:match?match.split(' '):[],topics:topics.split('; ')}})}})();
if(typeof module!=='undefined')module.exports=EXAMSITE;
