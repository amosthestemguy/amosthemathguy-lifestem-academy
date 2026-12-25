# python3 build.py [meet can ...]  (only shots with those words) -> ../Meet_AmosTheMathGuy_{9x16,4x5}.mp4
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('shots.json'));S=D['src'];only=[a for a in sys.argv[1:]];FPS=30
run=lambda c:subprocess.run(c,shell=True,check=True)
run(f"ffmpeg -v error -y -ss 14.6 -i {S['gen']} -frames:v 1 -vf 'crop=520:520:700:20' work/hero.jpg");run('node cards.js')
def crop(box,fx,w,h):
    x0,y0,x1,y1=box;bw,bh=x1-x0,y1-y0;r=w/h
    ch=min(bh,bw/r);cw=ch*r;cx=x0+fx*bw-cw/2;cx=max(x0,min(x1-cw,cx))
    return f'crop={int(cw)//2*2}:{int(ch)//2*2}:{int(cx)}:{int(y0+(bh-ch)*.35)}'
def shot(a):
    n,W,H,V,i,(s,t,d,box,fx,tx)=a;o=f'work/{n}_{i:02d}.mp4';nf=round(d*FPS);last=D['shots'][i-1][5] if i else None;new=tx!=last
    if s=='end': inp=f'-loop 1 -framerate {FPS} -t {d} -i work/{n}_end.png';f=f"[0]scale=w='{W}*(1+0.12*max(0,1-t/0.3)^3)':h=-2:eval=frame,crop={W}:{H},fade=in:0:3:color=white,format=yuv420p[v]"
    else:
        card=s.startswith('eq')
        inp=(f'-loop 1 -framerate {FPS} -t {d} -i work/{n}_{s}.png' if card else f'-ss {t} -t {d+.2} -i {S[s]}')
        if s=='fac':box=[0,60,1920,1020]
        pre='' if card else (f'scale={W}:{V}:force_original_aspect_ratio=decrease,pad={W}:{V}:(ow-iw)/2:(oh-ih)/2:0x0B1F6B,' if s=='fac' else crop(box,fx,W,V)+f',scale={W}:{V}:flags=lanczos,unsharp=5:5:0.5,'+('eq=brightness=0.05:contrast=1.08:saturation=1.12,' if s in('pri','mul','ord') else ''))
        z=f"scale=w='{W}*(1.0+0.035*t/{d}+0.10*max(0,1-t/0.25)^3)':h='{V}*(1.0+0.035*t/{d}+0.10*max(0,1-t/0.25)^3)':eval=frame,crop={W}:{V},"
        inp+=f' -loop 1 -framerate {FPS} -t {d} -i work/{n}_t_{tx}.png'
        slide=f"y='if(lt(t,0.25),70*(1-t/0.25)^3,0)'" if new else 'y=0'
        f=f"[0]fps={FPS},setpts=PTS-STARTPTS,{pre}{z}setsar=1,fade=in:0:2:color=white,pad={W}:{H}:0:0:0x0B1F6B,drawbox=0:{V}:{W}:8:0xF5B014:fill[b];[1]format=rgba{',fade=in:0:5:alpha=1' if new else ''}[t];[b][t]overlay=0:{slide}:shortest=0,format=yuv420p[v]"
    run(f'ffmpeg -v error -y {inp} -filter_complex "{f}" -map "[v]" -frames:v {nf} -r {FPS} -c:v libx264 -preset fast -crf 17 -threads 2 {o}')
    return o
F=[('v',1080,1920,1250,'9x16'),('f',1080,1350,950,'4x5')];tot=sum(x[2] for x in D['shots'])
jobs=[(n,W,H,V,i,x) for n,W,H,V,_ in F for i,x in enumerate(D['shots']) if not only or x[5] in only]
with ThreadPoolExecutor(3) as ex:list(ex.map(shot,jobs))
# Amos's own voice, and the music dips while he speaks
st=0;V=[]
for s,t,d,*r in D['shots']:
    if s=='sch' and t>40:V.append((st,t,50.2-t,s))
    if s=='nxt':V.append((st,t,4.68-t,s))
    if s=='sch' and t<40:V.append((st,t,22.7-t,s))
    st+=d
q=' '.join(f'-ss {a[1]} -t {a[2]} -i {S[a[3]]}' for a in V)
g=''.join(f"[{i+1}:a]aresample=48000,highpass=f=90,deesser=i=0.5:m=0.6:f=0.5,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.05,afade=t=out:st={a[2]-.12}:d=0.12,adelay={round(a[0]*1000)}:all=1,aformat=channel_layouts=stereo[a{i}];" for i,a in enumerate(V))
duck='*'.join(f"(1-0.75*clip(min((t-{a[0]-.25})/0.25,({a[0]+a[2]+.35}-t)/0.35),0,1))" for a in V)   # smooth dip, no jumps
run(f'ffmpeg -v error -y -i work/music.wav {q} -filter_complex "[0:a]asetnsamples=256,volume=\'{duck}\':eval=frame[m];{g}[m]'+''.join(f'[a{i}]' for i in range(len(V)))+f'amix=inputs={len(V)+1}:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5[a]" -map "[a]" -t {tot} -ar 48000 work/mix.wav')
for n,*_,nm in F:
    open(f'work/{n}.txt','w').write(''.join(f"file '{n}_{i:02d}.mp4'\n" for i in range(len(D['shots']))))
    run(f'ffmpeg -v error -y -f concat -i work/{n}.txt -i work/mix.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest ../Meet_AmosTheMathGuy_{nm}.mp4')
print(tot)
