#!/usr/bin/env python3
# Writes exams/books/ap-statistics/formulas.tex. All table values are computed here with the functions of _apstat.py,
# then checked a second way (series and numerical integration with mpmath).
from _apstat import *
import mpmath as mp,os
OUT='exams/books/ap-statistics/formulas.tex'
z=lambda v:show(v,'4')
def ztab(neg):
    o=r'{\scriptsize\setlength{\tabcolsep}{4.2pt}\renewcommand{\arraystretch}{1.17}\begin{tabular}{|c|'+'c'*10+r'|}\hline\rowcolor{tint}$z$&'+'&'.join(f'.0{j}' for j in range(10))+r'\\\hline'+'\n'
    rows=[i/10 for i in range(-34,1)] if neg else [i/10 for i in range(0,35)]
    for k,a in enumerate(rows):
        s='-' if neg else '';v=[Phi(a-(j/100) if neg else a+j/100) for j in range(10)]
        for j,p in enumerate(v):assert abs(p-float(mp.ncdf(a-(j/100) if neg else a+j/100)))<1e-9
        o+=f'${s}{abs(a):.1f}$&'+'&'.join(f'{p:.4f}' for p in v)+r'\\'+('\\hline' if k%5==4 else '')+'\n'
    return o+(r'\hline' if len(rows)%5 else '')+r'\end{tabular}}'
tails=[.25,.20,.15,.10,.05,.025,.02,.01,.005,.0025,.001,.0005]
def ttab():
    o=r'{\scriptsize\setlength{\tabcolsep}{3.4pt}\renewcommand{\arraystretch}{1.13}\begin{tabular}{|c|'+'c'*12+r'|}\hline\rowcolor{tint}$df$&'+'&'.join(f'{t:.4f}'.rstrip('0')[1:] for t in tails)+r'\\\hline'+'\n'
    D=list(range(1,31))+[40,50,60,80,100,1000,INF]
    for k,d in enumerate(D):
        v=[invt(1-t,d) if d!=INF else invnorm(1-t,0,1) for t in tails]
        for t,q in zip(tails,v):
            if d!=INF:assert abs(float(mp.quad(lambda x:mp.gamma((d+1)/2)/mp.sqrt(d*mp.pi)/mp.gamma(d/2)*(1+x*x/d)**(-(d+1)/2),[q,q+5,q+50,mp.inf]))-t)<1e-6,(d,t)
        o+=(r'$\infty$' if d==INF else str(d))+'&'+'&'.join(f'{q:.3f}' if q<100 else f'{q:.1f}' for q in v)+r'\\'+('\\hline' if k%5==4 else '')+'\n'
    return o+r'\hline\rowcolor{tint}C\%&'+'&'.join(f'{100*(1-2*t):g}\\%' for t in tails)+r'\\\hline\end{tabular}}'
def xtab():
    T=[.25,.20,.15,.10,.05,.025,.02,.01,.005,.0025,.001,.0005]
    o=r'{\scriptsize\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.17}\begin{tabular}{|c|'+'c'*12+r'|}\hline\rowcolor{tint}$df$&'+'&'.join(f'{t:.4f}'.rstrip('0')[1:] for t in T)+r'\\\hline'+'\n'
    D=list(range(1,31))+[40,50,60,80,100]
    for k,d in enumerate(D):
        v=[invchi(1-t,d) for t in T]
        for t,q in zip(T,v):assert abs(float(mp.gammainc(d/2,q/2,mp.inf,regularized=True))-t)<1e-7
        o+=f'{d}&'+'&'.join(f'{q:.2f}' for q in v)+r'\\'+('\\hline' if k%5==4 else '')+'\n'
    return o+r'\end{tabular}}'
