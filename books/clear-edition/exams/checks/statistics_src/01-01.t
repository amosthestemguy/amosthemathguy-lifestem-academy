\input{exams/statistics/stat}
\topic{1.1}{Studies, Data, and Variables}

\begin{definitions}
\defn{Statistical study}{A study in which data are collected from a sample to answer a question about a larger population.}{}
\defn{Population}{All the items or people we want to know about. Its size is $N$.}{}
\defn{Sample}{The part of the population from which we get data. Its size is $n$.}{}
\defn{Observational unit}{One item or person from which data are collected.}{}
\defn{Variable}{A characteristic that can change from one observational unit to another.}{}
\defn{Parameter and statistic}{A \textbf{parameter} is a number that describes a population. A \textbf{statistic} is a number that describes a sample.}{}
\end{definitions}

\key{\textbf{P} goes with \textbf{P}: a \textbf{p}arameter describes a \textbf{p}opulation. \textbf{S} goes with \textbf{S}: a \textbf{s}tatistic describes a \textbf{s}ample. We use the statistic we know to estimate the parameter we do not know.}

\skill{Population and sample}
\ext{A city has 48,000 homes. A worker picks 300 homes at random and records how much water each used last month. Name the population, the sample, $N$, and $n$.}{
Population: all 48,000 homes in the city & The whole group we want to know about\\
Sample: the 300 homes that were picked & The part that gave data\\
$N=48{,}000$ and $n=300$ & Capital $N$ for the population, small $n$ for the sample\\
Observational unit: one home & The water use is recorded for each home.}
\ext{A school wants to know how its 1,250 students travel to school. It asks 80 of them. Name the population and the sample.}{
Population: all 1,250 students at the school & The question is about all of them.\\
Sample: the 80 students who were asked & Only these 80 gave data.\\
Why use a sample? Asking all 1,250 takes too long. & A study is needed when the population is too large or too hard to reach.}
\ext{A lab tests 25 batteries from a shipment of 10,000 until each battery is empty. Why does the lab not test them all?}{
The test uses up the battery. & If all were tested, none could be sold.\\
So the lab uses a sample of $n=25$. & The 25 tell us about the 10,000.}

\skill{Parameter or statistic}
\ext{In a sample of 300 homes, the mean water use is 21.4 cubic meters. Is 21.4 a parameter or a statistic?}{
21.4 comes from the 300 homes. & Ask: which group does the number describe?\\
The 300 homes are a sample. & Not all 48,000 homes\\
21.4 is a \textbf{statistic}. & Sample $\rightarrow$ statistic}
\ext{A principal looks at the records of every student in the school. Exactly 34\% take the bus. Is 34\% a parameter or a statistic?}{
34\% comes from every student. & The records cover the whole population.\\
34\% is a \textbf{parameter}. & Population $\rightarrow$ parameter}
\ext{A second random sample of 300 homes has a mean of 20.9 cubic meters. The first had 21.4. Did someone make a mistake?}{
No. Different samples contain different homes. & A statistic changes from sample to sample.\\
The parameter has one fixed value. We do not know it. & Both 21.4 and 20.9 are estimates of it.}

\skill{Kinds of variables}
\key{A \textbf{categorical} variable puts each unit in a group. A \textbf{quantitative} variable is a number that we measure or count.\\
Quantitative variables are \textbf{discrete} (counted: gaps between values) or \textbf{continuous} (measured: any value in an interval).}
\ext{A clinic records four facts for each patient: blood type, age in years, number of visits this year, and temperature. Which are categorical and which are quantitative?}{
Blood type: categorical & A, B, AB, O are groups.\\
Age: quantitative & A measured number with a unit, years\\
Number of visits: quantitative & A count\\
Temperature: quantitative & A measured number with a unit, degrees}
\ext{Are the variables ``number of visits'' and ``temperature'' discrete or continuous?}{
Number of visits is \textbf{discrete}. & We can count 0, 1, 2, 3. There is no 2.5 visits.\\
Temperature is \textbf{continuous}. & Between 98 and 99 there is always another value, such as 98.6.}
\ext{A form records each person's postal code, such as 80202. Is the postal code quantitative?}{
Test: does an average make sense? & The mean of two postal codes means nothing.\\
No. It is \textbf{categorical}. & The digits are a label for a place.}
\ext{For each song on a list, an app records its length in seconds and whether it has been played (yes or no). Classify both variables.}{
Length: quantitative, continuous & Time is measured.\\
Played: categorical & Yes and no are two groups.}

\skill{Put it in context}
\ext{A researcher picks 500 adults at random in one state. She finds that 61\% of them read a book last month. Name the unit, the variable and its type, the statistic, and the parameter.}{
Unit: one adult in the sample & Data come from each adult.\\
Variable: whether the adult read a book last month (yes or no). It is categorical. & Name what was recorded for each unit, not the 61\%.\\
Statistic: 61\% of the 500 adults & It describes the sample.\\
Parameter: the proportion of \emph{all} adults in the state who read a book last month & It describes the population. Its value is not known.}
\ext{On an exam, a student writes: ``The population is the 500 adults.'' Mend the answer.}{
The 500 adults are the sample. & They gave the data.\\
The population is \emph{all adults in the state}. & The question is about all of them. Always name the group in full.}

