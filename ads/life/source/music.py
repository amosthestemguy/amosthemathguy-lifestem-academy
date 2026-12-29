# Beethoven, "Ode to Joy" (1824, public domain), own arrangement. Slow piano opening, lifts at bar 5 (10 s), 96 bpm.
import subprocess
from mido import MidiFile,MidiTrack,Message,MetaMessage
T=480;N={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])};p=lambda s:N[s[:-1]]+12*(int(s[-1])+1);ev=[]
def note(ch,n,t,d,v): ev.append((t,1,ch,n,v));ev.append((t+d*.97,0,ch,n,0))
A1=[('F#4',1),('F#4',1),('G4',1),('A4',1),('A4',1),('G4',1),('F#4',1),('E4',1),('D4',1),('D4',1),('E4',1),('F#4',1),('F#4',1.5),('E4',.5),('E4',2)]
A2=A1[:12]+[('E4',1.5),('D4',.5),('D4',2)]
B=[('E4',1),('E4',1),('F#4',1),('D4',1),('E4',1),('F#4',.5),('G4',.5),('F#4',1),('D4',1),('E4',1),('F#4',.5),('G4',.5),('F#4',1),('E4',1),('D4',1),('E4',1),('A3',2)]
CH={'A1':['D','A','D','A'],'A2':['D','A','D','AD'],'B':['A','D','B','A']}
V={'D':['D3','A3','D4','F#4'],'A':['A2','E3','A3','C#4'],'B':['B2','F#3','B3','D4'],'G':['G2','D3','G3','B3']}
def sec(mel,ch,t0,lev):
    t=t0
    for n,d in mel:
        note(0,p(n)+12,t,d,[62,80,92][lev])
        if lev: note(1,p(n)+12,t,d,[0,74,96][lev])
        if lev==2: note(2,p(n)+24,t,d,70);note(3,p(n),t,d,84)
        t+=d
    for b,c in enumerate(ch):
        for h in range(2):
            v=V[c[h] if len(c)>1 else c];bt=t0+b*4+h*2
            note(4,p(v[0])-(12 if lev==2 and p(v[0])>40 else 0),bt,2,60+12*lev)
            for k in range(4): note(5,p(v[k%4]),bt+k*.5,.5,50+8*lev)
            if lev:
                for x in v[1:]: note(6,p(x),bt,2,56+12*lev)
        if lev==2:
            for k in range(4): note(9,36 if k%2==0 else 38,t0+b*4+k,.1,78 if k%2==0 else 62)
            for k in range(8): note(9,42,t0+b*4+k*.5,.05,40)
            if b==0: note(9,49,t0,1,80)
sec(A1,CH['A1'],0,0)
for k in range(8): note(9,47,14+k*.25,.1,40+7*k)
sec(A2,CH['A2'],16,1);sec(B,CH['B'],32,2);sec(A2,CH['A2'],48,2)
for n in 'D2 D3 A3 D4 F#4 A4 D5 F#5'.split(): note(1,p(n),64,6,84);note(0,p(n),64,6,80)
note(9,49,64,4,84)
m=MidiFile(ticks_per_beat=T);tr=MidiTrack();m.tracks.append(tr);tr.append(MetaMessage('set_tempo',tempo=int(60e6/105)))
for ch,g,pan,vol in((0,0,64,100),(1,48,54,84),(2,73,80,60),(3,60,44,72),(4,43,64,92),(5,0,74,66),(6,48,84,70)):
    tr+=[Message('program_change',channel=ch,program=g),Message('control_change',channel=ch,control=10,value=pan),Message('control_change',channel=ch,control=7,value=vol),Message('control_change',channel=ch,control=91,value=60)]
last=0
for t,on,ch,n,v in sorted(ev):
    k=round(t*T);tr.append(Message('note_on',channel=ch,note=n,velocity=v if on else 0,time=k-last));last=k
m.save('../work/m.mid')
subprocess.run('fluidsynth -ni -g 0.6 -r 48000 -F ../work/m0.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 ../work/m.mid >/dev/null 2>&1 && ffmpeg -v error -y -i ../work/m0.wav -af "acompressor=threshold=-18dB:ratio=3,loudnorm=I=-16:TP=-1.5" -ar 48000 ../work/music.wav',shell=True,check=True)
