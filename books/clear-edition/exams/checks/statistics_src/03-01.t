\input{exams/statistics/stat}
\topic{3.1}{The Investigative Question}

\begin{definitions}
\defn{Investigative question}{The question that a study is made to answer. It is written \textbf{before} the data are collected and does not change after the results are seen.}{}
\defn{Hypothesis test}{A method that uses sample data to decide about a claim.}{}
\defn{Confidence interval}{A method that uses sample data to give a range of likely values for a parameter.}{}
\defn{Direction}{What the study looks for: greater than, less than, different from, or an association.}{}
\end{definitions}

\key{A full investigative question has three parts. \textbf{1.}~The \textbf{variable} to measure. \textbf{2.}~The \textbf{parameter} and the \textbf{direction} (for a test) or the goal to \textbf{estimate} (for an interval). \textbf{3.}~The \textbf{population}, and cause and effect only if treatments are assigned at random.}

\skill{Is it an investigative question?}
\ext{Is this a good investigative question? ``Is exercise good?''}{
No. & ``Good'' cannot be measured.\\
We do not know what to record. & Name a variable, such as resting pulse rate.\\
We do not know who is studied. & Name a population, such as adults in one city.}
\ext{Mend the question in Example 1.}{
Do adults in this city who exercise at least 3 days a week have a \textbf{lower mean resting pulse rate} than adults in this city who do not? & Variable: resting pulse rate\newline Parameter: the mean. Direction: lower\newline Population: adults in this city}
\ext{A researcher collects data on 20 variables, finds that people who eat more fish sleep longer, and \emph{then} writes the question ``Do people who eat more fish sleep longer?'' What is wrong?}{
The question was written after the results were seen. & With many variables, some pattern appears by chance.\\
The researcher should write the question first, then collect new data. & The question must guide the data collection.}

\skill{Find the three parts}
\ext{``Is there convincing statistical evidence that the proportion of all homes in the county with solar panels is greater than 0.12?'' Name the three parts.}{
Variable: whether a home has solar panels (yes or no) & Recorded for each home\\
Parameter and direction: the proportion of homes with solar panels, greater than 0.12 & This question leads to a test.\\
Population: all homes in the county & The conclusion will be about these homes.}
\ext{``What is the mean number of hours that nurses in this state work each week?'' Test or interval?}{
Interval & ``What is'' asks for an estimate. There is no direction.\\
Parameter: the mean number of hours worked each week & \\
Population: all nurses in the state & }
\ext{Sort these words by the direction they give: \emph{increased, changed, at most, fewer, differs, more than}.}{
Greater than ($>$): increased, more than & One-sided\\
Less than ($<$): fewer & One-sided\\
Not equal ($\ne$): changed, differs & Two-sided\\
``At most'' is not a direction. It sets a limit. & To show that a limit is broken, look for ``more than''.}

