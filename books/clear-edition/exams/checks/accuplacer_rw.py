# Reading and writing: answers worked out a second time from the question alone (tool.py key NAME prints no answers), 26 December 2026.
# Run: compares them with the printed key. If a source file changes, solve its questions again: the letters may move.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../accuplacer');import tool,re
A={'13-01':'DCBADCABBCADBDAC','13-02':'BDACABCDDCABCDBA','13-03':'CADBACDBDACBADBCBA','13-04':'ADCBCBDAACDBDACBBA','13-05':'BCDADCABBDACABDCAB','13-06':'CBDAABDCBCDAABCD','13-07':'CADBCDBAABDCBCDABD','13-99':'ABDCDCBACDABBDACDCAB',
'14-01':'ABCDADBACBDCA','14-02':'BCDACADBBACDBC','14-03':'ADBACABCDCAB','14-04':'DABCBACDADCA','14-05':'DBACADCBBDCADC','14-06':'DBACACDBACBD','14-07':'ADBCDBACABCDBDACCA','14-08':'CBADCBADBCADBAD','14-99':'CDABDBCCAABDDCBCAAAB','15-01':'DACBBACDBA','15-02':'ACDBDACB','15-99':'BCDAABCDBD',
'r1':'BCADBDACBADCBCDADACB','r2':'BADBADCDBCAABDCDABCC','w1':'CDABCBDBDCACDBCAABADBDCDC','w2':'BDDAAABCBCADCDBCABDDBCACB'}
n=bad=0
for k,v in A.items():
    if k[0].isdigit():K=''.join(tool.place(open(f'exams/accuplacer/src/{k}.tex').read(),k)[1])
    else:
        s=open('exams/books/accuplacer/tests.tex').read();s=s[s.index('\\startexam{'+k+'}'):];s=s[:s.index('\\backpart')];K=''.join(re.findall(r'(?m)\{([ABCD])(?:\. .*)?\}$',s))
    n+=len(K)
    if K!=v:
        for i,(a,b) in enumerate(zip(K,v),1):
            if a!=b:print(k,i,'key',a,'solved again',b);bad+=1
        if len(K)!=len(v):print(k,'length',len(K),len(v));bad+=1
print(n,'questions,',bad,'differences')
