\input{exams/statistics/stat}
\topic{6.6}{Type I Error, Type II Error, and Power}

\begin{definitions}
\defn{Type I error}{$H_0$ is true, but the test rejects it.}{}
\defn{Type II error}{$H_0$ is false, but the test fails to reject it.}{}
\defn{Probability of a Type I error}{It is the significance level $\alpha$.}{}
\defn{Power}{The probability that the test rejects $H_0$ when a given value in $H_a$ is true. \; Power $=1-P(\text{Type II error})$}{}
\end{definitions}

\key{Reject $H_0$: only a Type I error is possible. Fail to reject $H_0$: only a Type II error is possible. More power means a smaller probability of a Type II error.}

\skill{Name the errors}
\extfig{Fill in the table for a test.}{
$H_0$ true and rejected: Type I & A false alarm\\
$H_0$ false and not rejected: Type II & A missed effect\\
The other two decisions are correct. & }{{\footnotesize\renewcommand{\arraystretch}{1.3}\begin{tabular}{|l|c|c|}\hline\rowcolor{tint}&$H_0$ true&$H_0$ false\\\hline Reject $H_0$&Type I&correct\\\hline Fail to reject&correct&Type II\\\hline\end{tabular}}}
\ext{A factory tests $H_0\colon p=0.02$ against $H_a\colon p>0.02$, where $p$ is the proportion of faulty parts. If $H_0$ is rejected, the machine is stopped. Describe a Type I error and its result.}{
The true proportion is 0.02, but the test finds convincing evidence that it is more. & State both parts: the truth and the decision, in context.\\
Result: the machine is stopped for no reason, and the factory loses time. & What happens next?}
\ext{Describe a Type II error in Example 2 and its result.}{
The true proportion is more than 0.02, but the test does not find convincing evidence of this. & The truth is $H_a$. The decision is ``fail to reject''.\\
Result: the machine keeps running and makes too many faulty parts. & }
\ext{In Example 2, the test had $p$-value 0.03 and $\alpha=0.05$. Which error could have been made?}{
Reject $H_0$, because $0.03\le 0.05$. & Find the decision first.\\
Only a Type I error is possible. & A Type II error needs ``fail to reject''.}

\skill{Probability of a Type I error}
\ext{A test uses $\alpha=0.05$. $H_0$ is true. What is the probability of a Type I error?}{
0.05 & It is equal to $\alpha$. We choose it before the test.}
\ext{A Type I error would be very costly. Should a company use $\alpha=0.10$ or $\alpha=0.01$?}{
0.01 & A smaller $\alpha$ makes a Type I error less likely.\\
But a Type II error is then more likely. & There is always this exchange, if $n$ stays the same.}

