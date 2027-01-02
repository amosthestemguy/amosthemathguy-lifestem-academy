# original tune in G (I V vi IV), 120 bpm: light opening, full beat, quiet under the voice, final chord on the end card
import mido,subprocess,sys
from mido import MidiFile,MidiTrack,Message,MetaMessage
B,Q0,Q1,E=map(float,sys.argv[1:5]) # beat starts, voice starts, voice ends, total
T=480;N={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
p=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
ev=[]
def note(ch,n,t,d,v):
    if t<Q1-.02 or v>=95: ev.append((t,1,ch,n,v));ev.append((t+d*.95,0,ch,n,0))
C=[('G2','G3 B3 D4'),('D2','F#3 A3 D4'),('E2','G3 B3 E4'),('C2','G3 C4 E4')]
R=['D5 . B4 D5 E5 . D5 B4','A4 . D5 A4 F#5 . E5 D5','E5 . B4 E5 G5 . F#5 E5','E5 D5 C5 E5 D5 . G4 A4']
t=0;i=0
while t<Q1:
    b,c=C[i%4];n=[p(x) for x in c.split()];full=t>=B-.6 and t<Q0-.1;quiet=t>=Q0-.1
    for x in n: note(1,x,t,2,44 if quiet else 58)
    for k in range(4): # piano pulses
        for x in n: note(0,x+(12 if full else 0),t+k*.5,.45,(48 if quiet else 76 if full else 58)-6*(k%2))
    note(2,p(b)+12,t,.9,84 if full else 60);note(2,p(b)+12,t+1,.45,74 if full else 50)
    if full:
        note(2,p(b)+24,t+1.5,.4,70)
        for k,m in enumerate(R[i%4].split()):
            if m!='.': note(3,p(m),t+k*.25,.25,84)
        for k in range(4): note(9,36,t+k*.5,.1,102 if k%2==0 else 84)
        for k in(1,3): note(9,39,t+k*.5,.1,74);note(9,38,t+k*.5,.1,80)
        for k in range(8): note(9,42 if k%2==0 else 46,t+k*.25,.08,40 if k%2==0 else 50)
    elif not quiet:
        for k in range(8): note(9,42,t+k*.25,.05,30+4*k)
    t+=2;i+=1
for k in range(6): note(9,38,B-.75+k*.125,.05,95+4*k)
note(9,49,B,1,100);note(9,49,Q1,2,104);note(9,36,Q1,.2,115)
for x in 'G2 D3 G3 B3 D4 G4 B4 D5 G5'.split(): note(0,p(x),Q1,3,96);note(1,p(x),Q1,3.5,95)
m=MidiFile(ticks_per_beat=T);tr=MidiTrack();m.tracks.append(tr);tr.append(MetaMessage('set_tempo',tempo=500000))
for ch,g,pan,vol in((0,0,60,92),(1,48,70,84),(2,33,64,100),(3,11,84,78)):
    tr+=[Message('program_change',channel=ch,program=g),Message('control_change',channel=ch,control=10,value=pan),Message('control_change',channel=ch,control=7,value=vol),Message('control_change',channel=ch,control=91,value=50)]
last=0
for t,on,ch,n,v in sorted(ev):
    k=max(last,round(t*2*T));tr.append(Message('note_on',channel=ch,note=n,velocity=v if on else 0,time=k-last));last=k
m.save('work/m.mid')
subprocess.run(f'fluidsynth -ni -g 0.6 -r 48000 -F work/m0.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 work/m.mid >/dev/null && ffmpeg -v error -y -i work/m0.wav -af "acompressor=threshold=-18dB:ratio=3,apad,atrim=0:{E},afade=t=out:st={E-1.6}:d=1.6,loudnorm=I=-16:TP=-1.5" -ar 48000 work/music.wav',shell=True,check=True)
