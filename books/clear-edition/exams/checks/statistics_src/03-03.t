\input{exams/statistics/stat}
\topic{3.3}{Random Sampling Methods}

\begin{definitions}
\defn{Simple random sample (SRS)}{A sample of size $n$ chosen so that every group of $n$ units has the same chance to be the sample.}{}
\defn{Stratified random sample}{The population is split into groups of \textbf{similar} units, called strata. An SRS is taken from \textbf{every} stratum.}{}
\defn{Cluster random sample}{The population is split into groups, called clusters, that are each a \textbf{small picture} of the population. Some clusters are chosen at random, and \textbf{everyone} in them is used.}{}
\defn{Systematic random sample}{Start at a random place in a list. Then take every $k$th unit.}{}
\defn{With or without replacement}{With replacement, a unit can be chosen again. Without replacement, it can be chosen only once.}{}
\end{definitions}

\key{Stratified: \textbf{some from every group}. Cluster: \textbf{everyone from some groups}. In a random sample, chance does the choosing, not a person.}

\skill{Simple random sample}
\ext{A club has 200 members. Explain how to choose an SRS of 15 members with a random number generator.}{
1. Give each member a different number from 1 to 200. & Every member must be able to be chosen.\\
2. Use a random number generator to get 15 \emph{different} whole numbers from 1 to 200. & Skip repeats: this is sampling without replacement.\\
3. The members with those numbers are the sample. & Say how the numbers turn into people.}
\ext{Do Example 1 with slips of paper.}{
Write the 200 names on slips of the same size. Put them in a box and mix well. Draw 15 slips without putting any back. & Say: same size, mix well, how many, no replacement.}
\ext{Use these random digits to choose 4 of 80 students, numbered 01 to 80: \; 27 \; 91 \; 06 \; 27 \; 53 \; 00 \; 64}{
27 yes; 91 no; 06 yes; 27 no; 53 yes; 00 no; 64 yes & Skip 91 and 00 (no such student) and the second 27 (repeat).\\
The sample: 27, 06, 53, 64 & Stop at 4 students.}

\skill{Stratified random sample}
\extfig{A college has 600 first-year, 400 second-year, and 200 third-year students. Opinions on housing may differ by year. Choose a stratified random sample of 60.}{
Strata: the three years & Students in the same year are alike in housing needs.\\
The sample is $\frac{60}{1200}=<<60/1200|0%>>$ of the college. & \\
First 30, second 20, third 10 & 5\% of each stratum\\
Take an SRS in each year. Put them together. & Every year is in the sample.}{\begin{tikzpicture}[scale=.9]\foreach \y/\n/\c in {2/First/6,1/Second/4,0/Third/2}{\node[font=\scriptsize,anchor=east] at (-.1,\y+.25){\n};\pgfmathsetmacro\w{\c*.62}\draw[navy,fill=tint](0,\y) rectangle (\w,\y+.6);\foreach \i in {1,...,\c}{\foreach \r in {0,1}\fill[navy!30](\i*.62-.42,\y+.18+\r*.24)circle(.06);\fill[orange](\i*.62-.18,\y+.18)circle(.07);\fill[navy!30](\i*.62-.18,\y+.42)circle(.06);}}\end{tikzpicture}}
\ext{Why use a stratified sample in Example 4 and not an SRS?}{
It makes sure that each year is represented. & An SRS could miss the small third-year group by chance.\\
Estimates vary less from sample to sample when the students in a stratum have similar opinions. & This is the main advantage.}

\skill{Cluster random sample}
\extfig{A city has 80 apartment buildings with about 50 homes each. Choose about 200 homes with a cluster random sample.}{
Clusters: the 80 buildings & Each building has a mix of homes.\\
Choose 4 buildings at random. & $4\times 50=200$\\
Visit \textbf{every} home in those 4 buildings. & All units in a chosen cluster}{\begin{tikzpicture}[scale=.8]\foreach \i in {0,...,3}\foreach \j in {0,1,2}{\pgfmathtruncatemacro\k{\i+4*\j}\ifnum\k=1\def\f{orange!35}\else\ifnum\k=6\def\f{orange!35}\else\ifnum\k=8\def\f{orange!35}\else\def\f{tint}\fi\fi\fi\draw[navy,fill=\f](\i*1.05,\j*.85)rectangle+(.85,.65);\foreach \a in {0,1,2}\foreach \b in {0,1}\fill[navy](\i*1.05+.2+\a*.22,\j*.85+.2+\b*.25)circle(.045);}\end{tikzpicture}}
\ext{Why use a cluster sample in Example 6?}{
It saves time and travel. & The worker goes to 4 buildings, not to homes all over the city.\\
It works well when each building is like the whole city. & If one building has only large homes, the sample may not represent the city.}

\skill{Systematic random sample}
\ext{A shop expects 900 customers today and wants a sample of 60. Explain how to take a systematic random sample.}{
$k=\frac{900}{60}=<<900/60>>$ & The size of the step\\
Choose a random number from 1 to 15 to start, for example 7. & Only the start is random.\\
Ask customers 7, 22, 37, 52, and so on. & Add 15 each time.}
\ext{A machine has 10 heads that fill bottles in turn. Every 10th bottle is checked. What is the problem?}{
The same head is checked every time. & The step matches a pattern in the list.\\
A bad head may be missed. & Use a step that does not match, or an SRS.}