\skill{Power}
@@
s0=sqrt(.25/100);cut=.5+zs(.9)*s0;s1=sqrt(.6*.4/100);pw=1-Phi((cut-.6)/s1)
@@
\ext{A test has power 0.80 when $p=0.60$. Interpret this. Find the probability of a Type II error.}{
If the true proportion is 0.60, the probability that the test will find convincing evidence and reject $H_0$ is 0.80. & Give the true value, then the decision.\\
$P(\text{Type II})=1-0.80=<<.2|2>>$ & }
\extfig{The left curve shows $\ph$ if $H_0\colon p=0.5$ is true. The right curve shows $\ph$ if $p=0.6$. The test rejects $H_0$ for $\ph$ to the right of the line. Which areas are $\alpha$, power, and Type II?}{
$\alpha$: left curve, right of the line & Reject when $H_0$ is true.\\
Power: right curve, right of the line & Reject when $p=0.6$.\\
Type II: right curve, left of the line & Fail to reject when $p=0.6$.}{\begin{tikzpicture}[font=\scriptsize]\fill[orange!35](2.823,0)--plot coordinates{(2.823,1.781)(2.893,1.845)(2.962,1.886)(3.031,1.900)(3.100,1.888)(3.169,1.849)(3.239,1.786)(3.308,1.701)(3.377,1.597)(3.446,1.479)(3.516,1.350)(3.585,1.215)(3.654,1.079)(3.723,0.944)(3.792,0.815)(3.862,0.693)(3.931,0.582)(4.000,0.481)(4.069,0.392)(4.139,0.316)(4.208,0.250)(4.277,0.196)(4.346,0.151)(4.415,0.115)(4.485,0.086)(4.554,0.064)(4.623,0.046)(4.692,0.033)(4.762,0.024)(4.831,0.016)(4.900,0.011)}--(4.900,0)--cycle;\fill[black!14](1.283,0)--plot coordinates{(1.283,0.021)(1.335,0.027)(1.386,0.035)(1.437,0.045)(1.489,0.057)(1.540,0.072)(1.591,0.089)(1.643,0.111)(1.694,0.136)(1.745,0.166)(1.797,0.201)(1.848,0.241)(1.899,0.287)(1.951,0.339)(2.002,0.398)(2.053,0.463)(2.105,0.535)(2.156,0.613)(2.207,0.697)(2.259,0.787)(2.310,0.881)(2.361,0.979)(2.413,1.079)(2.464,1.180)(2.515,1.281)(2.567,1.380)(2.618,1.475)(2.669,1.564)(2.721,1.646)(2.772,1.719)(2.823,1.781)}--(2.823,0)--cycle;\fill[navy!70](2.823,0)--plot coordinates{(2.823,0.495)(2.869,0.434)(2.915,0.378)(2.961,0.327)(3.007,0.281)(3.053,0.240)(3.099,0.204)(3.145,0.172)(3.190,0.145)(3.236,0.121)(3.282,0.100)(3.328,0.082)(3.374,0.067)(3.420,0.055)(3.466,0.044)(3.512,0.036)(3.558,0.028)(3.603,0.023)(3.649,0.018)(3.695,0.014)(3.741,0.011)(3.787,0.008)(3.833,0.006)(3.879,0.005)(3.925,0.004)(3.971,0.003)(4.016,0.002)(4.062,0.002)(4.108,0.001)(4.154,0.001)(4.200,0.001)}--(4.200,0)--cycle;\draw[navy,thick]plot coordinates{(0.000,0.011)(0.082,0.018)(0.163,0.027)(0.245,0.040)(0.327,0.058)(0.408,0.083)(0.490,0.117)(0.572,0.162)(0.653,0.218)(0.735,0.289)(0.817,0.376)(0.898,0.479)(0.980,0.598)(1.062,0.733)(1.143,0.881)(1.225,1.038)(1.307,1.198)(1.388,1.358)(1.470,1.508)(1.552,1.642)(1.633,1.754)(1.715,1.837)(1.797,1.886)(1.878,1.900)(1.960,1.876)(2.042,1.816)(2.123,1.725)(2.205,1.606)(2.287,1.466)(2.368,1.313)(2.450,1.152)(2.532,0.992)(2.613,0.837)(2.695,0.693)(2.777,0.563)(2.858,0.448)(2.940,0.350)(3.022,0.268)(3.103,0.201)(3.185,0.148)(3.267,0.107)(3.348,0.075)(3.430,0.052)(3.512,0.036)(3.593,0.024)(3.675,0.016)(3.757,0.010)(3.838,0.006)(3.920,0.004)(4.002,0.002)(4.083,0.001)(4.165,0.001)(4.247,0.000)(4.328,0.000)(4.410,0.000)(4.492,0.000)(4.573,0.000)(4.655,0.000)(4.737,0.000)(4.818,0.000)(4.900,0.000)};\draw[orange,thick]plot coordinates{(0.000,0.000)(0.082,0.000)(0.163,0.000)(0.245,0.000)(0.327,0.000)(0.408,0.000)(0.490,0.000)(0.572,0.000)(0.653,0.000)(0.735,0.001)(0.817,0.001)(0.898,0.002)(0.980,0.004)(1.062,0.006)(1.143,0.010)(1.225,0.016)(1.307,0.024)(1.388,0.036)(1.470,0.052)(1.552,0.075)(1.633,0.107)(1.715,0.148)(1.797,0.201)(1.878,0.268)(1.960,0.350)(2.042,0.448)(2.123,0.563)(2.205,0.693)(2.287,0.837)(2.368,0.992)(2.450,1.152)(2.532,1.313)(2.613,1.466)(2.695,1.606)(2.777,1.725)(2.858,1.816)(2.940,1.876)(3.022,1.900)(3.103,1.886)(3.185,1.837)(3.267,1.754)(3.348,1.642)(3.430,1.508)(3.512,1.358)(3.593,1.198)(3.675,1.038)(3.757,0.881)(3.838,0.733)(3.920,0.598)(4.002,0.479)(4.083,0.376)(4.165,0.289)(4.247,0.218)(4.328,0.162)(4.410,0.117)(4.492,0.083)(4.573,0.058)(4.655,0.040)(4.737,0.027)(4.818,0.018)(4.900,0.011)};\draw(0,0)--(4.90,0);\draw[dashed,thick](2.823,0)--(2.823,2.15);\node[below] at (1.867,0){0.5};\node[below] at (3.033,0){0.6};\node[navy,anchor=east] at (1.45,1.6){$H_0$ true};\node[orange,anchor=west] at (3.3,1.75){$p=0.6$};\node at (3.35,.75){power};\node at (2.42,.22){II};\draw(3.05,.1)--(3.9,-.42)node[right]{$\alpha$};\end{tikzpicture}}
\ext{Name four changes that make the power larger.}{
1. A larger sample & Less variability: the curves overlap less.\\
2. A larger $\alpha$ & The line moves toward the null value.\\
3. A true value farther from the null value & A large difference is easier to find.\\
4. A smaller standard error & For example, by using blocks or matched pairs in an experiment}
\ext{A researcher wants more power, but does not want more Type I errors. What should change?}{
The sample size should be larger. & This raises the power and keeps $\alpha$ the same.}

