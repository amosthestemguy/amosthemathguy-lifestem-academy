\input{exams/statistics/stat}
\topic{3.6}{Experimental Designs and What You Can Conclude}

\begin{definitions}
\defn{Completely randomized design}{All the units are assigned to the treatments completely at random.}{}
\defn{Block}{A group of units that are similar in a variable that affects the response.}{}
\defn{Randomized block design}{Make blocks first. Then assign the treatments at random \textbf{inside each block}.}{}
\defn{Matched pairs design}{Blocks of size 2, for two treatments. Or each unit gets both treatments, in a random order.}{}
\end{definitions}

\key{Block for what you can see and expect to matter. Randomize for everything else. \; Random \textbf{selection} lets you speak about the \textbf{population}. Random \textbf{assignment} lets you speak about \textbf{cause}.}

\skill{Completely randomized design}
\extfig{Describe a completely randomized design to compare two foods, A and B, for 40 dogs.}{
Assign 20 of the 40 dogs at random to food A and the other 20 to food B. & No groups are made first.\\
After 6 weeks, compare the mean gain in weight. & Always say what is compared.}{\begin{tikzpicture}[font=\scriptsize,b/.style={draw=navy,fill=tint,rounded corners=2pt,inner sep=3pt,align=center}]\node[b](a) at (0,0){40\\dogs};\node[b](x) at (1.9,.6){20: food A};\node[b](y) at (1.9,-.6){20: food B};\node[b](c) at (4.1,0){compare\\gain};\draw[-Stealth](a)--(x);\draw[-Stealth](a)--(y);\draw[-Stealth](x)--(c);\draw[-Stealth](y)--(c);\node[orange] at (.45,.95){random};\end{tikzpicture}}

\skill{Randomized block design}
\extfig{The 40 dogs are 24 small and 16 large. Large dogs gain more weight on any food. Describe a randomized block design.}{
1. Make two blocks: 24 small, 16 large. & Block by size, because size affects the gain.\\
2. In \textbf{each} block, assign half to A and half to B at random. & Two separate random assignments\\
3. Compare A and B inside each block. & Then combine the results.}{\begin{tikzpicture}[font=\scriptsize,b/.style={draw=navy,fill=tint,rounded corners=2pt,inner sep=3pt,align=center}]\node[b](d) at (0,0){40\\dogs};\node[b](s) at (1.45,.9){24\\small};\node[b](l) at (1.45,-.9){16\\large};\node[b](p) at (3.3,1.3){12: A};\node[b](q) at (3.3,.5){12: B};\node[b](r) at (3.3,-.5){8: A};\node[b](t) at (3.3,-1.3){8: B};\draw[-Stealth](d)--(s);\draw[-Stealth](d)--(l);\draw[orange,-Stealth](s)--(p);\draw[orange,-Stealth](s)--(q);\draw[orange,-Stealth](l)--(r);\draw[orange,-Stealth](l)--(t);\node[orange] at (2.5,0){random};\end{tikzpicture}}
\ext{What is the benefit of blocking by size in Example 2?}{
It separates the variation in gain that comes from size from the rest of the variation. & Small dogs are compared only with small dogs.\\
So a difference between the foods is easier to see. & The comparison is more precise.}
\ext{A field is dry in the north and wet in the south. A farmer tests 3 kinds of corn. How should the farmer block?}{
Two blocks: the north part and the south part & Water affects the yield.\\
Plant all 3 kinds in each block, at random places. & Every treatment occurs in every block.}
\ext{Is ``blocks'' the same as ``strata''?}{
No. Strata are used when we \textbf{select a sample}. Blocks are used when we \textbf{assign treatments}. & The idea is alike: group similar units first.}

\skill{Matched pairs}
\ext{Twenty people test two shoe soles. Each person wears sole A on one foot and sole B on the other. Chance decides which foot gets A. Why is this a good design?}{
It is a matched pairs design. & Each person is a pair of feet.\\
Both soles meet the same person, the same walking, and the same roads. & Differences between people do not hide the difference between soles.}
\ext{Thirty students take a memory test after sleeping 8 hours and another after sleeping 5 hours. What must be random?}{
The \textbf{order} & Half of the students, chosen at random, have 8 hours first.\\
Without this, practice on the first test could explain a better second score. & Order would be a confounding variable.}
\ext{Forty patients are put in 20 pairs with the same age and weight. One patient in each pair is chosen at random for the new drug. Name the design.}{
Matched pairs & Pairs are made by matching on age and weight. The other patient in each pair gets the old drug.}

\skill{What can we conclude?}
\extfig{Use the table to decide what a study can show.}{
Random selection $\rightarrow$ the population & Who is in the sample?\\
Random assignment $\rightarrow$ cause & How are the treatments given?\\
Both, one, or none can be true. & Check each one separately.}{{\footnotesize\renewcommand{\arraystretch}{1.2}\begin{tabular}{|>{\raggedright}p{1.15cm}|>{\raggedright}p{1.8cm}|>{\raggedright\arraybackslash}p{1.8cm}|}\hline\rowcolor{tint}&Assigned at random&Not assigned\\\hline Selected at random&cause, for the population&association, for the population\\\hline Not selected&cause, for similar units&association, for similar units\\\hline\end{tabular}}}
\ext{Volunteers were assigned at random to walk or not to walk each day. The walkers had a larger drop in blood pressure, and the difference was too large to be explained by chance. What can we conclude?}{
Walking \textbf{caused} a larger drop in blood pressure & Random assignment\\
for people \textbf{similar to these volunteers}. & No random selection}
\ext{A random sample of 900 adults in a state shows that those who garden sleep better. What can we conclude?}{
For adults in this state, gardening is \textbf{associated} with better sleep. & Random selection, so we can speak about the state\\
We cannot say that gardening causes better sleep. & No random assignment}

