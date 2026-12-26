# python3 exams/checks/show.py MODULE : print every question of a bank for reading
import sys;from precalc_engine import *
import precalc_engine as e
__import__(sys.argv[1]);n_=int(sys.argv[2]) if len(sys.argv)>2 else 2
for b in e.BANK:
    for k in range(len(b['params'])):
        try:s,r,w,y_=make(b,k)
        except Exception as z:print('ERR',b['id'],b['params'][k],type(z).__name__,str(z)[:250]);continue
        if k<n_:print(b['id'],'|',s.replace(r'\rule[-11pt]{0pt}{0pt}','').replace('\n',' ')[:330],'|',tex(r),'|',' ; '.join(map(tex,w)),'|',y_)
