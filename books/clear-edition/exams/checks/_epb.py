"""Exam Practice of the BC book for chapters 6, 7 and 8: base(ch) runs the AB file without its last line; swap(i) puts the question made last in place of question i."""
from _ep import *
import _calc,re as re_
def base(ch,g):
    s=open(ROOT+f'exams/checks/calculus_{ch}-99.py').read();s=s[:s.rindex('\nep(')]
    if 'CLEP()' in s:s=re_.sub(r'\nCLEP\(\)\n(T\(.*\n)*','\n',s)
    exec(s,g)
def swap(i):
    q=_calc.L.pop();m=[k for k,z in enumerate(_calc.L) if z[2]];_calc.L[m[i]]=q
def swapw(i):
    q=_calc.L.pop();m=[k for k,z in enumerate(_calc.L) if not z[2]];_calc.L[m[i]]=q