\skill{Name the method}
\ext{Name the sampling method. (a)~A school picks 5 of its 40 homerooms at random and asks all the students in them. (b)~A school picks 4 students at random from each of its 40 homerooms.}{
(a) Cluster random sample & Everyone from some groups\\
(b) Stratified random sample & Some from every group}
\ext{A farm has a dry field and a wet field. The owner wants to estimate the mean yield. Which method fits?}{
Stratified, with the two fields as strata & The yields differ between the fields and are similar inside each field.}

\calc{Ten different random numbers from 1 to 200: \ky{MATH}, \ky{PRB}, \ky{8:randIntNoRep(}, then \ky{randIntNoRep(1,200,10)}. With repeats allowed: \ky{randInt(1,200,10)}.}
\world{Forest survey, Canada}{evergreen-tree}{A forest is on a map with 500 equal squares. Workers can visit only a few places. The forest is much the same everywhere. They choose 12 squares at random and measure every tree in them. Name the method and give one advantage.}{It is a cluster random sample: the squares are the clusters. The workers travel to only 12 places, so it costs less time.}
\storynote{In the 1930s and 1940s, P.~C.~Mahalanobis in India used random samples of small plots of land to estimate the harvest of whole states. It cost far less than checking every field, and the results were good.}{Governments estimate the number of people with jobs from a random sample of homes each month, not from a census.}

\begin{practice}
>> Explain how to choose an SRS of 8 workers from 95 with a random number generator. || Number the workers 1 to 95. Generate 8 different random whole numbers from 1 to 95. The workers with these numbers are the sample.
>> Choose 3 of 60 people, numbered 01 to 60, with the digits 72 \ 15 \ 48 \ 15 \ 60 \ 33. || 15, 48, 60 (skip 72 and the second 15)
>> A list has 2,400 names. A systematic sample of 80 is needed. Find $k$. || <<2400//80>>
>> In a systematic sample with $k=12$, the random start is 5. Give the first four numbers. || 5, 17, 29, 41
>> A town has 700 renters and 300 owners. A stratified sample of 50 uses the same percent from each. How many of each? || 35 renters and 15 owners
>> In which method is everyone in the chosen groups used? || cluster random sampling
>> In which method is every group used? || stratified random sampling
>> Should the units inside one stratum be similar or different? || similar
>> Should the units inside one cluster be similar to each other, or a mix like the population? || a mix like the population
>> A hotel picks 3 of its 20 floors at random and asks every guest on them. Name the method. || cluster random sample
>> A hotel picks 5 guests at random from each of its 20 floors. Name the method. || stratified random sample
>> Picking the first 30 people who enter a store: is this a random sample? || No. Chance did not choose the people.
?? A state has 90 farms with cows and 60 with sheep. A researcher takes an SRS of 9 cow farms and an SRS of 6 sheep farms. What is the method?
= stratified random sampling
- cluster random sampling
- systematic random sampling
- simple random sampling
! It takes some from every group.
?? Which is true for a simple random sample of size 20 but not always for other random methods?
= Every group of 20 units has the same chance to be the sample.
- Every unit has some chance to be in the sample.
- Chance is used to choose the units.
- The sample has 20 units.
! In a stratified sample, a group of 20 from one stratum is not possible.
?? An airline chooses 6 flights at random and asks all the passengers on them. What are the clusters?
= the flights
- the passengers
- the airlines
- the 6 passengers who answer first
! Whole flights are chosen.
?? A researcher wants to be sure that small, medium, and large companies are all in the sample. Which method is best?
= stratified by company size
- cluster by company size
- an SRS of all companies
- every 10th company on a list in order of name
! Only this method makes sure that each size is included.
?? Opinions are very different from one neighborhood to the next, but alike inside a neighborhood. Why is a cluster sample of 2 neighborhoods a poor choice?
= Two neighborhoods will not represent the opinions of the whole city.
- A cluster sample is never random.
- It takes more travel than an SRS.
- A cluster sample must use every neighborhood.
! Clusters should each be a small picture of the population. Here strata would be better.
?? In a line of 500 parts, a worker picks a random start from 1 to 20 and then takes every 20th part. How many parts are in the sample?
= 25
- 20
- 10
- 500
! $500\div 20$
?? A teacher writes 30 names on slips, mixes them, draws one, writes it down, puts it back, and draws again. What is this called?
= sampling with replacement
- sampling without replacement
- cluster sampling
- systematic sampling
! The same student can be chosen twice.
?? Which plan gives a simple random sample of 10 of 50 trees?
= Number the trees 1 to 50 and use a random number generator to get 10 different numbers.
- Choose the 10 trees closest to the road.
- Choose 1 tree at random from each of 10 rows of 5 trees.
- Choose 2 rows of 5 trees at random and use them all.
! The third plan is stratified, and the fourth is a cluster sample.
>> A library system has 12 branches: 4 large city branches and 8 small town branches. The city and town users want different things. (a) Name the better method for a sample of 300 users: stratified by type of branch, or a cluster sample of 2 branches. (b) Give the reason. (c) Describe the method in steps. || (a) stratified. (b) City and town users differ. Both kinds will be in the sample, and a cluster sample of 2 branches could miss one kind. (c) Make a numbered list of all city users and another of all town users. Use a random number generator to take an SRS from each list. Combine them to get 300 users.
\end{practice}
