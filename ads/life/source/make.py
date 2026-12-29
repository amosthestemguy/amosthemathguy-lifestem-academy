import json,sys,subprocess,os,re
from clips import *
W={k:json.load(open(f'../work/{k}.json')) for k in SRC}
run=lambda c:subprocess.run(c,shell=True,check=True)
def words(segs,t0=0):
    out=[];t=t0
    for s,a,b,_ in segs:
        for w in W[s]:
            if a-.12<=w[0]<b-.03:
                x=FIX.get((s,w[0]),w[2].strip())
                if x=='': 
                    if out: out[-1][1]=t+min(w[1],b)-a
                    continue
                out.append([max(t,t+w[0]-a),t+min(w[1],b)-a,x])
        t+=b-a
    KEEP={'I',"I'm",'AI','A1','A1s','God','Dave','Ephesians','Google','Euler','Maxwell','James','David','Christ','Studd:','C.','Minnesota','Mathematicians','WAEC'}
    for i in range(1,len(out)):
        x=out[i][2]
        if out[i-1][2][-1] not in '.?!:' and x.strip(',.?!') not in KEEP and x[0].isupper() and not x.startswith('C. T') : out[i][2]=x[0].lower()+x[1:]
        elif out[i-1][2][-1] in '.?!' and x[0].islower(): out[i][2]=x[0].upper()+x[1:]
    if out: out[0][2]=out[0][2][0].upper()+out[0][2][1:]
    return out,t
def chunks(ws,maxc):
    c=[];cur=[]
    for w in ws:
        if cur and (len(' '.join(x[2] for x in cur+[w]))>maxc or w[0]-cur[-1][1]>.6 or cur[-1][2][-1] in '.?!'): c.append(cur);cur=[]
        cur.append(w)
    if cur:c.append(cur)
    return c
ts=lambda t:f'{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}'
def ass(path,ws,voice,H=1920,y=None):
    size=150 if voice else 104;y=y or (1010 if voice else 1510)
    L=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080',f'PlayResY: {H}','WrapStyle: 0','[V4+ Styles]',
    'Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
    f'Style: C,Barlow Condensed ExtraBold,{size},&H00FFFFFF,&H00FFFFFF,&H001F1F1F,&H00000000,0,0,0,0,100,100,0,0,1,{0 if voice else 3},0,5,70,70,0,1',
    '[Events]','Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
    ch=chunks(ws,34 if voice else 21)
    for i,c in enumerate(ch):
        end=ch[i+1][0][0] if i+1<len(ch) and ch[i+1][0][0]-c[-1][1]<.9 else c[-1][1]+.25
        for j,w in enumerate(c):
            a=w[0];b=c[j+1][0] if j+1<len(c) else end
            if b<=a: continue
            t=' '.join(('{\\1c&H1FD2FF&}'+x[2]+'{\\1c&HFFFFFF&}') if k==j else x[2] for k,x in enumerate(c))
            L.append(f'Dialogue: 0,{ts(a)},{ts(b)},C,,0,0,0,,{{\\pos(540,{y})}}{t}')
    open(path,'w').write('\n'.join(L))
AF={'ap':'highpass=f=80,afftdn=nr=8:nf=-45','x':'highpass=f=80'}
def build(cid,segs,end=2.4):
    voice=segs[0][3]==0
    ws,T=words(segs);ass(f'../cards/{cid}.ass',ws,voice)
    open(f'../cards/{cid}.txt','w').write(' '.join(w[2] for w in ws))
    I='';G='';n=len(segs)
    for i,(s,a,b,x) in enumerate(segs):
        d=b-a;I+=f' -ss {a} -t {d:.3f} -i "{SRC[s]}"'
        af=AF.get(s,AF['x'])
        G+=f'[{i}:a]{af},aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={d-.05:.3f}:d=0.05,apad,atrim=0:{d:.3f}[a{i}];'
        if not voice:
            cr=f'crop=1037:960:{max(0,min(883,x-518))}:90,scale=1080:1000' if s=='ap' else f'crop=590:546:{x-295}:611,scale=1080:1000:flags=lanczos,unsharp=5:5:0.6'
            G+=f'[{i}:v]{cr},setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1,trim=0:{d:.3f},setpts=PTS-STARTPTS[v{i}];'
    G+=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5,aresample=48000,apad,atrim=0:{T+end:.3f}[A];'
    I+=f' -loop 1 -framerate 30 -t {T:.3f} -i ../cards/{cid}.png -loop 1 -framerate 30 -t {end} -i ../cards/end.png'
    if voice:
        G+=f'[{n}:v]format=yuv420p[p];[A]asplit[A1][A2];[A2]atrim=0:{T:.3f},showwaves=s=900x130:mode=cline:rate=30:colors=white:scale=sqrt:draw=full,format=gray,lut=y=if(gt(val\\,24)\\,255\\,0)[al];color=0xFFD21F:s=900x130:r=30[yy];[yy][al]alphamerge[w];[p][w]overlay=90:1390:shortest=0,trim=0:{T:.3f}[m];'
    else:
        G+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vv];[{n}:v][vv]overlay=0:430,trim=0:{T:.3f}[m];[A]anull[A1];'
    G+=f"[m]ass=../cards/{cid}.ass:fontsdir=fonts,setsar=1,format=yuv420p[m2];[{n+1}:v]setsar=1,format=yuv420p,fade=t=in:d=0.25[e];[m2][e]concat=n=2:v=1:a=0[V]"
    run(f'ffmpeg -v error -y {I} -filter_complex "{G}" -map "[V]" -map "[A1]" -r 30 -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -movflags +faststart ../vid/{cid}.mp4')
    print(cid,round(T+end,1),os.path.getsize(f'../vid/{cid}.mp4')//1000,'KB')
if __name__=='__main__':
    for c in C:
        if len(sys.argv)<2 or c[0][:2] in sys.argv[1:]: build(c[0],c[2])
