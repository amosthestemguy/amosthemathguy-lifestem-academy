// The course map of LIFE Academy Online: every subject, and a 40-week plan for each course (5 terms of 8 weeks, 5 days a week).
// To change a course, edit the text below. "# id|subject|line" starts a subject. "@ id|grades|title|line|ready portals|free links" starts a course.
// Then come 5 lines, one for each term: "Term title: week 1; week 2; ... week 8". A line that starts with "? " holds one big question for each term. checks/academy.js makes sure every course has 5 terms of 8 weeks.
const ACADEMY=(()=>{const TEXT=String.raw`
# science|Science|STEM Excellence. We study the world God made, by looking closely, measuring and testing.
@ sci5|5|Living Things|Plants, animals, the human body and how living things depend on each other.|cbio|
Looking at life: What makes something alive; Creation and the scientist's job; Using a hand lens and microscope; Cells, the small rooms of life; Plant cells and animal cells; Tissues, organs and systems; Sorting living things; Linnaeus and scientific names
Plants: Seeds and how they sprout; Roots and stems; Leaves and food from sunlight; Flowers and pollination; Fruits and how seeds travel; Trees through the year; Growing food at home; Garden project
Animals: Animals without backbones; Insects and spiders; Fish; Amphibians and reptiles; Birds and flight; Mammals; Animal behavior; Field journal project
The human body: Bones and joints; Muscles; Heart and blood; Lungs and breathing; Food and digestion; Brain and nerves; The senses; Staying healthy
Living together: Food chains and webs; Forests; Grasslands and deserts; Oceans and rivers; Decomposers and soil; Caring for creation; A local problem to solve; Year review and showcase
@ sci6|6|Earth and Space|Rocks, oceans, weather, the Moon, the planets and the stars.|env|
The solid Earth: Inside the Earth; Minerals; Rocks and the rock cycle; Soil; Fossils; Moving plates; Earthquakes; Volcanoes
Water: The water cycle; Rivers and valleys; Groundwater and wells; Oceans and currents; Tides; Ice and glaciers; Clean water for a community; Build a water filter
Air and weather: The atmosphere; Air pressure; Wind; Clouds and rain; Storms; Weather maps; Climate; Build a weather station
Sun, Moon and Earth: Day and night; Seasons; Phases of the Moon; Eclipses; How Eratosthenes measured the Earth; Calendars; Navigation by the stars; Build a sundial
Planets and stars: The inner planets; The outer planets; Moons, comets and asteroids; Copernicus, Galileo and Kepler; The Sun as a star; Stars and constellations; Galaxies; Year review and star party
@ sci7|7|Matter: First Steps in Chemistry|What things are made of, and how they change.|chem cche|
Matter: Measuring mass and volume; Density; Solids, liquids and gases; Changes of state; Pure substances and mixtures; Separating mixtures; Solutions; Kitchen chemistry project
Atoms: From Democritus to Dalton; Inside the atom; Elements and symbols; Mendeleev and the periodic table; Metals; Nonmetals; Isotopes; Build a model atom
Bonds and formulas: Why atoms join; Ionic compounds; Molecules; Chemical formulas; Naming compounds; Crystals; Plastics and long molecules; Grow a crystal
Reactions: Signs of a reaction; Lavoisier and conservation of mass; Balancing equations; Burning and rusting; Heat in and heat out; Fast and slow reactions; Catalysts; Reaction lab
Everyday chemistry: Acids; Bases; The pH scale; Neutralizing; Soap; Cooking and food; Safe water and medicine; Year review and showcase
@ sci8|8|Forces and Energy: First Steps in Physics|Motion, machines, heat, light, sound and electricity.|ph1|
Motion: Distance and speed; Velocity; Graphs of motion; Acceleration; Galileo and falling objects; Forces; Newton's first law; Build a ramp lab
Forces: Newton's second law; Newton's third law; Friction; Gravity and weight; Pressure; Floating and Archimedes; Flight; Build a boat or glider
Energy and machines: Work; Kinetic and potential energy; Conservation of energy; Power; Levers; Pulleys and wheels; Gears and inclined planes; Build a machine
Heat, sound and light: Temperature and heat; Conduction, convection and radiation; Waves; Sound; Light and shadow; Mirrors; Lenses and the eye; Build a simple instrument
Electricity and magnets: Static charge; Current and circuits; Series and parallel; Ohm's law; Magnets; Electromagnets; Motors and generators; Year review and energy project
@ sci9|9|Biology|Cells, genes, the body and the living world, at high school level.|bio cbio|https://openstax.org/details/books/biology-2e OpenStax Biology 2e
The chemistry of life: How biologists work; Water; Carbohydrates and fats; Proteins; Nucleic acids; Enzymes; pH and buffers; Enzyme lab
Cells: Cell structure; Membranes; Moving in and out; Photosynthesis; Respiration; Cell signals; The cell cycle; Microscope lab
Heredity: Mendel; Punnett squares; Beyond simple dominance; Meiosis; DNA and its discovery; From gene to protein; Mutations; Genetics problems
Order and origins: Classifying life; Bacteria and viruses; Fungi and plants; Animals; Natural selection: what exams ask; Origins: what we believe and why; Immunity and vaccines; Debate and essay
The living world: Populations; Communities; Energy in ecosystems; Cycles of matter; People and the environment; Farming and food; A local field study; Year review and exam practice
@ sci10|10|Chemistry|Atoms, bonds, reactions and energy, at high school level.|chem cche|https://openstax.org/details/books/chemistry-2e OpenStax Chemistry 2e
Atoms and the table: Measurement and units; Atomic structure; Electron arrangement; Light and electrons; Periodic trends; The mole; Molar mass; Flame test lab
Bonds and shapes: Ionic bonds; Covalent bonds; Lewis structures; Molecular shapes; Polarity; Forces between molecules; Metals and alloys; Model building
Reactions and amounts: Writing equations; Types of reaction; Stoichiometry; Limiting reactants; Percent yield; Solutions and molarity; Titration; Stoichiometry lab
Gases and energy: The gas laws; The ideal gas law; Kinetic theory; Heat and calorimetry; Hess's law; Reaction rates; Catalysts; Calorimetry lab
Balance and beyond: Equilibrium; Le Chatelier's principle; Acids and bases; Buffers; Redox; Batteries; Nuclear chemistry and medicine; Year review and exam practice
@ sci11|11|Physics|Mechanics, waves, electricity and modern physics, at high school level.|ph1 ph2 pcm pce|https://openstax.org/details/books/college-physics-2e OpenStax College Physics 2e
Motion and forces: Units and vectors; Motion in one dimension; Projectiles; Newton's laws; Friction and slopes; Circular motion; Gravitation; Motion lab
Energy and momentum: Work; Energy conservation; Power; Momentum; Collisions; Torque; Rotation; Collision lab
Fluids, heat and waves: Pressure; Buoyancy; Fluid flow; Temperature and heat; The laws of thermodynamics; Oscillations; Waves and sound; Pendulum lab
Electricity and magnetism: Charge and Coulomb's law; Electric fields; Potential; Circuits; Capacitors; Magnetic fields; Induction; Circuit lab
Light and modern physics: Reflection and refraction; Lenses; Interference; Special relativity; Photons; The atom; Radiation in medicine; Year review and exam practice
@ sci12|12|Astronomy|The sky, the planets, the stars and the history of our picture of the universe.||https://openstax.org/details/books/astronomy-2e OpenStax Astronomy 2e
The sky: The celestial sphere; Star charts; Seasons and time; The Moon's motion; Eclipses; Ancient astronomers; Angles and distances; Night sky journal
The laws of the sky: Ptolemy; Copernicus; Tycho and Kepler; Galileo; Newton and gravity; Orbits; Rockets and satellites; Orbit project
Light and telescopes: Light as a wave; Spectra; Doppler shift; Telescopes; Radio astronomy; Space telescopes; Reading an image; Build a simple telescope
The solar system: The Sun; Rocky planets; Giant planets; Moons and rings; Comets and asteroids; Planets around other stars; Missions to Mars; Mission design
Stars and galaxies: Brightness and distance; The H-R diagram; Lives of stars; Black holes; The Milky Way; Galaxies; Cosmology and creation; Year review and showcase
# history|History|Four time periods, studied in grades 5 to 8 and again, more deeply, in grades 9 to 12. Students read the great books of each period alongside it.
@ his5|5|Ancient History|2024 BC to AD 476. From Abraham's world to the fall of Rome in the west.||https://www.gutenberg.org/ebooks/674 Plutarch's Lives
First civilizations: How we know the past; Mesopotamia; Ur and the time of Abraham; Hammurabi's laws; Egypt and the Nile; Joseph and Moses; Nubia and Kush; The Indus Valley
Kingdoms: Israel's judges and kings; David and Solomon; Phoenicians and the alphabet; Assyria; Babylon and the exile; The Shang and Zhou in China; The Nok people of West Africa; Persia and Cyrus
Greece: Minoans and Mycenaeans; City-states; Athens and Sparta; The Persian Wars; Socrates, Plato and Aristotle; Euclid and Archimedes; Alexander the Great; Library of Alexandria project
Rome: The founding of Rome; The Republic; Hannibal and Carthage; Julius Caesar; Augustus; Roman roads and engineering; Daily life in Rome; Build an arch
The early church and the end of Rome: Jesus of Nazareth and his world; Paul and the first churches; Persecution; Han China and the Silk Road; Aksum becomes Christian; Constantine; Augustine of Africa; Rome falls, 476
@ his6|6|The Middle Ages|476 to 1476. Kingdoms, faith, trade and learning on three continents.||https://www.gutenberg.org/ebooks/10000 Magna Carta
After Rome: Europe after 476; Justinian and Constantinople; Monks and monasteries; Patrick and Ireland; Muhammad and the rise of Islam; Baghdad's House of Wisdom; Al-Khwarizmi and algebra; Tang China
Building kingdoms: Charlemagne; The Vikings; Alfred the Great; Ghana's gold trade; Song China's inventions; Castles and knights; Life on a manor; Build a castle model
Faith and conflict: The great cathedrals; The First Crusade; Saladin and Richard; Lalibela's rock churches; Maimonides; Francis and Dominic; Magna Carta; The first universities
A connected world: Genghis Khan; Marco Polo; Mali and Mansa Musa; Timbuktu; Great Zimbabwe; The Swahili coast; Ibn Battuta; Fibonacci and Arabic numerals
Change: The Black Death; The Hundred Years' War; Joan of Arc; The Aztecs and the Incas; Zheng He's voyages; Fall of Constantinople; Gutenberg's press; Year review and fair
@ his7|7|Early Modern History|1476 to 1776. Explorers, reformers, scientists and new nations.||https://www.gutenberg.org/ebooks/22400 Foxe's Book of Martyrs; https://www.gutenberg.org/ebooks/20203 Franklin's Autobiography
New worlds: The Renaissance; Leonardo da Vinci; Da Gama and Columbus; Spain in the Americas; The Kingdom of Kongo; Benin and its bronzes; Songhai; Map-making project
Reformation: Martin Luther; Calvin and Geneva; William Tyndale's Bible; Henry VIII and Elizabeth I; The Ottoman Empire; Mughal India; The Spanish Armada; Primary sources week
The scientific revolution: Copernicus; Vesalius and Harvey; Galileo; Kepler; Francis Bacon and Descartes; Pascal and Boyle; Newton; Science fair
Colonies and slavery: Jamestown; Plymouth; The Atlantic slave trade; Voices of the enslaved; Queen Nzinga; The English Civil War; Louis XIV; Tokugawa Japan
Toward revolution: The Enlightenment; Euler and the academies; The Great Awakening; The Seven Years' War; The Asante and Oyo; The steam engine; Taxes and protests; July 1776
@ his8|8|Modern History|1776 to 2026. Revolutions, industry, wars, freedom and the age of AI.||https://www.gutenberg.org/ebooks/2376 Up from Slavery
Revolutions: The American Revolution; The Constitution; The French Revolution; Haiti's revolution; Napoleon; Wilberforce and the slave trade; Latin American independence; Debate week
Industry and expansion: Factories; Railways; Westward expansion; Frederick Douglass and Harriet Tubman; The Civil War; Lincoln and emancipation; Samuel Ajayi Crowther; Inventors project
Empires and world war: The partition of Africa; Meiji Japan; Florence Nightingale and medicine; The First World War; The Russian Revolution; The Great Depression; The Second World War; The Holocaust
Freedom: The United Nations; India's independence; Ghana and Nigeria become free; The Cold War; The Civil Rights Movement; The space race; The end of apartheid; Oral history project
Our time: The Berlin Wall falls; The internet; The attacks of 11 September 2001; Smartphones; Global health; Africa's young nations today; The rise of AI; Your place in history
@ his9|9|Ancient History in Depth|2024 BC to AD 476, with original sources and longer essays.||https://www.gutenberg.org/ebooks/2707 Herodotus; https://www.gutenberg.org/ebooks/7142 Thucydides; https://www.gutenberg.org/ebooks/674 Plutarch's Lives; https://www.gutenberg.org/ebooks/2848 Josephus, Antiquities of the Jews; https://www.gutenberg.org/ebooks/45304 Augustine's City of God
Reading the past: Archaeology and evidence; Chronology and dates; Mesopotamian law; Egypt's Middle and New Kingdoms; The Exodus and its world; Hittites and treaties; Bronze Age collapse; Source essay
Israel and the empires: The united monarchy; Prophets and kings; Assyrian records; Nebuchadnezzar; Cyrus and the return; Kush rules Egypt; Zhou thought and Confucius; Research paper
The Greek mind: Homer's world; Solon to Pericles; Herodotus and Thucydides; The Peloponnesian War; Philosophy and politics; Greek mathematics; The Hellenistic age; Seminar week
The Roman achievement: The Roman constitution; The Punic Wars; The Gracchi; Cicero; From Republic to Empire; Roman law; Trade and provinces; Speech week
Christianity and transformation: Second Temple Judaism; The Gospels as sources; The early church; Tertullian and Origen in Africa; Diocletian and Constantine; Nicaea; Augustine's City of God; Why did Rome fall
@ his10|10|The Middle Ages in Depth|476 to 1476, with original sources and longer essays.||https://www.gutenberg.org/ebooks/38326 Bede's History; https://www.gutenberg.org/ebooks/10000 Magna Carta; https://www.gutenberg.org/ebooks/17611 Aquinas's Summa Theologica, part 1
Heirs of Rome: Boethius and Cassiodorus; Byzantium and Roman law; Benedict's Rule; The rise of Islam; The Umayyads and Abbasids; Translation in Baghdad; Bede; Source essay
Power and order: Charlemagne's empire; Feudal ties; The Investiture dispute; Normans; Kingdoms of the Sahel; The Song economy; The Heian court; Map and trade project
Reason and faith: Anselm; Abelard and the schools; Averroes and Maimonides; Aquinas; Oxford and Paris; Gothic engineering; The Crusades examined; Seminar week
Laws and nations: Magna Carta; Parliament; The Mongol empire; Mali and its scholars; Ethiopia's Solomonic kings; Hanseatic trade; Banking and double entry; Research paper
Crisis and renewal: Famine and plague; Peasants' revolts; Wycliffe and Hus; The Hundred Years' War; Constantinople 1453; Print; The early Renaissance; What did the Middle Ages build
@ his11|11|Early Modern History in Depth|1476 to 1776, with original sources and longer essays.||https://www.gutenberg.org/ebooks/274 Luther's Ninety-five Theses; https://www.gutenberg.org/ebooks/45001 Calvin's Institutes; https://www.gutenberg.org/ebooks/1232 Machiavelli's The Prince; https://www.gutenberg.org/ebooks/7370 Locke's Second Treatise
Renaissance and encounter: Florence; Machiavelli and Erasmus; Portuguese West Africa; Conquest of Mexico and Peru; Las Casas; The Columbian exchange; Kongo's letters; Source essay
Reform and conflict: Luther's writings; Calvin's Institutes; The Council of Trent; Wars of religion; The Dutch Republic; The Thirty Years' War; Westphalia; Seminar week
The new science: Copernicus to Kepler; Galileo's trial; Bacon's method; Descartes and geometry; The Royal Society; Newton's Principia; Leibniz and calculus; Research paper
The Atlantic world: Plantation economies; The Middle Passage; Olaudah Equiano; Resistance; Colonial America; Mercantilism; Asante, Dahomey and Oyo; Numbers and testimony
The age of ideas: Hobbes and Locke; Montesquieu; Rousseau; Adam Smith; Edwards and Whitefield; The industrious revolution; The road to 1776; The Declaration examined
@ his12|12|Modern History in Depth|1776 to 2026, with original sources and longer essays.||https://www.gutenberg.org/ebooks/1404 The Federalist Papers; https://www.gutenberg.org/ebooks/15679 Burke on the French Revolution; https://www.gutenberg.org/ebooks/3300 Adam Smith's Wealth of Nations; https://www.gutenberg.org/ebooks/815 Tocqueville's Democracy in America
Liberty and revolution: The Federalist Papers; The French Declaration of Rights; Burke and Paine; Toussaint Louverture; Abolition; Congress of Vienna; Nationalism; Source essay
The industrial century: Capital and labor; Marx and his critics; The American Civil War; Reconstruction; Empire in Africa; Empire in Asia; Women and the vote; Seminar week
The age of catastrophe: Causes of 1914; Versailles; Communism in power; Fascism; The Second World War; The Holocaust; Hiroshima; Research paper
Freedom and rivalry: The Universal Declaration; Decolonization; Nkrumah, Azikiwe and Nyerere; Korea and Vietnam; Martin Luther King Jr.; Mandela; 1989; Oral history archive
The digital age: Computing from Turing; Globalization; The internet; 2001 and after; Pandemics; China and India rising; Artificial intelligence; What should we build next
# literature|Great Books and Literature|Eight years with the great books of Western civilization, from grade 5 to grade 12. Whole books, read slowly and discussed, starting with the Bible. The books come from the Harvard Classics and the kind of list Mortimer Adler made. They are in the public domain, so they are free to read.
@ lit5|5|Ancient Stories|The Bible, Aesop, the Greek myths and the Odyssey, for first readers of great books.||https://www.gutenberg.org/ebooks/21 Aesop's Fables; https://www.gutenberg.org/ebooks/1727 The Odyssey; https://www.gutenberg.org/ebooks/976 Hawthorne's Tanglewood Tales
Beginnings: Creation; Noah and Babel; Abraham; Joseph and his brothers; Moses and the Exodus; The Ten Commandments; Joshua; Write a story of beginnings
Heroes of Israel: Gideon and Deborah; Ruth; Samuel; David and Goliath; Solomon asks for wisdom; Elijah; Daniel; Esther
Fables and myths: Aesop: animals; Aesop: wisdom; Perseus; Theseus; Hercules; Jason; King Midas; Write a fable
The Odyssey: Telemachus; The Cyclops; Circe; The Sirens; Scylla and Charybdis; Home to Ithaca; The bow; Dramatic reading
Wisdom and good news: Psalms; Proverbs; Parables of Jesus; The Gospel of Luke; Acts; Livy: Cincinnatus; Livy: Horatius; Year review and recital
? What does it mean that God made the world good? | What makes a hero: strength, or trust in God? | What does this story warn us about? | Why does Odysseus want to go home so much? | What is wisdom, and how do you get it?
@ lit6|6|Tales of the Middle Ages|Beowulf, King Arthur, Roland, Robin Hood, and the pilgrims of Chaucer and Dante.||https://www.gutenberg.org/ebooks/16328 Beowulf; https://www.gutenberg.org/ebooks/1251 Malory's Le Morte d'Arthur; https://www.gutenberg.org/ebooks/391 The Song of Roland; https://www.gutenberg.org/ebooks/10148 Pyle's Robin Hood; https://www.gutenberg.org/ebooks/1653 The Imitation of Christ
Monsters and heroes: Beowulf: Grendel; Beowulf: Grendel's mother; Beowulf: the dragon; Patrick's Confession; Caedmon's hymn; Bede: the sparrow in the hall; Old English riddles; Write a riddle
King Arthur: The sword in the stone; Guinevere; Lancelot; The Round Table; The Grail; Gawain and the Green Knight; The death of Arthur; Honor essay
Songs and legends: Roland: the king's war; Roland: the horn; Roland: the end; Robin Hood: the merry men; Robin Hood and Little John; Robin Hood and the king; Sir Patrick Spens; Tell a story aloud
Pilgrims and poets: The Canterbury pilgrims; The Nun's Priest's Tale; Francis's Canticle of the Sun; The Little Flowers of Saint Francis; Dante for young readers: the journey; Dante: the mountain; Dante: the stars; Poem week
Plays and prayers: What is drama; Everyman: the summons; Everyman: the reckoning; Thomas à Kempis: humility; Thomas à Kempis: the quiet heart; Staging a scene; Performance; Year review and recital
? Is it brave to fight when you may lose? | What does a knight owe to his king, his friends and God? | When is it right to break a rule? | Why do people go on a pilgrimage? | What can you take with you when you die?
@ lit7|7|Voices of the Early Modern World|The Pilgrim's Progress, Shakespeare, Robinson Crusoe and Don Quixote.||https://www.gutenberg.org/ebooks/131 The Pilgrim's Progress; https://www.gutenberg.org/ebooks/1514 A Midsummer Night's Dream; https://www.gutenberg.org/ebooks/521 Robinson Crusoe; https://www.gutenberg.org/ebooks/996 Don Quixote; https://www.gutenberg.org/ebooks/20203 Franklin's Autobiography
The Pilgrim's Progress: Bunyan in prison; The Slough of Despond; The Interpreter's house and the Cross; Apollyon; Vanity Fair; Doubting Castle; The Celestial City; Allegory essay
Shakespeare's comedy: Shakespeare's world; Dream: act 1; Dream: act 2; Dream: act 3; Dream: act 4; Dream: act 5; Learn a speech; Performance
Poems: What a sonnet is; Shakespeare's sonnets; George Herbert; John Donne; John Milton; Anne Bradstreet; Isaac Watts; Write a sonnet
Robinson Crusoe: Defoe's life; The shipwreck; Building a life; Reading the Bible alone; The footprint; Friday; Rescue; Survival project
Truth and wit: Don Quixote: windmills; Don Quixote: Sancho; La Fontaine's fables; Gulliver in Lilliput; Phillis Wheatley; Olaudah Equiano; Franklin's Autobiography; Year review and recital
? What burden does Christian carry, and how does he lose it? | Why do people fall in love so foolishly in this play? | Why say something in a poem instead of a plain sentence? | What does Crusoe learn when he is alone with God? | Is Don Quixote foolish, noble, or both?
@ lit8|8|Modern Classics|Great stories, poems and speeches from 1776 to the early 1900s.||https://www.gutenberg.org/ebooks/23 Narrative of Frederick Douglass; https://www.gutenberg.org/ebooks/2376 Up from Slavery; https://www.gutenberg.org/ebooks/46 A Christmas Carol; https://www.gutenberg.org/ebooks/120 Treasure Island
Freedom: The Declaration as writing; Washington's Farewell Address; Douglass: childhood; Douglass: learning to read; Douglass: freedom; Lincoln at Gettysburg; Booker T. Washington: Up from Slavery; Write a speech
Dickens: Dickens's London; Carol: Marley; Carol: the past; Carol: the present; Carol: the future; Carol: a changed man; Hans Christian Andersen; Generosity essay
Poets: Wordsworth; Tennyson; Longfellow; Emily Dickinson; Christina Rossetti; Paul Laurence Dunbar; Robert Frost; Poem anthology
Short stories: Hawthorne: The Great Stone Face; Edgar Allan Poe; Mark Twain; Tolstoy: What Men Live By; O. Henry; Anton Chekhov; Jack London; Write a short story
Adventure and wonder: Stevenson's life; Treasure Island: the map; Treasure Island: the sea; Treasure Island: the island; George MacDonald; Chesterton's Father Brown; My reading list for life; Year review and showcase
? Why did learning to read change Frederick Douglass's life? | Can a selfish person really change? | What does this poem help you see? | What do people live by? | Is Long John Silver a good man or a bad one?
@ lit9|9|Ancient Literature in Depth|The Bible, Homer, Sophocles, Plato, Virgil and Plutarch.||https://www.gutenberg.org/ebooks/6130 The Iliad; https://www.gutenberg.org/ebooks/31 Plays of Sophocles; https://www.gutenberg.org/ebooks/1656 Plato's Apology; https://www.gutenberg.org/ebooks/228 The Aeneid; https://www.gutenberg.org/ebooks/674 Plutarch's Lives; https://www.gutenberg.org/ebooks/2680 Marcus Aurelius's Meditations
The Bible as literature: Hebrew poetry; Genesis as story; Exodus; Samuel and Kings; Job: the question; Job: the answer; Isaiah; Comparison essay
The Iliad: The world of epic; Books 1 to 4; Books 5 to 8; Books 9 to 12; Books 13 to 16; Books 17 to 20; Books 21 to 24; Seminar
Greek drama: The theater; Aeschylus; Oedipus the King, part 1; Oedipus the King, part 2; Antigone, part 1; Antigone, part 2; Aristotle's Poetics; Staged reading
Greek and Roman prose: Herodotus; Thucydides: the funeral oration; Plato's Apology; Plato's Crito; Plato's cave; Cicero on friendship; Marcus Aurelius; Essay
Virgil and after: Aeneid 1 and 2; Aeneid 4; Aeneid 6; Aeneid 12; Plutarch's Lives; Epictetus; The Gospel of John; Year review
? How does Job speak to God when he suffers? | What does anger cost Achilles? | Must Antigone obey the king or a higher law? | Is it worse to suffer wrong or to do wrong? | What does Aeneas give up to do his duty?
@ lit10|10|Medieval Literature in Depth|Augustine, Beowulf, Dante, Chaucer and Thomas à Kempis.||https://www.gutenberg.org/ebooks/3296 Augustine's Confessions; https://www.gutenberg.org/ebooks/16328 Beowulf; https://www.gutenberg.org/ebooks/1001 Dante's Hell; https://www.gutenberg.org/ebooks/1002 Dante's Purgatory; https://www.gutenberg.org/ebooks/1003 Dante's Paradise; https://www.gutenberg.org/ebooks/2383 The Canterbury Tales; https://www.gutenberg.org/ebooks/1653 The Imitation of Christ
Early voices: Augustine's Confessions: the search; Augustine's Confessions: the garden; Boethius; Beowulf, part 1; Beowulf, part 2; The Dream of the Rood; Old English and our words; Essay
Romance and song: The Song of Roland, part 1; The Song of Roland, part 2; The Cid; Chrétien de Troyes; Gawain, part 1; Gawain, part 2; Malory; Seminar
Dante's Inferno: Dante's life; Cantos 1 to 5; Cantos 6 to 11; Cantos 12 to 17; Cantos 18 to 23; Cantos 24 to 29; Cantos 30 to 34; Justice essay
Purgatory and Paradise: Purgatorio: the climb; Purgatorio: love; Purgatorio: Beatrice; Paradiso: the planets; Paradiso: Aquinas and Francis; Paradiso: light; Paradiso: the vision; Map of a journey
Chaucer and the Christian life: Middle English aloud; The General Prologue; The Knight's Tale; The Pardoner's Tale; Julian of Norwich; The Imitation of Christ, part 1; The Imitation of Christ, part 2; Year review
? Why is the heart restless until it rests in God? | Does courage need wisdom? | Does the punishment fit the sin in Dante's Hell? | How does love lead Dante upward? | What does the love of money do to the three men in the Pardoner's Tale?
@ lit11|11|Early Modern Literature in Depth|Shakespeare, Milton, Cervantes, Pascal and Bunyan.||https://www.gutenberg.org/ebooks/1533 Macbeth; https://www.gutenberg.org/ebooks/1524 Hamlet; https://www.gutenberg.org/ebooks/20 Paradise Lost; https://www.gutenberg.org/ebooks/996 Don Quixote; https://www.gutenberg.org/ebooks/18269 Pascal's Pensées; https://www.gutenberg.org/ebooks/131 The Pilgrim's Progress; https://www.gutenberg.org/ebooks/654 Bunyan's Grace Abounding
Macbeth: Tragedy; Act 1; Act 2; Act 3; Act 4; Act 5; Ambition; Performance and essay
Hamlet: Revenge plays; Act 1; Act 2; Act 3; Act 4; Act 5; Conscience; Critical essay
Paradise Lost: Milton's life; Book 1; Book 2; Book 3; Book 4; Book 9; Books 10 and 12; Seminar
Prose and argument: Montaigne; Bacon's essays; Don Quixote, part 1; Don Quixote, part 2; Pascal's Pensées; Areopagitica; Swift's A Modest Proposal; Write a satire
Pilgrims and preachers: Donne; Herbert; The Pilgrim's Progress in depth; The Pilgrim's Progress, part 2: Christiana; Grace Abounding; Jonathan Edwards; Samuel Johnson; Year review
? How does one sin lead Macbeth to the next? | Why does Hamlet wait? | Why did Adam and Eve fall, and what hope are they given? | What can reason show us about God, and where does it stop? | How is the Christian life like a journey?
@ lit12|12|Modern Literature in Depth|Austen, Shelley, Dostoevsky, Hawthorne, Melville and Chesterton.||https://www.gutenberg.org/ebooks/1342 Pride and Prejudice; https://www.gutenberg.org/ebooks/84 Frankenstein; https://www.gutenberg.org/ebooks/28054 The Brothers Karamazov; https://www.gutenberg.org/ebooks/25344 The Scarlet Letter; https://www.gutenberg.org/ebooks/2701 Moby-Dick; https://www.gutenberg.org/ebooks/130 Chesterton's Orthodoxy
Austen and the novel: Austen's England; Pride and Prejudice, volume 1; Volume 2; Volume 3; Irony; Marriage and money; Character study; Essay
Frankenstein and the machine: Mary Shelley; Volume 1; Volume 2; Volume 3; Who is responsible; Frankenstein and AI; Coleridge's Ancient Mariner; Debate
Dostoevsky: Russia in 1880; Karamazov, part 1; Karamazov, part 2; The Grand Inquisitor; Karamazov, part 3; Karamazov, part 4; Faith and doubt; Seminar
American voices: The Scarlet Letter, part 1; The Scarlet Letter, part 2; Moby-Dick, part 1; Moby-Dick, part 2; Moby-Dick, part 3; Emily Dickinson; Douglass and Booker T. Washington; Comparison essay
Faith and the future: Tolstoy: The Death of Ivan Ilyich; Gerard Manley Hopkins; Chesterton's Orthodoxy, part 1; Chesterton's Orthodoxy, part 2; Writing in the age of AI; Reading for life; Final project; Presentation
? How do pride and first impressions blind us? | What do we owe to the things we make? | How does Alyosha answer Ivan? | What does hidden sin do to a person? | What makes a life well lived?
# english|English|Grammar, vocabulary, writing and speaking, one step at a time. The models are passages from the great books of the same year.
@ eng5|5|Grammar and Writing 1|Parts of speech, clear sentences and good paragraphs.||
The sentence: What a sentence is; Subjects and predicates; Four kinds of sentence; Nouns; Plural nouns; Possessive nouns; Capital letters; Write a description
Words that do the work: Verbs; Helping verbs; Verb tenses; Irregular verbs; Subject and verb agreement; Pronouns; Pronoun agreement; Write a story
Words that add detail: Adjectives; Comparing with adjectives; Adverbs; Prepositions; Prepositional phrases; Conjunctions; Interjections; Write a letter
Punctuation and spelling: End marks; Commas in a list; Commas in dates and places; Quotation marks; Apostrophes; Prefixes; Suffixes; Editing week
Paragraphs: Topic sentences; Details; Order; Joining ideas; How-to writing; Short research; Speaking aloud; Year portfolio
@ eng6|6|Grammar and Writing 2|Phrases, clauses and the short essay.||
Stronger sentences: Review of parts of speech; Direct objects; Indirect objects; Linking verbs; Compound subjects and verbs; Compound sentences; Fragments and run-ons; Write a narrative
Phrases and clauses: Phrases; Independent clauses; Dependent clauses; Complex sentences; Relative pronouns; Commas with clauses; Combining sentences; Write a report
Word study: Greek roots; Latin roots; Synonyms and shades of meaning; Homophones; Context clues; Dictionaries; Figurative language; Vocabulary fair
The essay: Reading a prompt; The thesis; The introduction; Body paragraphs; The conclusion; Revising; Proofreading; Finished essay
Research and speech: Asking a question; Finding sources; Taking notes; Citing sources; Outlining; Writing the report; Giving a talk; Year portfolio
@ eng7|7|Grammar and Writing 3|Verbals, style and argument.||
Precise grammar: Active and passive voice; Verb mood; Perfect tenses; Pronoun case; Who and whom; Modifiers in the right place; Parallel structure; Editing workshop
Verbals: Participles; Participial phrases; Gerunds; Infinitives; Appositives; Semicolons; Colons; Style workshop
Argument: Claims; Reasons; Evidence; Counterarguments; Logical mistakes; Persuasive appeals; Drafting; Argument essay
Writing about books: Summary; Theme; Character; Setting; Quoting well; Comparing two texts; Drafting; Literary essay
Voice: Tone; Word choice; Cutting extra words; Dialogue; Poetry forms; Memoir; Speech contest; Year portfolio
@ eng8|8|Grammar and Writing 4|Full review of grammar, longer papers and debate.||
Grammar mastery: Eight parts of speech; Sentence patterns; Diagramming; Clauses; Verbals; Agreement; Punctuation; Mastery test
Expository writing: Definition; Process; Cause and effect; Compare and contrast; Classification; Using data; Drafting; Finished paper
Research paper: Choosing a question; Judging sources; Note cards; Outline; Citation; First draft; Revision; Final paper
Rhetoric: Ethos, logos and pathos; Great speeches; Structure; Repetition and rhythm; Debate rules; Debate one; Debate two; Speech
Writing with AI: What AI can and cannot do; Honest use; Checking facts; Your voice first; Editing with help; Giving credit; A paper by hand; Year portfolio
@ eng9|9|Composition 1|The high school essay.||
Foundations: Diagnostic essay; Sentence review; Paragraph unity; Thesis; Structure; Evidence; Revision; Timed essay
Narrative and description: Scenes; Detail; Dialogue; Point of view; Pacing; Personal essay; Workshop; Final draft
Analysis: Close reading; Annotating; Analyzing language; Analyzing structure; Quoting; Drafting; Workshop; Final draft
Argument: Issues; Claims; Evidence; Opposing views; Fallacies; Drafting; Workshop; Final draft
Vocabulary and speech: Roots 1; Roots 2; Academic words; Grammar in context; Presentations; Listening; Interview; Portfolio
@ eng10|10|Composition 2|Research, style and public speaking.||
Style: Sentence variety; Emphasis; Clarity; Concision; Figures of speech; Imitation; Editing; Style essay
Research: Questions; Databases; Evaluating sources; Synthesis; Outlining; Drafting; Citation; Research paper
Rhetorical analysis: Audience and purpose; Appeals; Diction; Syntax; Analyzing a speech; Analyzing an ad; Drafting; Analysis essay
Public speaking: Structure; Delivery; Visual aids; Informative speech; Persuasive speech; Impromptu; Debate; Speech day
Exam grammar: Agreement; Verb form; Modifiers; Punctuation; Transitions; Word choice; Timed practice; Portfolio
@ eng11|11|Language and Composition|Rhetoric and argument at college level.|sat act|
Reading like a writer: The rhetorical situation; Claims; Evidence; Organization; Style; Annotating; Discussion; Essay
Rhetorical analysis: Speeches; Letters; Essays; Satire; Science writing; Timed writing; Workshop; Final essay
Argument: Defining terms; Building a case; Counterargument; Qualifying; Using experience; Timed writing; Workshop; Final essay
Synthesis: Reading six sources; Charts and images; Conversation of sources; Planning; Timed writing; Citing; Workshop; Final essay
Exam practice: Multiple choice 1; Multiple choice 2; Editing questions; Full practice 1; Review 1; Full practice 2; Review 2; Portfolio
@ eng12|12|Writing for Life and Work|Applications, proposals, technical writing and a senior thesis.||
Real-world writing: Letters and email; Resumes; Application essays; Interviews; News writing; Opinion writing; Grant writing; Portfolio
Technical writing: Instructions; Lab reports; Describing data; Specifications; Diagrams and captions; User guides; Testing a guide; Final guide
Proposals: Naming a problem; Listening to a community; Describing a solution; Budget; Timeline; Pitch; Revision; Final proposal
Senior thesis 1: Question; Reading; Annotated sources; Outline; Chapter 1; Chapter 2; Workshop; Full draft
Senior thesis 2: Revision; Evidence check; Style; Citation; Final copy; Preparing the defense; Practice; Thesis defense
# languages|Foreign languages|Speak, listen, read and write a little every day.
@ spa1|5 to 12|Spanish 1|First-year Spanish.||
Hello: Sounds and letters; Greetings; Names and spelling; Numbers to 30; Days and dates; Classroom words; Simple questions; Conversation 1
People: Family; Nouns and gender; Articles; Ser; Adjectives; Descriptions; Possessives; Conversation 2
Daily life: Present tense -ar; Present tense -er and -ir; Telling time; School; Food; Tener; Gustar; Conversation 3
Places: Estar; Ir and future plans; In town; Directions; Weather; Clothes; Shopping and numbers to 1,000; Conversation 4
Stories: Stem-changing verbs; Reflexive verbs; Past events 1; Past events 2; Travel; Songs and poems; Psalm 23 in Spanish; Final conversation
@ fre1|5 to 12|French 1|First-year French.||
Hello: Sounds and accents; Greetings; Names and spelling; Numbers to 30; Days and dates; Classroom words; Simple questions; Conversation 1
People: Family; Nouns and gender; Articles; Être; Adjectives; Descriptions; Possessives; Conversation 2
Daily life: Verbs in -er; Avoir; Telling time; School; Food; Some and any; Aimer; Conversation 3
Places: Aller and future plans; In town; Directions; Weather; Faire; Clothes; Shopping and numbers to 1,000; Conversation 4
Stories: Verbs in -ir and -re; Reflexive verbs; Past events 1; Past events 2; French-speaking Africa; Songs and poems; Psalm 23 in French; Final conversation
# philosophy|Philosophy and AI ethics|How to think, what is true, and how to live well with powerful tools.
@ phi5|5 to 6|Thinking Well|First steps in logic and wisdom.||
Good questions: What is thinking; Asking why; Facts and opinions; Reasons; Examples; Definitions; Listening; Question journal
Clear reasoning: If and then; All, some and none; Putting reasons in order; Spotting a gap; Guessing and checking; Puzzles 1; Puzzles 2; Puzzle day
Common mistakes: Attacking the person; Everyone does it; Only two choices; Jumping to conclusions; False causes; Tricky words; Ads; Find a fallacy
Wisdom: Proverbs; Courage; Honesty; Fairness; Self-control; Friendship; Gratitude; Wisdom essay
Big questions: What is real; How do I know; What is good; What is beautiful; Why am I here; What is a person; Can a machine think; Year review
@ ai7|7 to 8|AI and You|How AI works, and how to use it honestly and safely.||
What AI is: Computers and rules; A short history from Turing; Data; Patterns; Learning from examples; Language models; Pictures and sound; AI around us
The math inside: Averages and prediction; Lines of best fit; Weights; Error; Probability; Sorting with data; Small neural networks; Train a tiny model on paper
Using AI well: Good questions; Checking answers; Mistakes AI makes; Learning, not copying; Privacy; Passwords and safety; Screen time; My AI rules
Right and wrong: Fairness; Bias in data; Fake images; Who is responsible; Work and jobs; Truth; The value of a person; Class debate
Build: Find a local problem; Talk to people; Plan; Collect data safely; Build; Test; Improve; Show your project
@ phi9|9 to 10|History of Philosophy|The great conversation from the Greeks to today.||
The Greeks: The first philosophers; Pythagoras; Socrates; Plato on knowledge; Plato's Republic; Aristotle on nature; Aristotle on virtue; Seminar
Faith and reason: Stoics and Epicureans; Augustine; Boethius; Avicenna and Averroes; Anselm; Aquinas on God; Aquinas on law; Seminar
The modern turn: Bacon; Descartes; Pascal; Locke; Leibniz; Hume; Kant; Seminar
The nineteenth century: Hegel; Mill and utility; Kierkegaard; Marx; Nietzsche; Frege and logic; Du Bois; Seminar
The twentieth century and now: Russell; Wittgenstein; Existentialism; Popper and science; African philosophy; C. S. Lewis; Plantinga; Seminar
@ phi11|11 to 12|The Branches of Philosophy|Logic, knowledge, reality, ethics, politics and beauty.||
Logic: Arguments; Validity; Syllogisms; Truth tables; Proofs in logic; All and some; Induction; Logic test
Knowledge: Belief and truth; Skepticism; Reason; Experience; Testimony; Science; Faith and evidence; Essay
Reality: Being; Cause; Mind and body; Free will; Personal identity; Time; Arguments about God; Essay
Ethics: Is morality real; Virtue; Duty; Consequences; Christian ethics; Medical ethics; Business ethics; Case studies
Politics and beauty: Justice; Rights; Law; Democracy; What is art; Beauty; Philosophy of mathematics; Final paper
@ aie|9 to 12|AI Ethics|Judgment for people who will build and use AI.||
Foundations: What makes an action right; People made in God's image; Duty and consequence; Virtue; Tools and their makers; A short history of AI; How models learn; Case study
Data and fairness: Where data comes from; Consent; Privacy; Bias; Measuring fairness; Missing people; Health data; Audit a dataset
Truth and trust: Mistakes and false answers; Explaining a decision; Deepfakes; News; Copyright; Cheating and learning; Trust; Case study
Work and power: Jobs; Weapons; Surveillance; Law and regulation; Global access; AI in Africa; Companies and duty; Debate
Building well: Safety; Testing; People in the loop; Design for the poor; Energy use; Writing a code of ethics; Community project; Presentation
# business|Business and entrepreneurship|Find a real problem, serve people well, and keep honest books. Students learn to start a business, run it and manage money.
@ mon5|5 to 6|Money, Work and Making|Earn, save, give and make your first product.||https://www.gutenberg.org/ebooks/43855 The Way to Wealth, by Benjamin Franklin
Work and money: Why God gave us work; Needs and wants; What money is; Earning; Saving in a jar and a bank; Giving; Spending wisely; My money plan
Making things: Look for a problem; Ask three people; Draw an idea; Make a model; Test it; Make it better; Name it; Show it
Selling honestly: Who is my customer; Telling the truth; Setting a price; Cost and profit; Making a sign; Serving politely; A practice sale; Counting the money
Keeping records: Money in and money out; A simple table; Receipts; Adding and checking; Percentages in shops; Reading a graph; A weekly report; Test
My first market day: Choose a product; Plan the costs; Make it; Set the price; Invite people; Market day; Count and give; Thank people and review
@ biz7|7 to 8|Start a Small Business|One small, real business in one year, with a parent or teacher beside you.||https://openstax.org/details/books/entrepreneurship OpenStax Entrepreneurship
Find a problem worth solving: What entrepreneurs do; Stories of builders; Problems near me; Talking to people; Choosing one problem; Three possible solutions; The smallest test; What I learned
Plan it: Who will buy; What makes it different; Costs to start; Costs for each item; Price; Break-even; One-page plan; Present the plan
Make and sell: Make the first ten; Quality; A simple brand; Words that tell the truth; First customers; Listening to complaints; Making it better; Sales report
Run it: Time and tasks; Keeping records; Stock; Profit and loss; Working with others; Keeping promises; Safety and rules; Midyear check
Grow it: Using a spreadsheet; Using AI honestly; A website or flyer; Working with a shop; Saving to grow; Giving back; Final report; Showcase
@ pfin|9 to 10|Personal Finance|Run your own money well before you run a company.||
Earning and planning: Work and calling; Reading a pay slip; Taxes; Goals; A budget; Tracking spending; Giving; Test 1
Banking and saving: Accounts; Simple interest; Compound interest; The rule of 72; Emergency fund; Fees; Online safety and scams; Test 2
Borrowing: What credit is; Credit cards; Loan payments; Credit reports; Student loans; Getting out of debt; Co-signing; Test 3
Protecting and investing: Insurance; Risk; Stocks; Bonds; Index funds; Retirement; Inflation; Test 4
Big decisions: Paying for college; Dual credit, AP and CLEP savings; Buying a car; Renting; Buying a home; Money in marriage; A ten-year plan; Final project
@ ent|9 to 12|Entrepreneurship|Build a company that solves a problem in your community.||https://openstax.org/details/books/entrepreneurship OpenStax Entrepreneurship; https://openstax.org/details/books/introduction-business-2e OpenStax Introduction to Business 2e
Opportunity: The entrepreneur's mind; Problems and markets; Talking to customers; Patterns in what they say; Ideas; Choosing; The value you offer; Pitch 1
Test: A simple prototype; A test with real people; Measuring; Change or keep going; Business model; Competition; Prices; Pitch 2
Build: Kinds of ownership; Licenses and taxes; Contracts; A team; Suppliers; Operations; Quality; Midyear review
Sell: Brand; Story; Website; Social media; Selling in person; Serving customers; Repeat customers; Sales review
Last: Accounts; Cash flow; Raising money; Ethics and faith at work; Hiring; Growth; Failing and starting again; Final business and showcase
@ acc|10 to 12|Accounting|The language of business, from the first entry to the full statements.||https://openstax.org/details/books/principles-financial-accounting OpenStax Principles of Financial Accounting
The accounting cycle: What accounting is; The accounting equation; Debits and credits; Journal entries; The ledger; Trial balance; Practice set 1; Test 1
Adjusting and closing: Accruals; Deferrals; Depreciation; Adjusting entries; Financial statements; Closing entries; Practice set 2; Test 2
Assets: Cash and controls; Bank reconciliation; Receivables; Bad debts; Inventory methods; Property and equipment; Practice set 3; Test 3
Debts and owners: Payables; Payroll; Notes and interest; Bonds; Stock; Dividends; Practice set 4; Test 4
Reading a company: Cash flow statement; Operating section; Investing and financing; Ratios; Comparing two companies; Ethics and fraud; CLEP practice; Final exam
@ mgt|10 to 12|Management|Plan, organize, lead and check, with people treated as people.||https://openstax.org/details/books/principles-management OpenStax Principles of Management
Managers and history: What managers do; Servant leadership; Early management thinkers; Systems; Ethics; The world around a business; Decisions; Test 1
Planning: Mission; Goals; Strategy; Forecasts; Budgets; Projects; Risk; Test 2
Organizing: Structure; Authority; Hiring; Training; Pay; Job law; Culture; Test 3
Leading: Leadership styles; Motivation; Communication; Teams; Conflict; Change; Coaching; Test 4
Controlling and today: Quality; Schedules; Productivity; Information systems; Working across nations; AI at work; CLEP practice; Final exam
@ mkt|10 to 12|Marketing|Know people, serve them and tell the truth about what you sell.||https://openstax.org/details/books/principles-marketing OpenStax Principles of Marketing
Customers: What marketing is; Ethics; The environment; How people buy; How businesses buy; Research questions; Surveys; Test 1
Strategy: Segments; Target; Position; Brand; Product life; New products; Services; Test 2
Price and place: Cost and price; Value; Price changes; Channels; Shops; Shipping; Online stores; Test 3
Promotion: Message; Advertising; Selling; Public relations; Social media; Email; A campaign; Test 4
Do it: Data; Measuring results; A real client; Plan; Create; Launch; CLEP practice; Final exam
@ blaw|11 to 12|Business Law and Ethics|What is legal, what is right, and how to keep your word.||https://openstax.org/details/books/business-law-i-essentials-2e OpenStax Business Law I Essentials; https://openstax.org/details/books/business-ethics OpenStax Business Ethics
Law and courts: Where law comes from; Biblical and Roman roots; Common law; The Constitution and business; Courts; A lawsuit; Settling disputes; Test 1
Contracts 1: Offer; Acceptance; Consideration; Who may agree; Legal purpose; Written contracts; Real consent; Test 2
Contracts 2: Performance; Breach; Remedies; Third parties; Sales of goods; Warranties; Reading a real contract; Test 3
Wrongs and duties: Intentional torts; Negligence; Product liability; Business crimes; Consumer law; Job law; Competition law; Test 4
Owning and leading: Sole owner and partners; LLC and corporation; Agency; Patents, copyrights and trademarks; Privacy; Ethics cases; CLEP practice; Final exam
@ eco|10 to 12|Economics|How people, markets and nations use what they have.||https://openstax.org/details/books/principles-economics-3e OpenStax Principles of Economics 3e; https://www.gutenberg.org/ebooks/3300 The Wealth of Nations, by Adam Smith
Choices and markets: Scarcity; Trade; Demand; Supply; Balance; Elasticity; Price controls; Test 1
Firms: Costs; Perfect competition; Monopoly; Monopolistic competition; Oligopoly; Labor; Capital; Test 2
Government and the poor: Externalities; Public goods; Taxes; Poverty; Property and freedom; Adam Smith; Schools of thought; Test 3
The whole economy: GDP; Unemployment; Inflation; Growth; Aggregate demand and supply; The business cycle; Fiscal policy; Test 4
Money and nations: Money; Banks; Central banks; Trade; Exchange rates; Development in Africa; AP and CLEP practice; Final exam
# engineering|Engineering and building|College-level engineering, and projects that solve real problems in your community.
@ bld|5 to 8|Build and Solve|One community problem at a time, from idea to working model.||
See the problem: Walk your community; Interview people; Choose one problem; Measure it; Sketch ideas; Pick one; Plan; Pitch
Make things: Tools and safety; Measuring; Wood; Cardboard and card; Simple machines; Bridges; Structures; Build day
Power things: Batteries and bulbs; Switches; Motors; Solar cells; Sensors; Simple code; Robots; Build day
Water, food and health: Clean water; Gardens; Irrigation; Stoves; Hand washing; First aid; Waste; Build day
Share it: Test; Improve; Cost; Work as a team; Tell the story; Teach others; Showcase; Reflect
@ engf|9 to 10|Engineering Foundations|Design, drawing, materials, computing and project work.||
Design: The design process; Requirements; Estimation; Units; Drawing by hand; CAD 1; CAD 2; Design review
Computing: Python basics; Loops and conditions; Functions; Data and graphs; Solving equations by computer; Simulation; Microcontrollers; Code review
Materials and making: Metals; Wood and concrete; Plastics; Strength tests; 3D printing; Joining; Quality; Workshop project
Systems: Energy; Water; Transport; Communication; Control; Safety; Cost; System map
Capstone: Problem; Research; Concept; Prototype 1; Test; Prototype 2; Report; Presentation
@ mec|11 to 12|Mechanical Engineering|The core of a mechanical engineering degree, term by term.|pcm|https://ocw.mit.edu/courses/mechanical-engineering/ MIT OpenCourseWare: Mechanical Engineering
Statics: Forces; Moments; Equilibrium; Trusses; Frames; Friction; Centroids; Statics test
Dynamics: Particle motion; Newton's second law; Work and energy; Impulse; Rigid bodies; Vibration; Damping; Dynamics test
Mechanics of materials: Stress; Strain; Torsion; Bending; Shear; Deflection; Buckling; Beam project
Thermodynamics and fluids: First law; Second law; Engines; Refrigeration; Fluid statics; Bernoulli; Pipe flow; Pump project
Machine design: Heat transfer; Gears; Bearings; Fasteners; Fatigue; Control; Manufacturing; Machine project
@ ele|11 to 12|Electrical Engineering|The core of an electrical engineering degree, term by term.|pce|https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/ MIT OpenCourseWare: Electrical Engineering and Computer Science
Circuits: Voltage and current; Resistors; Kirchhoff's laws; Node and mesh; Thevenin and Norton; Capacitors and inductors; AC circuits; Circuit project
Electronics: Diodes; Rectifiers; Transistors as switches; Amplifiers; Op amps 1; Op amps 2; Filters; Power supply project
Digital systems: Binary; Logic gates; Boolean algebra; Combinational circuits; Flip-flops; Counters; Microcontrollers; Digital project
Signals and fields: Signals; Fourier series; Sampling; Communication; Electric fields; Magnetic fields; Maxwell's equations; Radio project
Power and control: Transformers; Motors; Generators; Solar power; The grid; Feedback; Control; Community power project
@ cap|12|Community Capstone|A year-long project that solves a real problem where you live.||
Listen: Choose a community; Interviews; Data; Root causes; Who is already helping; Problem statement; Mentor; Review
Design: Ideas; Compare; Choose; Drawings; Budget; Risks; Ethics; Design review
Build: Materials; Build 1; Build 2; Build 3; Test; Fix; Users try it; Midyear review
Serve: Launch; Train users; Measure; Listen; Improve; Maintain; Hand over; Impact report
Tell: Data story; Report; Video; Talk; Defense; Teach a younger class; Next steps; Graduation showcase
# college|College mathematics|After Volume 3 and AP Calculus. Free open textbooks now, with our own lessons to follow.
@ cal3|11 to 12|Calculus 3|Calculus of several variables.|bc|https://openstax.org/details/books/calculus-volume-3 OpenStax Calculus Volume 3; https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/ MIT 18.02 Multivariable Calculus
Vectors and space: Vectors in the plane; Vectors in space; Dot product; Cross product; Lines and planes; Quadric surfaces; Cylindrical and spherical coordinates; Review
Curves in space: Vector functions; Derivatives and integrals; Arc length; Curvature; Motion in space; Kepler's laws; Problems; Test 1
Partial derivatives: Functions of several variables; Limits; Partial derivatives; Tangent planes; Chain rule; Gradient; Maxima and minima; Lagrange multipliers
Multiple integrals: Double integrals; Polar coordinates; Triple integrals; Cylindrical integrals; Spherical integrals; Center of mass; Change of variables; Test 2
Vector calculus: Vector fields; Line integrals; Conservative fields; Green's theorem; Divergence and curl; Surface integrals; Stokes and divergence theorems; Final exam
@ deq|11 to 12|Differential Equations|Equations that describe change.|bc|https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/ MIT 18.03 Differential Equations
First order: What a differential equation is; Direction fields; Separable equations; Linear equations; Exact equations; Euler's method; Growth and cooling; Test 1
Second order: Homogeneous equations; Characteristic roots; Complex roots; Undetermined coefficients; Variation of parameters; Springs; Resonance; Test 2
Laplace transforms: Definition; Inverse; Solving equations; Step functions; Impulses; Convolution; Circuits; Review
Systems: Systems and matrices; Eigenvalues; Phase portraits; Stability; Nonlinear systems; Predators and prey; Epidemics; Test 3
Series and beyond: Power series; Series solutions; Bessel functions; Fourier series; The heat equation; The wave equation; Project; Final exam
@ lin|11 to 12|Linear Algebra|Vectors, matrices and the mathematics under machine learning.|bc|https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/ MIT 18.06 Linear Algebra, with Gilbert Strang
Solving equations: Vectors; Lines and planes; Elimination; Matrix multiplication; Inverses; LU; Transposes; Test 1
Vector spaces: Spaces and subspaces; Nullspace; Complete solutions; Independence; Basis and dimension; Four subspaces; Graphs and networks; Test 2
Orthogonality: Orthogonal vectors; Projections; Least squares; Gram and Schmidt; QR; Determinants; Cramer's rule; Test 3
Eigenvalues: Eigenvectors; Diagonalization; Powers of a matrix; Markov matrices; Symmetric matrices; Positive definite matrices; Similar matrices; Review
Applications: Singular values; Principal components; Image compression; Linear transformations; Change of basis; Page ranking; Neural network layers; Final exam
@ dis|11 to 12|Discrete Mathematics|Logic, proof, counting and graphs for computing.||https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/ MIT 6.042J Mathematics for Computer Science
Logic and proof: Statements; Truth tables; Quantifiers; Direct proof; Contrapositive; Contradiction; Cases; Test 1
Sets and functions: Sets; Operations; Relations; Equivalence relations; Functions; Infinite sets; Orders; Review
Induction and numbers: Induction; Strong induction; Recursion; Divisibility; The Euclidean algorithm; Modular arithmetic; RSA; Test 2
Counting: Sum and product rules; Permutations; Combinations; Binomial theorem; Pigeonhole; Inclusion and exclusion; Probability; Test 3
Graphs and algorithms: Graphs; Euler paths; Trees; Shortest paths; Coloring; Growth of functions; Sorting; Final exam
@ dat|11 to 12|Data Science|Collect, clean, picture and learn from data.|st|https://openstax.org/details/books/principles-data-science OpenStax Principles of Data Science
Data and Python: What data science is; Python; Tables; Cleaning; Summaries; Charts; Ethics; Project 1
Statistics: Center and spread; Distributions; Sampling; Confidence intervals; Hypothesis tests; Correlation; Regression; Project 2
Prediction: Training and testing; Linear models; Logistic regression; Trees; Forests; Overfitting; Measuring error; Project 3
Patterns: Clustering; Principal components; Text; Images; Time series; Neural networks; Large language models; Project 4
Data for good: Health; Farming; Education; Maps; Fairness; Privacy; Capstone; Presentation
@ mml|11 to 12|Mathematics of Machine Learning|The algebra, calculus and probability that make AI work.||https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/ MIT 18.065 Matrix Methods
Linear algebra for learning: Vectors as data; Dot products and similarity; Matrices as layers; Least squares; Eigenvectors; Singular values; Low rank; Test 1
Calculus for learning: Derivatives; Partial derivatives; Gradients; Chain rule; Backpropagation; Convexity; Second derivatives; Test 2
Probability: Random variables; Expectation; Common distributions; Bayes; Maximum likelihood; Entropy; Cross-entropy; Test 3
Optimization: Gradient descent; Step size; Stochastic descent; Momentum; Regularization; Softmax; Training a classifier; Project
Models: Regression; Classification; Neural networks; Convolutions; Attention; Transformers; Embeddings; Final project
`;
const S=[];let c;TEXT.trim().split('\n').forEach(l=>{if(l[0]==='#'){const[id,name,line]=l.slice(2).split('|');S.push({id,name,line,courses:[]})}
 else if(l[0]==='@'){const[id,grade,title,line,ready,free]=l.slice(2).split('|');c={id,grade,title,line,ready:ready?ready.split(' '):[],free:free?free.split('; ').map(x=>{const i=x.indexOf(' ');return[x.slice(0,i),x.slice(i+1)]}):[],terms:[]};S.at(-1).courses.push(c)}
 else if(l[0]==='?')c.ask=l.slice(2).split(' | ');
 else{const i=l.indexOf(': ');c.terms.push({name:l.slice(0,i),weeks:l.slice(i+2).split('; ')})}});
// What happens on each of the five days
const DAYS={science:['Learn the idea','Work through examples','Do the experiment','Solve problems','Quiz and review'],history:['Read the lesson','Map and timeline','Read from a great book or a source of the time','Discuss and write','Quiz and review'],literature:['Meet the author and the time','Read','Read and mark the text','Discuss the big question','Write, then take the quiz'],english:['Learn the rule','Practice it','Find it in a great book','Write','Edit, then take the quiz'],languages:['New words','Grammar','Listen and speak','Read and write','Quiz and conversation'],philosophy:['Read','Define the terms','Discuss both sides','Write your argument','Quiz and review'],business:['Learn the idea','Study a real case','Solve problems','Do it: make, sell, measure or interview','Report, quiz and review'],engineering:['Learn the idea','Work through examples','Build or simulate','Test and measure','Report and review'],college:['Learn the idea','Work through examples','Problem set 1','Problem set 2','Quiz and review']};
// Exams with full lessons open now: name=course id. The other AP and CLEP exams are in exams.js.
const EXAMS={AP:'Biology=bio;Calculus AB=ab;Calculus BC=bc;Chemistry=chem;Environmental Science=env;Physics 1=ph1;Physics 2=ph2;Physics C: Mechanics=pcm;Physics C: Electricity and Magnetism=pce;Precalculus=pc;Statistics=st',
 CLEP:'Biology=cbio;Calculus=ccal;Chemistry=cche;College Algebra=calg;College Mathematics=cmat;Natural Sciences=cnat;Precalculus=cpre',
 'SAT and ACT':'SAT=sat;ACT=act'};
// Terms with daily lessons that are open: course, term and the file in days/
// Terms with daily lessons: days/<key>.js
const OPEN=Object.fromEntries('lit7-1 lit7-2 lit7-3 lit7-4 lit7-5 sci7-1 sci7-2 sci7-3 sci7-4 sci7-5 his7-1 his7-2 his7-3 his7-4 his7-5 sci8-1 his8-1 his8-2 lit8-1 lit8-2 eng8-1 eng8-2 eng8-3 eng8-4 eng8-5 sci8-2 sci8-3 sci8-4 sci8-5 lit8-3 lit8-4 lit8-5 his8-4 his8-5 eng7-1 eng7-2 eng7-3 eng7-4 eng7-5 ai7-1 ai7-2 ai7-3 ai7-4 ai7-5 biz7-1 biz7-2 biz7-3 biz7-4 biz7-5 pfin-1 pfin-2 pfin-3 pfin-4 pfin-5 ent-1 ent-2 ent-3 ent-4 ent-5 sci9-1 sci9-2 sci9-3 his9-1 his9-2 lit9-2 eng9-1 eng9-2 sci9-5 his9-3 lit9-3 lit9-4 eng9-3 eng9-4 eng9-5 lit9-5 his9-4 his9-5 acc-1 eco-1'.split(' ').map(k=>[k,`days/${k}.js`]));
return{OPEN,SUBJECTS:S,DAYS,EXAMS:Object.entries(EXAMS).map(([k,v])=>[k,v.split(';').map(x=>x.split('='))]),find:id=>{for(const s of S){const c=s.courses.find(c=>c.id===id);if(c)return[s,c]}}}})();
if(typeof module!=='undefined')module.exports=ACADEMY;