\skill{Which error is worse?}
\ext{A test checks drinking water. $H_0$: the water is safe. $H_a$: the water is not safe. Which error is more serious? What $\alpha$ would you suggest?}{
Type II: people drink water that is not safe. & Compare the results of the two errors.\\
Use a larger $\alpha$, such as 0.10. & This makes a Type II error less likely.}

\world{Fire alarms, Canada}{fire}{Think of a smoke alarm as a test. $H_0$: there is no fire. The alarm rings when it ``rejects'' $H_0$. Describe a Type I error, a Type II error, and the power.}{Type I: the alarm rings, but there is no fire. Type II: there is a fire, but the alarm does not ring. Power: the probability that the alarm rings when there is a fire.}
\storynote{Neyman and Egon Pearson described the two kinds of errors in papers from 1928 to 1933. The names ``Type I'' and ``Type II'' come from their work.}{Before a medical study begins, doctors choose the number of patients that gives high power, often 0.80 or 0.90.}

\begin{practice}
>> $H_0$ is true, and the test rejects it. Name the error. || Type I error
>> $H_0$ is false, and the test does not reject it. Name the error. || Type II error
>> The power is 0.73. Find $P(\text{Type II error})$. || <<.27|2>>
>> $P(\text{Type II error})=0.12$. Find the power. || <<.88|2>>
>> $\alpha=0.01$, and $H_0$ is true. Find $P(\text{Type I error})$. || 0.01
>> A test rejects $H_0$. Which error is possible? || Type I
>> A test does not reject $H_0$. Which error is possible? || Type II
>> $\alpha$ is changed from 0.05 to 0.10. What happens to the power? || It gets larger.
>> The sample size is changed from 200 to 80. What happens to the power? || It gets smaller.
>> $H_0\colon p=0.3$, $H_a\colon p>0.3$. For which true value is the power larger, $p=0.35$ or $p=0.50$? || $p=0.50$, because it is farther from 0.3
>> A new sign should raise the proportion of shoppers who recycle above 0.40. Describe a Type II error. || The sign does raise the proportion above 0.40, but the test does not find convincing evidence of this.
?? A school tests $H_0\colon p=0.75$ against $H_a\colon p>0.75$, where $p$ is the proportion of students who pass with a new plan. If $H_0$ is rejected, the school buys the plan. What is the result of a Type I error?
= The school buys a plan that does not raise the proportion.
- The school does not buy a plan that would raise the proportion.
- The school buys a plan that raises the proportion.
- The school does not buy a plan that does not work.
! $H_0$ is true but is rejected.
?? Which change makes a Type II error less likely but keeps $\alpha$ the same?
= a larger sample
- a smaller sample
- a smaller $\alpha$
- a two-sided test in place of a one-sided test
! A larger sample gives more power.
?? A test at $\alpha=0.05$ has $p$-value 0.08. Which error could have been made?
= Type II only
- Type I only
- both types
- no error is possible
! $H_0$ is not rejected.
?? The power of a test when $p=0.7$ is 0.91. What does this mean?
= If $p=0.7$, the test rejects $H_0$ with probability 0.91.
- If $H_0$ is true, the test rejects it with probability 0.91.
- The probability that $p=0.7$ is 0.91.
- If $p=0.7$, the test makes a Type II error with probability 0.91.
! Power is found with a value in $H_a$ taken as true.
?? A doctor tests $H_0$: the new drug has no side effect. Missing a real side effect would be very dangerous. Which $\alpha$ is best?
= 0.10
- 0.05
- 0.01
- 0.001
! A Type II error is worse here. A larger $\alpha$ makes it less likely.
?? $\alpha$ is lowered from 0.05 to 0.01, and $n$ does not change. What happens?
= Type I errors are less likely, and Type II errors are more likely.
- Type I errors are more likely, and Type II errors are less likely.
- Both types are less likely.
- The power gets larger.
! It is harder to reject $H_0$.
?? For $H_a\colon p>0.5$, when does the test have the most power?
= $n=400$, true $p=0.60$
- $n=100$, true $p=0.60$
- $n=400$, true $p=0.52$
- $n=100$, true $p=0.52$
! large sample, large difference
?? Twenty independent tests are made at $\alpha=0.05$, and all twenty null hypotheses are true. About how many Type I errors are expected?
= 1
- 0
- 5
- 19
! $20(0.05)$
>> A city tests $H_0\colon p=0.60$ against $H_a\colon p>0.60$, where $p$ is the proportion of homes that would use a new recycling bin. If there is convincing evidence, the city buys the bins. (a) Describe a Type I error and its result. (b) Describe a Type II error and its result. (c) The test gave $p$-value 0.02 with $\alpha=0.05$. Which error is possible? (d) Name one way to make the power larger. || (a) The true proportion is 0.60, but the test finds convincing evidence that it is more. The city buys bins that not enough homes use. (b) The true proportion is more than 0.60, but the test does not find convincing evidence. The city does not buy bins that would be used. (c) Type I, because $H_0$ is rejected. (d) Use a larger sample, or a larger $\alpha$.
\end{practice}