\skill{Write the question}
\ext{A coach thinks that a new warm-up lowers the mean 100-meter time of the athletes in a league, which was 13.2 seconds last year. Write an investigative question.}{
Is there convincing statistical evidence that the mean 100-meter time for all athletes in the league who use the new warm-up is less than 13.2 seconds? & Variable: 100-meter time\newline Parameter: the mean\newline Direction: less than 13.2\newline Population: all athletes in the league who use the warm-up}
\ext{A company wants to know how many of its customers would pay for faster delivery. Write a question that leads to a confidence interval.}{
What is the proportion of all the company's customers who would pay for faster delivery? & Variable: would pay, yes or no\newline Goal: estimate a proportion\newline Population: all customers of the company}
\ext{Volunteers with back pain are assigned at random to stretching or to rest. The researcher records whether the pain is less after 4 weeks. Write the question.}{
Does stretching \textbf{cause} a larger proportion of people similar to these volunteers to have less pain after 4 weeks than rest does? & Random assignment allows ``cause''.\newline The people are volunteers, so the population is ``people similar to these volunteers''.}
\ext{A teacher asks, ``Is there an association between the grade level of the students in our district and their favorite subject?'' Name the variables and the direction.}{
Variables: grade level and favorite subject, both categorical & Two variables for each student\\
Direction: there is an association (the variables are not independent) & Used for a chi-square test\\
Population: all students in the district & }

\skill{Match the question to the study}
\ext{A study asks for the mean amount of sugar in all cereals sold in a country. The researcher weighs the sugar in cereals from one store. Is the question answered?}{
Not for the whole country & One store may sell different cereals.\\
The study can speak only about cereals like those in that store. & The sample must match the population in the question.}
\ext{A question asks about \emph{stress}. How can stress become a variable?}{
Choose something that can be recorded, such as a score on a 10-question form or a hormone level in blood. & A question must be possible to answer with data.}

\world{Clean water, Bangladesh}{bucket}{A health team wants to know if the proportion of wells with unsafe water in a region has gone down from 0.30. Write the investigative question and name its three parts.}{Is there convincing statistical evidence that the proportion of all wells in the region with unsafe water is less than 0.30? Variable: whether a well is unsafe. Parameter and direction: the proportion, less than 0.30. Population: all wells in the region.}
\storynote{In 1854 John Snow asked a sharp question about a cholera outbreak in London: do the sick people share one source of water? He marked the deaths on a map. They were close to one water pump on Broad Street.}{Teams that study new illnesses still begin by writing one clear question: who, what, where, and when.}

\begin{practice}
>> Name the three parts of an investigative question. || the variable; the parameter with a direction or a goal to estimate; the population (and cause and effect if treatments are assigned at random)
>> When should the investigative question be written? || before the data are collected
>> ``Do cats sleep a lot?'' Give two things that are not clear. || what ``a lot'' means (no parameter or value), and which cats
>> ``What proportion of drivers in the state wear a seat belt?'' Test or interval? || interval; it asks for an estimate
>> ``Has the mean price of a home in the town changed from \$250,000?'' Give the direction. || different from (two-sided)
>> ``Do more than half of the voters support the plan?'' Give the parameter and the direction. || the proportion of all voters who support the plan; greater than 0.5
>> Name the population: ``Is the mean weight of all bags filled by this machine less than 500 g?'' || all bags filled by this machine
>> A study did not assign treatments. May its question say ``cause''? || No. Only random assignment of treatments supports cause and effect.
>> Write a question that leads to an interval for the mean time that students at a college take to reach the campus. || What is the mean travel time to campus for all students at the college?
>> Write a question to test whether a smaller proportion of trees in a forest are sick now than the 18\% found ten years ago. || Is there convincing statistical evidence that the proportion of all trees in the forest that are sick is less than 0.18?
>> Volunteers are assigned at random to two diets. To which population can the results apply? || people similar to the volunteers in the study
?? Which is the best investigative question?
= Is the mean time to fall asleep for adults in this town greater than 15 minutes?
- Do people in this town sleep well?
- Is sleep important?
- Why do adults in this town fall asleep late?
! It has a variable, a parameter, a direction, and a population.
?? A nurse believes that a new bandage \emph{shortens} the mean healing time, which is 12 days now. What are the parameter and the direction?
= the mean healing time with the new bandage; less than 12 days
- the healing time with the new bandage; not equal to 12 days
- the mean healing time with the new bandage; not equal to 12 days
- the proportion of patients who heal; less than 12 days
! The parameter is a mean. ``Shortens'' means less than.
?? Which question leads to a confidence interval?
= What is the mean height of the trees in this park?
- Is the mean height of the trees in this park more than 10 m?
- Has the mean height of the trees in this park changed?
- Is height associated with the kind of tree in this park?
! It asks for an estimate, with no claim to test.
?? A researcher changes the question after seeing the data so that the answer looks interesting. What is the problem?
= The question should be fixed before the data are collected and analyzed.
- The sample size is now too small.
- The variable is now categorical.
- There is no problem if the data are correct.
! Patterns can appear by chance.
?? ``Is there an association between type of job and opinion on the new law among all adults in the state?'' How many variables are recorded for each adult?
= 2
- 1
- 3
- as many as there are adults
! Type of job and opinion
?? A study records the mass of 60 fish caught in Lake A at random places. Which question can it answer?
= What is the mean mass of the fish in Lake A?
- What is the mean mass of the fish in all lakes?
- Why are the fish in Lake A heavy?
- Does the water in Lake A cause fish to grow?
! The population must match the sample.
?? Which question can be answered with data from a study?
= Do students at this school who sleep at least 8 hours have a higher mean test score than those who sleep less?
- Should students sleep more?
- What is the best number of hours to sleep?
- Is sleeping better than studying?
! The others ask for an opinion or do not say what to measure.
?? In which study could the question include the word ``cause''?
= Seedlings are assigned at random to two kinds of light, and their growth is measured.
- A survey asks gardeners what light they use and how tall their plants are.
- Old records show the light and the height for 500 plants.
- A gardener picks the taller plants for the better light.
! Only this study assigns treatments at random.
>> A city planner believes that a larger proportion of bus riders are satisfied now than the 62\% from last year. (a) Name the variable and its type. (b) Name the parameter. (c) Write the investigative question. || (a) whether a rider is satisfied; categorical. (b) the proportion of all bus riders in the city who are satisfied now. (c) Is there convincing statistical evidence that the proportion of all bus riders in the city who are satisfied now is greater than 0.62?
\end{practice}
