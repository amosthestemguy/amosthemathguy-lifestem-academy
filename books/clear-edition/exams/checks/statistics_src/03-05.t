\input{exams/statistics/stat}
\topic{3.5}{Principles of a Good Experiment}

\begin{definitions}
\defn{Control group}{A group used for comparison. It may get no treatment, the usual treatment, or a placebo.}{}
\defn{Placebo}{A treatment that looks real but has no active part, such as a sugar pill.}{}
\defn{Placebo effect}{The difference between the average response to a placebo and the average response to no treatment.}{}
\defn{Random assignment}{Using chance to decide which unit gets which treatment.}{}
\defn{Replication}{Giving each treatment to more than one experimental unit.}{}
\defn{Single-blind and double-blind}{\textbf{Single-blind}: either the subjects or the people who work with them do not know who gets which treatment. \textbf{Double-blind}: neither group knows.}{}
\end{definitions}

\key{A good experiment has four things: \textbf{comparison} of at least two groups, \textbf{random assignment}, \textbf{replication}, and \textbf{direct control} (keep other conditions the same).}

\skill{Find the four principles}
\ext{Sixty tomato plants are used to test a new plant food. Chance decides which 30 get the food and which 30 get none. All get the same water, soil, and light. After 8 weeks the tomatoes are weighed. Find the four principles.}{
Comparison: food and no food & The group with no food is the control group.\\
Random assignment: chance decides & Makes the groups similar at the start\\
Replication: 30 plants in each group & Not one plant in each\\
Direct control: same water, soil, and light & So these cannot explain a difference}
\ext{Why is a control group needed in Example 1?}{
Tomatoes grow in 8 weeks even without the food. & Without a comparison, we cannot know how much is due to the food.}
\ext{What does random assignment do in Example 1?}{
It makes the two groups about the same in other things, such as the strength of the plants. & These are extraneous variables: they affect the response but are not being studied.\\
So a large difference at the end can be explained by the food. & Write both parts of the reason.}
\ext{A student gives plant food to 1 plant and none to 1 other plant. What is missing?}{
Replication & One plant may be stronger by chance.\\
With more plants in each group, chance differences even out. & }

\skill{Carry out random assignment}
\ext{Describe how to assign 40 volunteers to two groups of 20 with a random number generator.}{
1. Number the volunteers 1 to 40. & Each has a different number.\\
2. Generate 20 different random whole numbers from 1 to 40. & No repeats\\
3. These 20 people get the new treatment. The other 20 get the usual treatment. & Say what each group gets.}
\ext{Do Example 5 with slips of paper.}{
Write ``new'' on 20 equal slips and ``usual'' on 20 equal slips. Mix them in a box. Each volunteer draws one slip and keeps it. & Equal slips, mix, one for each person, no replacement}
\ext{A doctor puts the sickest patients in the new-treatment group. Why is this a problem?}{
How sick a patient is becomes a \textbf{confounding variable}. & It is linked to the treatment and to the result.\\
If the new group does worse, we cannot tell if it is because of the treatment or because they were sicker. & Random assignment prevents this.}

\skill{Placebo and blinding}
\ext{In a study of a headache pill, the control group gets a sugar pill of the same size and color. Why?}{
People may feel better because they believe they got a pill. & This is the placebo effect.\\
Both groups believe the same, so the only difference is the active part of the pill. & }
\ext{In Example 8, the patients do not know which pill they got, but the nurses who ask about the pain know. Single-blind or double-blind?}{
Single-blind & Only one group does not know.\\
To make it double-blind, the nurses must not know either. & A nurse who knows may, without meaning to, ask or record in a different way.}
\ext{Mean pain drops by 1.1 points with no pill, 2.0 points with a sugar pill, and 3.4 points with the real pill. Find the placebo effect. How much more does the real pill do than the sugar pill?}{
Placebo effect: $2.0-1.1=<<.9|1>>$ point & Placebo minus no treatment\\
Real pill compared with placebo: $3.4-2.0=<<1.4|1>>$ points & This is the effect of the active part.}
\ext{Can an experiment on two ways of teaching reading be double-blind?}{
Not fully & Students and teachers know which way is used.\\
But the person who marks the reading test can be blind. & Blind the person who measures when possible.}

