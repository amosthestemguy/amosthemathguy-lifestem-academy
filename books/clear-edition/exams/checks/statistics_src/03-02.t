\input{exams/statistics/stat}
\topic{3.2}{Observational Studies and Experiments}

\begin{definitions}
\defn{Observational study}{A study that records data without giving any treatment.}{}
\defn{Experiment}{A study in which the researcher assigns treatments to units.}{}
\defn{Explanatory variable}{The variable that may explain a change. In an experiment it is also called a \textbf{factor}, and its values are the \textbf{levels}.}{}
\defn{Response variable}{The outcome that is measured.}{}
\defn{Confounding variable}{A variable that is linked to both the explanatory variable and the response variable, so it gives another explanation for the result.}{}
\defn{Census}{A study that records data from every member of the population.}{}
\end{definitions}

\key{Ask one question: \textbf{did the researcher assign a treatment?} Yes: experiment. No: observational study. An observational study can show an association, but it does not prove cause and effect.}

\skill{Which kind of study is it?}
\ext{A researcher asks 400 adults how much coffee they drink and measures their blood pressure. Which kind of study is it?}{
Did the researcher tell people how much coffee to drink? & Look for a treatment that is assigned.\\
No. Each person chose. & The researcher only recorded.\\
It is an \textbf{observational study}. & No treatment}
\ext{A researcher assigns 60 adults at random to drink 3 cups of coffee or 3 cups of water each day for a month, then measures their blood pressure. Which kind of study is it?}{
The researcher decided who drinks what. & A treatment is assigned.\\
It is an \textbf{experiment}. & }
\ext{Name the parts of the experiment in Example 2.}{
Experimental units: the 60 adults & The units that get a treatment. People are also called subjects or participants.\\
Explanatory variable: the drink & Its levels are coffee and water.\\
Treatments: 3 cups of coffee; 3 cups of water & \\
Response variable: blood pressure & Measured at the end}
\ext{A plant study uses 2 amounts of water and 3 kinds of soil. How many treatments are there?}{
$2\times 3=<<2*3>>$ treatments & With two factors, each combination of levels is one treatment.}

\skill{Kinds of observational studies}
\key{\textbf{Retrospective}: looks back at data from the past. \textbf{Prospective}: selects units now and follows them into the future. \textbf{Survey}: asks people a fixed set of questions.}
\ext{A doctor picks 300 patients and reads their records from the last 10 years. Retrospective or prospective?}{
Retrospective & ``Retro'' means back. The data already exist.}
\ext{A doctor picks 300 healthy people today and checks their lungs every year for 10 years. Retrospective or prospective?}{
Prospective & The data are collected from now into the future. No treatment is assigned.}
\ext{A small town counts every one of its 812 residents and records each age. What is this called?}{
A census & It covers the whole population, not a sample.}

\skill{Confounding variables}
\extfig{In an observational study, people who carry matches have more lung disease. Do matches cause lung disease? Explain.}{
Smoking is a confounding variable. & Name the variable.\\
Smokers carry matches more often. & Link to the explanatory variable\\
Smoking raises the risk of lung disease. & Link to the response\\
So the association may come from smoking, not from matches. & Finish the reasoning.}{\begin{tikzpicture}[font=\scriptsize,b/.style={draw=navy,fill=tint,rounded corners=2pt,inner sep=4pt}]\node[b](a) at (0,0){matches};\node[b](c) at (3.3,0){lung disease};\node[b,draw=orange,fill=orange!12](s) at (1.65,1.4){smoking};\draw[orange,thick,-Stealth](s)--(a);\draw[orange,thick,-Stealth](s)--(c);\draw[navy,dashed](a)--node[below]{association}(c);\end{tikzpicture}}
\ext{Students who eat breakfast get higher grades in a survey. A student says, ``Hours of sleep is a confounding variable.'' Complete the reason.}{
Students who sleep more may have more time to eat breakfast. & Link 1: sleep and breakfast\\
Students who sleep more may get higher grades. & Link 2: sleep and grades\\
So we cannot tell which one explains the higher grades. & Both links are needed to earn the points.}
\ext{In a study of breakfast and grades, is eye color a confounding variable?}{
No. & Eye color is not linked to breakfast or to grades.}

