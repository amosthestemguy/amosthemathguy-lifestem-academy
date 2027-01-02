# python3 build.py -> ../Invite_Amos_To_Your_School_{9x16,4x5}.mp4
import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
A='../../';G=A+'nigeria_trip/videos/GEN_Math_Highlights_2026_private.mp4';S=A+'shorts/speaking/';N=A+'nigeria_trip/videos/summit_1_AI_works_in_maths.mp4'
U=A+'longform/clips/UFM-03_four_topics_and_great_teachers.mp4';M=S+'3_more_math.mp4';I=S+'1_isaac_newton.mp4';BK='../../shorts/2026-12-21_awareness/Short_schools_resources_full.mp4'
W,V,F=1080,1230,30
# source, start, seconds, crop x,y,w,h (None w = keep the shape), overlay name, dark
g=lambda x:(x,0,816,929)
D=[(I,1.2,2.0,(0,290,1000,1139),'h1',2),(I,7.2,2.5,(0,290,1000,1139),'h2',2),
(N,9.2,2.1,(60,560,760,866),'p_nef',0),
(G,124.55,1.55,g(140),'p_teach',0),(G,136.42,.95,g(700),'p_teach',0),
(G,14.3,2.0,g(480),'p_gen',0),(U,20,2.0,(640,130,560,638),'p_radio',0),(I,12.5,2.0,(0,290,1000,1139),'p_school',0),
(G,129.95,1.15,g(700),'n1',1),(G,131.2,1.0,g(700),'n2',1),(G,132.28,1.65,g(500),'n3',1),
(G,140.72,2.85,g(950),'you',2),
(I,16.0,1.6,(0,290,1000,1139),'o1',2),(G,137.44,1.02,g(800),'o2',2),(BK,18.0,1.6,(0,330,1000,1139),'o3',2),
(G,27.68,.8,g(480),'c0',3),(G,134.02,2.25,g(480),'c1',3),(G,126.2,1.0,g(480),'c1',3),
(M,0,10.7,(16,274,1048,1194),'q',0),
('end',0,5.0,None,'',0)]
# exact words Amos says; seconds inside the clip
Q=[(0,2.7,'But imagine math classes<br>like that <b>every day</b>,'),(2.7,4.0,'guess what’s<br>gonna happen?'),(4.0,5.4,'Parents are gonna start<br>begging their kids,'),(5.4,6.35,'“Please come home.”'),(6.35,8.85,'“No, I wanna do<br><b>more math!</b>”'),(8.85,10.7,'And <b>you can</b><br>get to that point.')]
run=lambda c:subprocess.run(c,shell=True,check=True)
fr=lambda s:round(s*F)
tot=sum(fr(d[2]) for d in D)/F;st=[sum(fr(d[2]) for d in D[:i])/F for i in range(len(D))];qi=[i for i,d in enumerate(D) if d[4]=='q'][0];qs=st[qi]
json.dump([q[2] for q in Q],open('work/q.json','w'));run('node cards.js')
def shot(i):
    s,t,d,box,o,dark=D[i];n=fr(d);out=f'work/s_{i:02d}.mp4'
    if s=='end': run(f'ffmpeg -v error -y -loop 1 -framerate {F} -t {d} -i work/end.png -vf "scale=w=\'{W}*(1+0.08*max(0,1-t/0.35)^3)\':h=-2:eval=frame,crop={W}:{V},fade=in:0:5:color=0x0B1F6B,format=yuv420p" -frames:v {n} -r {F} -c:v libx264 -preset fast -crf 16 -threads 2 {out}');return
    x,y,w,h=box;grade={0:'eq=contrast=1.05:saturation=1.08',1:'eq=brightness=-0.20:contrast=0.72:saturation=0.75',2:'eq=contrast=1.04:saturation=1.05',3:'eq=contrast=1.0'}[dark]
    z=f"scale=w='{W}*(1+0.04*t/{d}+0.05*max(0,1-t/0.25)^3)':h='{V}*(1+0.04*t/{d}+0.05*max(0,1-t/0.25)^3)':eval=frame,crop={W}:{V}" if o!='q' else 'null'
    f=f"[0:v]fps={F},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale={W}:{V}:flags=lanczos,unsharp=5:5:0.4,{grade},{z},setsar=1[b]"
    inp=f'-ss {t} -t {d+.3} -i {s}'
    if o=='q':
        last='b'
        for k,(a,b,_) in enumerate(Q):
            inp+=f' -loop 1 -framerate {F} -t {d} -i work/q{k}.png';f+=f";[{last}][{k+1}]overlay=0:'if(lt(t-{a},0.18),26*(1-(t-{a})/0.18)^3,0)':enable='gte(t,{a})*lt(t,{b})'[l{k}]";last=f'l{k}'
        f+=f';[{last}]format=yuv420p[v]'
    else:
        new=i==0 or D[i-1][4]!=o
        inp+=f' -loop 1 -framerate {F} -t {d} -i work/{o}.png'
        f+=f";[1]format=rgba{',fade=in:0:5:alpha=1' if new else ''}[t];[b][t]overlay=0:"+("'if(lt(t,0.25),46*(1-t/0.25)^3,0)'" if new else '0')+',format=yuv420p[v]'
    run(f'ffmpeg -v error -y {inp} -filter_complex "{f}" -map "[v]" -frames:v {n} -r {F} -c:v libx264 -preset fast -crf 16 -threads 2 {out}')
with ThreadPoolExecutor(3) as ex:list(ex.map(shot,range(len(D))))
run(f'python3 music.py {st[2]} {qs} {qs+10.7} {tot}')
duck=f"1-0.88*clip(min((t-{qs-.3})/0.3,({qs+10.7}-t)/0.3),0,1)"
run(f'''ffmpeg -v error -y -i work/music.wav -t 10.7 -i {M} -filter_complex "[0:a]asetnsamples=256,volume='{duck}':eval=frame[m];[1:a]aresample=48000,highpass=f=90,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.04,afade=t=out:st=10.55:d=0.15,adelay={round(qs*1000)}:all=1,aformat=channel_layouts=stereo[a];[m][a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5[o]" -map "[o]" -t {tot} -ar 48000 work/mix.wav''')
open('work/l.txt','w').write(''.join(f"file 's_{i:02d}.mp4'\n" for i in range(len(D))))
def out(a):
    nm,H,y=a
    run(f'ffmpeg -v error -y -f concat -i work/l.txt -loop 1 -framerate {F} -i work/frame_{nm}.png -i work/mix.wav -filter_complex "[0:v]pad={W}:{H}:0:{y}:0x0B1F6B[b];[b][1]overlay=0:0:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf 19 -threads 2 -c:a aac -b:a 192k -t {tot} -movflags +faststart ../Invite_Amos_To_Your_School_{nm}.mp4')
with ThreadPoolExecutor(2) as ex:list(ex.map(out,[('9x16',1920,300),('4x5',1350,120)]))
print('seconds',tot,'voice at',qs)