\world{Better sleep, Sweden}{crescent-moon}{A team wants to test if a warm bath before bed helps people fall asleep faster. It has 80 volunteers. Name two treatments, one condition to control directly, and the response variable.}{Treatments: a 20-minute warm bath, or 20 minutes of quiet sitting. Control: the same bedtime and the same room temperature for all. Response: the minutes needed to fall asleep.}
\storynote{In 1948 a British team published its test of the drug streptomycin on patients with tuberculosis. Austin Bradford Hill used random numbers to decide who got the drug. It is known as one of the first modern medical trials with random assignment.}{Today, new vaccines are tested in randomized, double-blind experiments with tens of thousands of volunteers.}

\begin{practice}
>> Name the four principles of a good experiment. || comparison, random assignment, replication, direct control
>> An experiment gives a new soap to 50 people, and their skin gets better. What is missing? || a control group (comparison)
>> A coach lets the players choose one of two training plans. Which principle is missing? || random assignment
>> A baker tests a new oven and an old oven with 1 loaf in each. Which principle is missing? || replication
>> Name one thing to control directly in an experiment on two kinds of paint. || any one: the same wall, the same number of coats, the same weather
>> What does a placebo look like? || like the real treatment, but with no active part
>> Neither the patients nor the doctors know who gets the drug. Name this. || double-blind
>> Patients know their treatment, but the lab worker who measures does not. Name this. || single-blind
>> The mean score is 14 with no treatment and 17 with a placebo. Find the placebo effect. || <<17-14>>
>> Explain how to assign 60 mice to 3 diets, 20 mice each, with a random number generator. || Number the mice 1 to 60. Generate different random whole numbers from 1 to 60. The first 20 mice get diet 1, the next 20 get diet 2, and the last 20 get diet 3.
>> Why is it wrong to put the first 20 mice that you catch in one group? || The slow mice are caught first. The group would differ from the others at the start.
?? What is the main purpose of random assignment?
= to make the treatment groups similar in other variables
- to make the sample represent the population
- to make sure that each subject gets both treatments
- to keep the subjects from knowing their treatment
! Random \emph{selection} is what makes a sample represent a population.
?? An experiment on a skin cream uses a plain cream in the control group. Why?
= to take account of the placebo effect
- to give a larger sample
- to make the experiment an observational study
- to make all the subjects better
! Both groups believe that they may have the real cream.
?? Which is replication in an experiment?
= Each treatment is given to 25 plants.
- The same person measures every plant.
- Chance decides which plant gets which treatment.
- One plant gets no treatment.
! Replication means many units for each treatment.
?? In a test of two running shoes, all 40 runners run on the same track at the same time of day. What is this?
= direct control
- blinding
- replication
- random selection
! These conditions are kept the same.
?? A study of a pain drug is double-blind. Who does not know which treatment each patient gets?
= both the patients and the staff who work with them
- only the patients
- only the staff who work with them
- the people who read the final report
! Neither group knows.
?? Forty students volunteer for a memory study. The researcher gives the new method to the first 20 who arrive and the old method to the last 20. Which confounding variable is likely?
= how eager the students are
- the number of students
- the memory score
- the new method
! Students who come early may be more eager, and eager students may do better.
?? What is an extraneous variable?
= a variable that affects the response but is not the one being studied
- the variable that is being tested
- the outcome that is measured
- a variable that has no effect on the response
! For example, sunlight in a test of plant food
?? A company says, ``90\% of people who used our tea for 2 weeks got over their cold.'' Why is this weak evidence?
= Most colds end within 2 weeks without treatment, and there is no control group.
- The percent is too high to be true.
- Tea is a categorical variable.
- Two weeks is too short to measure a cold.
! There is nothing to compare with.
>> A school wants to know if listening to music changes test scores. It has 100 volunteers. (a) Name the treatments and the response variable. (b) Describe the random assignment. (c) Name two conditions to control directly. (d) Can the students be blind? || (a) treatments: a test with music, a test without music; response: the test score. (b) Number the students 1 to 100. Generate 50 different random numbers from 1 to 100. Those students take the test with music, and the others take it without. (c) the same test and the same time allowed. (d) No. They can hear if there is music.
\end{practice}
