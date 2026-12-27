"""What a workbook chapter file can say. One file per chapter: kdp/wb/BOOK/NN.py, starting with  from api import *
T(key)               start the sheet for one lesson. key = the textbook file's name without .tex, e.g. '01-07'
  options: cols=2 (columns for P), split=2 (rows of P on the first page), wcols=2 (columns for W), big=False
R(text)              Remember: the method in one or two short lines
F(problem, steps, blanks)   Finish the example. steps = [(math, note), ...]; use \\blk for each blank; blanks = list of the missing pieces in order
P(q, a, check)       practice problem      M(q, a, check)  find the mistake      W(q, a, check)  real-world or history problem
X(q, a, check)       short problem saved for a later Look Back (exactly 3 per lesson)
check = something Python works out to True, computed FROM THE PROBLEM, not from your typed answer alone; or 'hand: why' when code can't."""
import math, itertools, statistics
from fractions import Fraction as Q
from math import gcd, comb, factorial, sqrt, pi, sin, cos, tan, asin, acos, atan, log, log10, exp, isclose
import sympy as sp
from sympy import symbols, solve, simplify, expand, factor, Eq, Rational, S
x,y,z,a_,b_,c_,n_,t_ = symbols('x y z a b c n t')
def near(u,v,tol=1e-6): return abs(float(u)-float(v))<=tol
TOPICS=[]
def T(key,cols=2,split=2,wcols=2,big=False): TOPICS.append(dict(key=key,cols=cols,split=split,wcols=wcols,big=big,R=None,F=None,P=[],M=[],W=[],X=[]))
def R(s): TOPICS[-1]['R']=s
def F(q,steps,blanks): TOPICS[-1]['F']=(q,steps,blanks)
def _add(k,q,a,check):
    t=TOPICS[-1]
    if not (check is True or check==True or (isinstance(check,str) and check.startswith('hand:'))): raise AssertionError(f"{t['key']} {k}: check failed for {q[:90]}  ->  {a[:60]}  (check={check!r})")
    t[k].append((q,a,isinstance(check,str)))
def P(q,a,check): _add('P',q,a,check)
def M(q,a,check): _add('M',q,a,check)
def W(q,a,check): _add('W',q,a,check)
def X(q,a,check): _add('X',q,a,check)