\world{School lunch, Finland}{carrot}{A team tests whether placing carrots first in the lunch line makes children take more. It has 12 schools: 6 large and 6 small. School size affects how much is taken. Describe a design.}{Use a randomized block design. Block by size. In the large block, choose 3 of the 6 schools at random to place carrots first; do the same in the small block. The other 6 schools keep the usual order. Compare the mean amount of carrots taken for each child inside each block.}
\storynote{In the 1920s Ronald Fisher worked at Rothamsted, a farm research station in England. He showed how blocks and random assignment give fair tests of crops when the soil differs from place to place. His book \emph{The Design of Experiments} came out in 1935.}{Websites test two versions of a page by sending each visitor to one version at random.}

\begin{practice}
>> All 90 mice are assigned at random to 3 diets with no groups made first. Name the design. || completely randomized design
>> Runners are grouped as beginners and experts. In each group, two training plans are assigned at random. Name the design. || randomized block design, with experience as the blocking variable
>> Each of 25 cooks uses two knives in a random order. Name the design. || matched pairs design
>> In problem 2, why is it good to block by experience? || Experience affects running time. Blocking separates this variation, so the plans can be compared more precisely.
>> In problem 3, why must the order be random? || so that practice or tiredness does not favor one knife
>> A volunteer group is assigned at random to two treatments. Can we conclude cause? For whom? || Yes, for people similar to the volunteers
>> A random sample of homes shows that homes with cats have fewer mice. Can we say that cats cause this? || No. No treatment was assigned at random.
>> A medicine test has 30 women and 20 men. The response differs between women and men. Describe the blocks. || one block of 30 women and one block of 20 men; in each block, half are assigned at random to each treatment
>> Which should you block by in a test of two teaching methods: eye color or last year's test score? Why? || last year's test score; it affects the response
>> How many units are in each block of a matched pairs design with matched people? || 2
>> A scientist blocks by age and then lets the subjects choose a treatment. What is wrong? || The treatments must be assigned at random inside each block.
?? Sixteen plots of land lie along a river: 8 are near it, and 8 are far away. Nearness changes the yield. Which design is best for comparing two seeds?
= Block by nearness. In each block, assign 4 plots at random to each seed.
- Plant seed 1 near the river and seed 2 far away.
- Assign all 16 plots to seed 1 this year and seed 2 next year.
- Let the farmer choose the best plots for seed 1.
! Each seed is used near the river and far away.
?? What is the purpose of blocking?
= to separate the variation caused by the blocking variable, so that treatments are compared more precisely
- to make sure the sample represents the population
- to keep the subjects from knowing their treatment
- to avoid the need for random assignment
! Random assignment is still needed inside each block.
?? Fifty volunteers rate two mattresses. Each sleeps one week on each mattress, and the order is decided by chance. What is this?
= a matched pairs experiment
- a completely randomized experiment
- a prospective observational study
- a stratified random sample
! Each person gets both treatments.
?? A study uses a random sample of adults from a city, assigns them at random to two diets, and finds a large difference. What can it conclude?
= The diet caused the difference, and the result applies to adults in the city.
- The diet is associated with the difference, but cause cannot be shown.
- The diet caused the difference, but only for the people in the study.
- Nothing, because two kinds of randomness cannot be used together.
! Selection gives the population. Assignment gives the cause.
?? Which is a reason to choose matched pairs and not a completely randomized design?
= People differ from each other a lot, and each person can use both products.
- The first treatment changes the person for life.
- There are 5 treatments to compare.
- The researcher does not want to use chance.
! Comparing each person with the same person removes the differences between people.
?? In a randomized block design, which statement is true about units in the same block?
= They are similar in the blocking variable.
- They all get the same treatment.
- They are as different as possible.
- They are chosen at random from the population.
! Homogeneous blocks give a precise comparison.
?? Volunteers in a vaccine experiment are assigned at random. A friend says, ``The result is worthless because the volunteers are not a random sample.'' Which reply is best?
= The experiment can still show cause and effect for people similar to the volunteers.
- The friend is right, because all experiments need a random sample.
- The volunteers are a random sample because they were assigned at random.
- The result applies to all people because it is an experiment.
! It is often not possible or not ethical to choose subjects at random.
?? A design has 3 blocks of 10 trees and 2 treatments. How many trees in each block get each treatment if the groups are equal?
= 5
- 10
- 15
- 6
! 10 trees in each block, split in two
>> A company tests two keyboards, P and Q, with 24 workers: 10 fast typists and 14 slow typists. The response is the number of words typed in 5 minutes. (a) Describe a randomized block design. (b) Describe a matched pairs design in which each worker uses both keyboards. (c) Give one advantage of (b) over (a). || (a) Block by typing speed. Assign 5 of the 10 fast typists at random to P and the rest to Q. Assign 7 of the 14 slow typists at random to P and the rest to Q. Compare the mean number of words inside each block. (b) Each worker types for 5 minutes on each keyboard. Chance decides which one is first. Look at the difference P minus Q for each worker. (c) Each worker is compared with the same worker, so differences in typing speed do not affect the comparison.
\end{practice}
