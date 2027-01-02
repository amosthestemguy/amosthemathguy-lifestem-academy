import json,subprocess,sys
from make import words,ass,W,SRC,run,ts,chunks
FM={'9x16':(1080,1920,230,1220,1560),'4x5':(1080,1350,0,980,1130)}   # w,h,panel top,panel height,caption y
LONG=[('v','ap',413.35,416.6,1130),('v','ap',418.55,422.42,1130),('c','more',2.1),('v','ap',226.25,231.15,1085),('v','ap',237.45,241.45,1085),
      ('t','L06',94.65,97.9,'y'),('t','L06',100.1,101.6,'k'),('t','L06',102.0,103.65,'y'),('v','ap',400.55,402.6,1110),('v','ap',518.5,520.55,1090),('v','ap',520.6,522.35,1080),('c','exc',2.4),('c','logo',3.4)]
SHORT=[('v','ap',413.35,416.6,1130),('c','more',1.9),('t','L06',94.65,97.9,'y'),('t','L06',100.1,101.6,'k'),('t','L06',102.0,103.65,'y'),('c','exc',1.9),('c','logo',2.6)]
def go(name,S,fm,mstart):
    WW,H,pt,ph,cy=FM[fm];I=G='';t=0;V=[];evs=[];k=0;body=None
    for i,s in enumerate(S):
        if s[0]=='c': d=s[2]
        else:
            d=s[3]-s[2];ws,_=words([(s[1],s[2],s[3],0)],t);V.append((t,d,s))
            big=s[0]=='t';p=f'../work/ad{name}{fm}{i}.ass';ass(p,ws,big,H,H//2-(60 if fm=='9x16' else 20) if big else cy)
            L=open(p).read().split('\n');body=body or L[:L.index('[Events]')+2]
            for l in L:
                if l.startswith('Dialogue'):
                    pt_=l.split(',',3);sec=lambda x:sum(float(v)*m for v,m in zip(x.split(':'),(3600,60,1)))
                    pt_[1]=ts(max(sec(pt_[1]),t));pt_[2]=ts(min(sec(pt_[2]),t+d-.03));l=','.join(pt_)
                    if sec(pt_[2])<=sec(pt_[1]): continue
                    if big: l=l.replace('{\\pos','{\\bord0\\fs178\\pos')
                    if big and s[4]=='y': l=l.replace('&H1FD2FF&','&HFFFFFF&').replace('){\\1c','){\\3c&H1F1F1F&}{\\1c') if False else l.replace('&HFFFFFF&','&H1F1F1F&').replace('&H1FD2FF&','&H1F1F1F&').replace(')}',')\\1c&H1F1F1F&}',1)
                    evs.append(l)
        s2=s
        if s[0]=='v':
            I+=f' -ss {s[2]} -t {d:.3f} -i "{SRC[s[1]]}"'
            cw=min(1080,round(990*1080/ph));ch=round(cw*ph/1080)
            G+=f'[{k}:v]crop={cw}:{ch}:{max(0,min(1920-cw,s[4]-cw//2))}:{1080-ch},scale=1080:{ph}:flags=lanczos,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1,trim=0:{d:.3f},setpts=PTS-STARTPTS[q{i}];'
            k+=1;I+=f' -loop 1 -framerate 30 -t {d:.3f} -i ../cards/ad_{fm}_frame.png';G+=f'[{k}:v][q{i}]overlay=0:{pt},format=yuv420p,setsar=1,trim=0:{d:.3f}[s{i}];'
        else:
            c=s[1] if s[0]=='c' else 'bg_'+s[4]
            I+=f' -loop 1 -framerate 30 -t {d:.3f} -i ../cards/ad_{fm}_{c}.png';G+=f'[{k}:v]setsar=1,format=yuv420p,trim=0:{d:.3f}[s{i}];'
        k+=1;t+=d
    open(f'../work/{name}_{fm}.ass','w').write('\n'.join(body+evs))
    G+=''.join(f'[s{i}]' for i in range(len(S)))+f'concat=n={len(S)}:v=1:a=0,ass=../work/{name}_{fm}.ass:fontsdir=fonts,format=yuv420p[V];'
    mi=k;I+=f' -ss {mstart} -i ../work/music.wav';k+=1
    duck='*'.join(f"(1-0.83*clip(min((t-{a-.2})/0.25,({a+d+.25}-t)/0.35),0,1))" for a,d,_ in V)
    G+=f"[{mi}:a]atrim=0:{t:.3f},asetnsamples=256,volume='{duck}':eval=frame,afade=t=in:d=0.3,afade=t=out:st={t-1.6:.2f}:d=1.6[mu];"
    for j,(a,d,s) in enumerate(V):
        I+=f' -ss {s[2]} -t {d:.3f} -i "{SRC[s[1]]}"'
        G+=f'[{k}:a]highpass=f=85,{"afftdn=nr=8:nf=-45," if s[1]=="ap" else ""}aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={d-.06:.3f}:d=0.06,adelay={round(a*1000)}:all=1[n{j}];';k+=1
    G+='[mu]'+''.join(f'[n{j}]' for j in range(len(V)))+f'amix=inputs={len(V)+1}:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5,aresample=48000[A]'
    run(f'ffmpeg -v error -y {I} -filter_complex "{G}" -map "[V]" -map "[A]" -t {t:.3f} -r 30 -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 192k -movflags +faststart ../vid/{name}_{fm}.mp4');print(name,fm,round(t,1))
if __name__=='__main__':
    fm=sys.argv[1]
    go('LIFE_ad_36s',LONG,fm,1.9); go('LIFE_ad_16s',SHORT,fm,5.9)
