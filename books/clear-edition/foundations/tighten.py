# python3 foundations/tighten.py NAME  -> adds lessons whose last page is under 40% full to tight.txt (read from the last build)
import subprocess,re,sys
n=sys.argv[1];log=re.sub(r'\n(?=[^\n]{0,60}\.tex )','',open(f'out/{n}.txt',errors='ignore').read())
last=re.findall(r'LASTPAGE (\S+) (\d+)',log)
t=subprocess.run(['pdftotext','-bbox',f'out/{n}.pdf','-'],capture_output=True,text=True).stdout.split('<page ')[1:]
full=lambda p:max([float(y) for y in re.findall(r'yMax="([\d.]+)"',t[p-1]) if float(y)<725] or [0])
have=set(open('foundations/tight.txt').read().split());new=[];prev=0
for f,p in last:
    if full(int(p))<330:new.append(f);print('still spills' if f in have else 'spills',f,p,round(full(int(p))))
open('foundations/tight.txt','w').write('\n'.join(sorted(have|set(new)))+'\n');print(len(last),'lessons;',len(new),'spill')
