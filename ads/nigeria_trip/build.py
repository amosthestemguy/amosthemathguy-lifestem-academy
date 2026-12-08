# Builds 9:16 captioned shorts from the Usaku FM Media Tour interview (16:9 footage, letterboxed).
import json,subprocess,sys,urllib.parse as U,os
SRC=sys.argv[1]; WJ=sys.argv[2]; OUT=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
W=[w for x in json.load(open(WJ)) for w in x['words']]
FIX={'Eola':'Yola','Eula':'Yola','Adamar':'Adamawa','Adama':'Adamawa','great based':'grade-based','robbing':'growing'}
def tt(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,62,&H00FFFFFF,&H00FFFFFF,&H00702400,&H00000000,1,0,0,0,100,100,0,0,1,4,0,8,70,70,1330,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for c in json.load(open(sys.argv[4])):
    a,b=c['a'],c['b']; ws=[w for w in W if a-0.05<=w['s'] and w['e']<=b+0.25]
    text=' '.join(w['w'].strip() for w in ws)
    for k,v in list(FIX.items())+list(c.get('repl',{}).items()): text=text.replace(k,v)
    nw=text.split(); n0=len(ws)
    # map each new word to a time on the original word timeline (proportional when counts differ)
    T=[(ws[min(n0-1,int(i*n0/len(nw)))]['s']-a, ws[min(n0-1,int(i*n0/len(nw)))]['e']-a) for i in range(len(nw))]
    ev=[];cur=[]
    for i,w in enumerate(nw):
        if cur and (len(cur)>=5 or T[i][0]-T[cur[-1]][1]>0.7 or nw[cur[-1]][-1:] in '.?!,'):
            ev.append([T[cur[0]][0],T[cur[-1]][1],' '.join(nw[j] for j in cur)]);cur=[]
        cur.append(i)
    if cur: ev.append([T[cur[0]][0],T[cur[-1]][1],' '.join(nw[j] for j in cur)])
    for i in range(len(ev)-1): ev[i][1]=ev[i+1][0]
    ass=f"{OUT}/{c['id']}.ass"; open(ass,'w').write(HDR+''.join(f"Dialogue: 0,{tt(s)},{tt(e)},Cap,,0,0,0,,{t}\n" for s,e,t in ev))
    fr,en=f"{OUT}/{c['id']}_card.png",f"{OUT}/{c['id']}_end.png"
    q=lambda d:'&'.join(f"{k}={U.quote(v)}" for k,v in d.items())
    subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/shot.js',json.dumps([[q({'title':c['title'],'who':c['who']}),fr],[q({'mode':'end'}),en]])],check=True)
    d=b-a; out=f"{OUT}/{c['id']}.mp4"
    fc=(f"[0:v]setpts=PTS-STARTPTS,fps=30,scale=1080:608,setsar=1[v];[1:v][v]overlay=0:646:shortest=1,ass={ass},format=yuv420p[vm];"
        f"[0:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st={d-0.3}:d=0.3,aresample=48000,loudnorm=I=-16:TP=-1.5[am];"
        f"[2:v]fps=30,format=yuv420p,fade=t=in:d=0.4[ve];anullsrc=r=48000:cl=mono,atrim=0:3.5[ae];[vm][am][ve][ae]concat=n=2:v=1:a=1[vo][ao]")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(d),'-i',SRC,'-loop','1','-t',str(d),'-i',fr,'-loop','1','-t','3.5','-i',en,
        '-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','medium','-crf','22','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
    print(out, round(d,1),'s', len(ev),'captions')
