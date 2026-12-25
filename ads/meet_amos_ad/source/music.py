# Pachelbel, Canon in D (about 1680, public domain), arranged with a drum beat. 120 bpm, 40 s. -> work/music.wav
import mido,subprocess
from mido import MidiFile,MidiTrack,Message,MetaMessage
T=480;N={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
p=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
ev=[]
def note(ch,n,t,d,v): ev.append((t,1,ch,n,v));ev.append((t+d*.96,0,ch,n,0))
CH=['D3 F#3 A3 D4','A2 E3 A3 C#4','B2 F#3 B3 D4','F#2 C#3 A3 C#4','G2 D3 G3 B3','D2 F#3 A3 D4','G2 D3 G3 B3','A2 E3 A3 C#4']
M1=['F#5','E5','D5','C#5','B4','A4','B4','C#5'];M2=['D5','C#5','B4','A4','G4','F#4','G4','A4']
V=['A5. F#5 G5 A5. F#5 G5','A5 A4 B4 C#5 D5 E5 F#5 G5','F#5. D5 E5 F#5. F#4 G4','A4 B4 A4 G4 A4 F#4 G4 A4','G4. B4 A4 G4. F#4 E4','F#4 E4 D4 E4 F#4 G4 A4 B4','G4. B4 A4 B4. C#5 D5','A4 B4 C#5 D5 E5 F#5 G5 A5']
END=38
for b in range(END):
    ch=b-30 if b>=36 else b%8;c=CH[ch].split();cyc=min(b//8,4)   # last two bars go G, A, then home to D
    note(0,p(c[0]),b,1,70);note(0,p(c[0])-12 if p(c[0])>40 else p(c[0]),b,1,60)
    for n in c[1:]: note(1,p(n),b,1,62 if cyc==0 else 74)
    for i in range(4 if b>=2 else 2): note(2,p((c[1:]+[c[2]])[i%4])+12,b+i/(4 if b>=2 else 2),.22,66)     # plucked strings
    if cyc>=1 or b>=2:
        note(3,p(M1[ch]),b,1,70 if cyc!=1 else 86)
        if cyc>=1: note(3,p(M2[ch]),b,1,64)
    if cyc>=2:
        t=b
        for n in V[ch].split():
            d=.25 if n[-1]=='.' else .125;note(4,p(n.strip('.')),t,d,100);note(5,p(n.strip('.'))+0,t,d,60);t+=d
    if b>=2:                                                                                                    # drums
        for k in(0,.5): note(9,36,b+k,.1,104)
        note(9,39 if cyc else 37,b+.5,.1,72);note(9,38,b+.5,.1,84 if cyc else 60)
        for k in range(4 if cyc else 2): note(9,42,b+k/(4 if cyc else 2)+(.25 if not cyc else 0),.05,58 if k%2 else 44)
        if b%8==0 or b==2: note(9,49,b,1,88)
    if ch==7 and b>7:
        for k in range(8): note(9,38,b+k/8,.05,50+6*k)
for n in 'D2 D3 A3 D4 F#4 A4 D5 F#5 A5 D6'.split(): note(1 if p(n)<74 else 4,p(n),END,2.0,96)
note(9,49,END,2,100);note(9,36,END,.2,110);note(9,57,END,2,90)
m=MidiFile(ticks_per_beat=T);tr=MidiTrack();m.tracks.append(tr);tr.append(MetaMessage('set_tempo',tempo=500000))
for ch,g,pan,vol in((0,43,64,96),(1,48,50,88),(2,45,84,84),(3,48,76,92),(4,40,56,104),(5,46,72,80)):
    tr+= [Message('program_change',channel=ch,program=g),Message('control_change',channel=ch,control=10,value=pan),Message('control_change',channel=ch,control=7,value=vol),Message('control_change',channel=ch,control=91,value=55)]
last=0
for t,on,ch,n,v in sorted(ev):
    k=round(t*2*T);tr.append(Message('note_on',channel=ch,note=n,velocity=v if on else 0,time=k-last));last=k
m.save('work/m.mid')
subprocess.run('fluidsynth -ni -g 0.6 -r 48000 -F work/m0.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 work/m.mid >/dev/null && ffmpeg -v error -y -i work/m0.wav -t 40.5 -af "acompressor=threshold=-18dB:ratio=3,afade=t=out:st=38.8:d=1.7,loudnorm=I=-15:TP=-1.5" -ar 48000 work/music.wav',shell=True,check=True)