\world{Tide gauges, New Zealand}{water-wave}{A gauge in a harbor records the height of the water in meters every 6 minutes for one day. How many values does it record? Is the variable discrete or continuous?}{One day has $24\times 60=1440$ minutes. $1440\div 6=<<24*60/6>>$ values. Height is measured, so it is continuous.}
\storynote{In 1662 John Graunt, a London shopkeeper, published a study of the city's weekly lists of deaths. He used the lists to estimate facts about the whole city, such as how many people lived there. It is one of the first statistical studies.}{Health offices still collect counts of births, illnesses, and deaths and use them to plan hospitals and vaccines.}

\begin{practice}
>> A farmer has 9,000 apple trees. She checks 120 of them for insects. Give $N$ and $n$. || $N=9{,}000$ and $n=120$
>> In problem 1, what is the observational unit? || one apple tree
>> A town has 6,200 drivers. In a sample of 250 drivers, the mean trip is 11.3 miles. Is 11.3 a parameter or a statistic? || a statistic; it describes the sample of 250 drivers
>> A coach has the height of every player on a team. The mean height of the whole team is 74 inches. The coach asks only about this team. Is 74 a parameter or a statistic? || a parameter; the team is the whole population
>> Is ``eye color'' categorical or quantitative? || categorical
>> Is ``number of pages in a book'' discrete or continuous? || discrete; pages are counted
>> Is ``time to run 100 meters'' discrete or continuous? || continuous; time is measured
>> A hospital records each patient's room number. Is the room number categorical or quantitative? Give the reason. || categorical; the number is only a label, and an average of room numbers means nothing
>> A light bulb company tests bulbs until they burn out. Why must it use a sample? || The test destroys the bulb. Testing all of them would leave none to sell.
>> Two random samples from the same town give 42\% and 47\%. Explain why both can be correct work. || A statistic changes from sample to sample. The parameter stays the same.
>> A researcher asks 200 nurses in a state how many hours they slept last night. Name the variable and its type. || hours of sleep last night for each nurse; quantitative and continuous
?? A library has 12,000 books. A worker checks 150 books at random and finds that 9 are damaged. What is the population?
= all 12,000 books in the library
- the 150 books that were checked
- the 9 damaged books
- all damaged books in the library
! The question is about all the books.
?? Which of these is a categorical variable?
= the brand of a phone
- the weight of a phone
- the price of a phone
- the number of apps on a phone
! A brand is a group name.
?? Which of these is a continuous variable?
= the weight of a letter
- the number of stamps on a letter
- the postal code on a letter
- the number of letters mailed today
! Weight is measured. The code is a label. The others are counts.
?? In a random sample of 400 voters in a county, 212 plan to vote early. Which number is a statistic?
= 212 out of 400, which is <<212/400|0%>>
- the proportion of all voters in the county who plan to vote early
- the number of voters in the county
- the proportion of all adults who vote early
! It is computed from the sample.
?? A study records the height, in centimeters, of 60 plants grown in a greenhouse. What is the observational unit?
= one plant
- one centimeter
- the greenhouse
- the mean height of the 60 plants
! A height is recorded for each plant.
?? Which question needs a statistical study?
= What proportion of all adults in the state exercise every day?
- How many days are in this month?
- How tall is the tallest student in this room of 12?
- What is the area of this rectangular field?
! The population is too large to ask everyone, and the answer changes from person to person.
?? Every one of the 85 workers at a factory filled in a form. The mean number of years at the factory was 6.2. The owner asks only about these workers. What is 6.2?
= a parameter, because it describes every worker in the population
- a statistic, because it is a mean
- a statistic, because 85 is a small number
- a variable, because it can change
! A mean can be a parameter or a statistic. Ask which group it describes.
?? A sample of 90 lakes is tested. For each lake the scientist records the depth, whether fish live in it, and the number of docks. Which list gives the types in order?
= continuous, categorical, discrete
- discrete, categorical, continuous
- continuous, discrete, categorical
- categorical, continuous, discrete
! Depth is measured, fish is yes or no, docks are counted.
?? Which sentence about parameters and statistics is true?
= The value of a statistic can change from sample to sample, but the parameter does not change.
- The value of a parameter changes each time a new sample is taken.
- A statistic is always equal to the parameter if the sample is random.
- A parameter describes a sample, and a statistic describes a population.
! A random sample gives a value that is often near the parameter, not always equal to it.
>> Is ``number of cousins'' discrete or continuous? || discrete
>> All 85 nurses in a clinic are asked for their age. The mean is 41. Is 41 a parameter or a statistic? || parameter; the data come from the whole population
>> Is ``type of music a person likes'' categorical or quantitative? || categorical
>> A company with 3,400 workers picks 170 at random and asks whether each works from home at least one day a week. In the sample, 102 say yes. (a) Name the variable and its type. (b) Compute the statistic. (c) Name the parameter in words. || (a) whether the worker works from home at least one day a week; categorical. (b) $\frac{102}{170}=<<102/170|1z>>$. (c) the proportion of all 3,400 workers who work from home at least one day a week
\end{practice}