F=r'''\backpart{Formulas and Facts}
Formulas and tables are given in the exam. Learn what each one is for.\par
\begin{multicols}{2}\raggedcolumns\raggedright\small\setlength{\parskip}{3.5pt}\setlength{\parindent}{0pt}
\fsub{One-variable data}
$\xb=\dfrac{\sum x}{n}$ \qquad $s=\sqrt{\dfrac{\sum(x-\xb)^2}{n-1}}$ \qquad $z=\dfrac{x-\text{mean}}{\text{SD}}$

$\text{IQR}=Q_3-Q_1$. Outliers: below $Q_1-1.5\,\text{IQR}$ or above $Q_3+1.5\,\text{IQR}$

\fsub{Regression}
$\hat y=a+bx$ \qquad residual $=y-\hat y$

The line goes through $(\xb,\ \bar y)$.

$r^2$: the proportion of the variation in $y$ explained by the linear association with $x$

\fsub{Probability}
$P(A^C)=1-P(A)$

$P(A\cup B)=P(A)+P(B)-P(A\cap B)$

$P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$

Independent: $P(A\mid B)=P(A)$ and $P(A\cap B)=P(A)P(B)$

\fsub{Random variables}
$\mu_X=\sum x\,P(x)$ \qquad $\sigma_X=\sqrt{\sum(x-\mu_X)^2P(x)}$

Binomial: $P(X=x)=\dbinom nx p^x(1-p)^{n-x}$

$\mu=np$ \qquad $\sigma=\sqrt{np(1-p)}$

Normal: about 68\%, 95\%, and 99.7\% within 1, 2, and 3 standard deviations

\fsub{Sampling distributions}
$\mu_{\ph}=p$, \; $\sigma_{\ph}=\sqrt{\dfrac{p(1-p)}{n}}$

$\sigma_{\ph_1-\ph_2}=\sqrt{\dfrac{p_1(1-p_1)}{n_1}+\dfrac{p_2(1-p_2)}{n_2}}$

$\mu_{\xb}=\mu$, \; $\sigma_{\xb}=\dfrac{\sigma}{\sqrt n}$

$\sigma_{\xb_1-\xb_2}=\sqrt{\dfrac{\sigma_1^2}{n_1}+\dfrac{\sigma_2^2}{n_2}}$

\fsub{Inference}
Interval: statistic $\pm$ (critical value)(standard error)

Test: $\dfrac{\text{statistic}-\text{value in }H_0}{\text{standard error}}$

$p$: $z=\dfrac{\ph-p_0}{\sqrt{p_0(1-p_0)/n}}$

$p_1-p_2$: \; $\ph_c=\dfrac{x_1+x_2}{n_1+n_2}$, \; $z=\dfrac{\ph_1-\ph_2}{\sqrt{\ph_c(1-\ph_c)\left(\frac1{n_1}+\frac1{n_2}\right)}}$

$\mu$ or $\mu_d$: \; $t=\dfrac{\xb-\mu_0}{s/\sqrt n}$, \; $df=n-1$

$\mu_1-\mu_2$: \; $t=\dfrac{\xb_1-\xb_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$, \; $df$ from a calculator

Tables of counts: $\chi^2=\sum\dfrac{(\text{observed}-\text{expected})^2}{\text{expected}}$, \; $df=(\text{rows}-1)(\text{columns}-1)$, \; expected $=\dfrac{(\text{row total})(\text{column total})}{\text{table total}}$

\fsub{Conditions}
\textbf{Random}: random sample or random assignment

\textbf{10\%}: $n\le 0.10N$ (samples without replacement, not experiments)

\textbf{Proportions}: at least 10 successes and 10 failures (test for $p$: use $p_0$; test for $p_1-p_2$: use $\ph_c$)

\textbf{Means}: normal population, or $n\ge30$, or no strong skewness and no outliers in the sample

\textbf{Chi-square}: all expected counts greater than 5

\fsub{Decision}
$p$-value $\le\alpha$: reject $H_0$; there \textbf{is} convincing statistical evidence for $H_a$.

$p$-value $>\alpha$: fail to reject $H_0$; there is \textbf{not} convincing statistical evidence for $H_a$.
\end{multicols}
'''
def cap(t,sub):return r'\clearpage\fsub{'+t+'}'+sub+r'\par\smallskip'
pic=lambda s:r'{\centering '+s+r'\par}'
Q=r'''\newcommand{\taps}[1]{{\centering #1\par}}'''
T=cap('Table 1: The Standard Normal Curve, negative $z$','The number in the table is the area to the \\textbf{left} of $z$. The row gives $z$ to one decimal place, and the column gives the second decimal place. Example: the area to the left of $-1.96$ is 0.0250.')+pic(ztab(True))
T+=cap('Table 1: The Standard Normal Curve, positive $z$','The number in the table is the area to the \\textbf{left} of $z$. Example: the area to the left of $1.28$ is 0.8997.')+pic(ztab(False))
T+=cap('Table 2: $t$-Distributions','The top row is the area in the \\textbf{right} tail. The number in the table is $t^*$. The last row is the confidence level C. The row $\\infty$ is the standard normal curve. Example: for 95\\% confidence and $df=9$, $t^*=2.262$.')+pic(ttab())
T+=cap('Table 3: Chi-Square Distributions','The top row is the area to the \\textbf{right}. The number in the table is $\\chi^2$. Example: for $df=2$, the area to the right of 5.99 is 0.05.')+pic(xtab())
assert f'{Phi(-1.96):.4f}'=='0.0250' and f'{Phi(1.28):.4f}'=='0.8997' and f'{invt(.975,9):.3f}'=='2.262' and f'{invchi(.95,2):.2f}'=='5.99'
open(OUT,'w').write(r'\input{exams/statistics/stat}'+'\n'+F+T+'\n');print('ok')
