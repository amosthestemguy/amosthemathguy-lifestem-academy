# Pachelbel, Canon in D (about 1680, public domain), our own arrangement -> assets/intro.wav (6 s) and outro.wav (15 s). Needs mido, fluidsynth, FluidR3 (MIT licence).
import subprocess,mido,tempfile,os
from mido import MidiFile,MidiTrack,Message,MetaMessage
N={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])};p=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
CH=['D3 F#3 A3 D4','A2 E3 A3 C#4','B2 F#3 B3 D4','F#2 C#3 A3 C#4','G2 D3 G3 B3','D2 F#3 A3 D4','G2 D3 G3 B3','A2 E3 A3 C#4'];M=['F#5','E5','D5','C#5','B4','A4','B4','C#5']
def make(name,step,total,bright):
    ev=[]
    def note(c,n,t,d,v):ev.extend([(t,1,c,n,v),(t+d,0,c,n,0)])
    for b in range(8):
        c=[p(x) for x in CH[b].split()];t=b*step
        note(0,c[0],t,step,64)
        for n in c[1:]:note(1,n,t,step,60)
        for i,n in enumerate((c[1:]+[c[2]])):note(2,n+12,t+i*step/4,step/2,74 if bright else 58)
        note(3,p(M[b]),t,step*.98,84 if bright else 66)
    t=8*step
    for i,n in enumerate('D2 D3 A3 D4 F#4 A4 D5 F#5'.split()):note([0,0,1,1,2,2,3,2][i],p(n),t+i*.03,total-t,80)
    m=MidiFile(ticks_per_beat=480);tr=MidiTrack();m.tracks.append(tr);tr.append(MetaMessage('set_tempo',tempo=1000000))
    for c,g in((0,43),(1,48),(2,46),(3,40 if bright else 48)):tr+=[Message('program_change',channel=c,program=g),Message('control_change',channel=c,control=91,value=60)]
    last=0
    for t,on,c,n,v in sorted(ev):k=round(t*480);tr.append(Message('note_on',channel=c,note=n,velocity=v if on else 0,time=k-last));last=k
    with tempfile.TemporaryDirectory() as W:
        m.save(W+'/m.mid');h=os.path.dirname(os.path.abspath(__file__))
        subprocess.run(f'fluidsynth -ni -g 0.6 -r 48000 -F {W}/m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 {W}/m.mid >/dev/null && ffmpeg -v error -y -i {W}/m.wav -t {total} -ac 1 -af "loudnorm=I=-20:TP=-3,aresample=48000,afade=t=out:st={total-1.4}:d=1.4,apad=whole_dur={total}" -ar 48000 {h}/{name}.wav',shell=True,check=True)
make('intro',.5,6,True);make('outro',1.5,15,False)