\skill{Who do the results describe?}
\key{Random \textbf{selection} from a population: the results apply to that population. No random selection: the results apply only to units similar to those in the study.}
\ext{A survey of 500 adults, picked at random from a state, finds an association between exercise and mood. What can we conclude?}{
There is an association for adults in the state. & Random selection\\
We cannot say that exercise causes a better mood. & No treatment was assigned.}
\ext{A website asks its visitors to fill in a form, and 2,000 do. To whom do the results apply?}{
Only to people similar to those who filled in the form & They volunteered. They were not chosen at random.}

\world{Long lives, Italy}{red-apple}{A study picks 1,000 villagers at random and follows them for 20 years. Those who eat more vegetables live longer. Name the kind of study and one possible confounding variable with both links.}{It is a prospective observational study. Exercise may be confounding: people who eat more vegetables may also exercise more, and exercise may help people live longer.}
\storynote{In 1747 James Lind, a ship's doctor, gave six pairs of sailors with scurvy six different treatments. The two who ate oranges and lemons got better fastest. It is one of the first experiments that compared treatments side by side.}{Most new medicines are tested in experiments that compare them with another treatment before doctors may use them.}

\begin{practice}
>> A scientist measures the noise and the number of birds in 50 parks. Observational study or experiment? || observational study
>> A scientist plays recorded noise in 25 parks chosen at random and no noise in 25 others, and then counts birds. Which kind of study is it? || experiment
>> In problem 2, name the explanatory and the response variable. || explanatory: noise or no noise; response: the number of birds
>> In problem 2, what are the experimental units? || the 50 parks
>> An experiment uses 4 temperatures and 2 kinds of yeast. How many treatments are there? || <<4*2>>
>> A researcher reads hospital records from 2010 to 2020. Retrospective or prospective? || retrospective
>> A team picks 5,000 babies born this year and will follow them until age 18. Retrospective or prospective? || prospective
>> Every one of the 240 workers in a factory is asked about safety. What is this kind of data collection called? || a census
>> Towns with more fire trucks have more fires. Name a confounding variable. || the size of the town: larger towns have more trucks and more fires
>> Ice cream sales and sunburns rise together. Name a confounding variable and give both links. || hot, sunny weather: people buy more ice cream, and they get more sunburns
>> A study assigns no treatment and finds that tea drinkers have fewer colds. May the report say ``tea prevents colds''? || No. It is an observational study. Another variable may explain the result.
?? What makes a study an experiment?
= The researcher assigns treatments to the units.
- The researcher picks the units at random.
- The researcher uses a large sample.
- The researcher measures a quantitative variable.
! Random selection can be used in both kinds of study.
?? A study compares the test scores of students who chose an online class with those who chose a classroom. Why can the study not show that the online class causes a change in scores?
= The students chose their own class, so other differences may explain the scores.
- The sample is too large.
- Test scores are not quantitative.
- The study did not use a census.
! There was no random assignment.
?? To be a confounding variable, what must a variable be linked to?
= both the explanatory variable and the response variable
- only the explanatory variable
- only the response variable
- neither variable
! Both links are needed.
?? A baker tests 3 oven temperatures and 4 baking times. Each combination is used for 5 loaves. How many treatments are there?
= 12
- 7
- 60
- 5
! $3\times 4$. There are 60 loaves, which are the units.
?? A researcher selects 800 adults and asks how many hours they watched screens \emph{last year} and whether they had headaches last year. Which kind of study is it?
= a retrospective observational study
- a prospective observational study
- an experiment with one factor
- a census
! The data are from the past, and no treatment is assigned.
?? People who own a piano have children with higher grades. Which is the most likely confounding variable?
= family income
- the color of the piano
- the child's shoe size
- the number of keys on the piano
! Families with more money can buy pianos and may pay for more help with school.
?? In an experiment, 90 seedlings get one of 3 amounts of plant food, and their heights are measured after 30 days. What is the response variable?
= the height after 30 days
- the amount of plant food
- the 90 seedlings
- the 30 days
! The response is the outcome.
?? A random sample of 1,200 people from a country shows that dog owners walk more. Which conclusion is right?
= In this country, owning a dog is associated with walking more.
- Owning a dog causes people in this country to walk more.
- The result applies only to the 1,200 people.
- The result applies to all people in the world.
! Random selection allows a general statement about the country. No assignment means no cause.
>> A newspaper says, ``Chewing gum improves memory.'' The study asked 300 volunteers if they chew gum often and gave them a memory test. (a) Name the kind of study. (b) Explain why the headline is not supported. (c) To whom can the results apply? || (a) observational study. (b) No treatment was assigned. A confounding variable, such as age, may explain it: younger people may chew gum more often and may have better memory scores. (c) people similar to the volunteers
\end{practice}
