# Turns a lesson.json into: video (mp4), captions (srt), thumbnail (png), editable PowerPoint (pptx, script in the notes).
# Usage: VOICE=/path/en_US-joe-medium.onnx python build.py 001-factoring-quadratics
# Own voice: AUDIO=/path/recording.m4a python build.py 001-factoring-quadratics lesson-amos.json
#   each item then has "clip":[start,end] in seconds of the recording ("room" is a silent stretch used for pauses). Cut only in quiet gaps.
#   "pre" on a slide is spoken before its first item appears. Output files end in the part after "lesson" (-amos).
#   Write \\$ for a dollar sign ($ alone switches maths on and off).
#   "col":1 on a grid slide stacks sums: each cell gives "r" (row), "c" (column), "w" (columns it spans), "z" (font size of a note beside the sum).
#   layout "grid": each item has "cells" (text, or {t,s}); slide has "cols", optional "rows" (fill down first) and "fs" (font size).
#   Camera moments: VIDEO=/path/video.mp4 plus "cam":{"offset":[o,d],"shots":[[start,end,"caption"],...]} in the json. Times are seconds of the
#   recording; video time = t-(o+d*t). The picture switches to the camera for that stretch; the sound stays the recording's.
# Needs piper-tts, playwright's node package, ffmpeg, python-pptx. Voice "joe" is CC0, so it may be used on YouTube.
# "say" is what the voice reads ("eigh" makes it say the letter a). "t" is what the slide shows.
# Then run wrap.py with the same two arguments to add the intro and outro (needs "wrap" in the json).
import sys,os,json,re,html,subprocess,wave,tempfile
from pathlib import Path
H=Path(__file__).resolve().parent;D=H/sys.argv[1];F=sys.argv[2] if len(sys.argv)>2 else 'lesson.json';SUF=F[6:-5];J=json.load(open(D/F));W=Path(os.environ.get('WORK') or tempfile.mkdtemp());W.mkdir(exist_ok=True)
COL=dict(a='#FF9E5E',b='#7CC4FF',c='#7BE0A8',g='#F5B70A')
def runs(s):
    out=[];math=False;col=[];i=0;buf=''
    def flush(sup=False):
        nonlocal buf
        if buf:out.append((buf,math,col[-1] if col else None,sup));buf=''
    while i<len(s):
        if s[i:i+2]=='\\$':buf+='$';i+=2;continue
        m=re.match(r'\{([abcg]):',s[i:])
        if m:flush();col.append(m[1]);i+=3;continue
        ch=s[i]
        if ch=='}' and col:flush();col.pop()
        elif ch=='$':flush();math=not math
        elif ch=='^':flush();buf=s[i+1];flush(True);i+=1
        else:buf+=ch
        i+=1
    flush();return out
def hx(s):
    o=''
    for t,m,c,sup in runs(s):
        e=html.escape(t).replace('  ','&nbsp; ')
        if m:e=re.sub(r'(?<!&)(?<!&#)\b[a-z]\b|(?<=\d)x|[a-z]+(?=\b)(?!;)',lambda k:f'<i>{k[0]}</i>',e) if '&' not in e else re.sub(r'(?<![&a-z])([a-z])(?![a-z;])',r'<i>\1</i>',e)
        if sup:e=f'<sup>{e}</sup>'
        o+=f'<span class="{"m " if m else ""}{c or ""}">{e}</span>'
    return o
CSS=f'''@font-face{{font-family:A;src:url(file://{H}/assets/archivo-latin-wght-normal.woff2);font-weight:100 900}}@font-face{{font-family:M;src:url(file://{H}/assets/stix-two-text-latin-500-normal.woff2)}}@font-face{{font-family:M;font-style:italic;src:url(file://{H}/assets/stix-two-text-latin-500-italic.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{width:1920px;height:1080px;background:#0B2470;color:#fff;font:600 54px/1.3 A;overflow:hidden;position:relative}}
.m{{font-family:M;font-weight:500;font-size:1.12em}}sup{{font-size:.62em;line-height:0;vertical-align:.62em;margin-left:.08em}}{''.join(f'.{k}{{color:{v}}}' for k,v in COL.items())}
h1{{position:absolute;left:120px;top:84px;font-size:76px;line-height:1.1;font-weight:800}}.brand{{position:absolute;left:120px;bottom:52px;font-size:30px;color:#dbe3ff}}.bar{{position:absolute;left:0;bottom:0;height:12px;background:#F5B70A}}
main{{position:absolute;left:120px;right:120px;top:220px;bottom:130px;display:flex;flex-direction:column;justify-content:center;gap:44px}}.top{{position:absolute;right:120px;top:90px;font-size:60px}}
.huge{{font-size:190px;line-height:1.2}}.big{{font-size:112px}}.mid{{font-size:76px}}.step{{font-size:72px}}.note{{font-size:46px;color:#dbe3ff}}
main.cards{{flex-direction:row;align-items:center;gap:60px}}.card{{flex:1;background:#16317f;border-radius:20px;padding:56px;height:520px;display:flex;flex-direction:column;justify-content:center;gap:28px}}.card h2{{font-size:46px;color:#dbe3ff;font-weight:600}}.card .v{{font-size:140px;line-height:1.15;white-space:nowrap}}.card p{{font-size:42px;color:#dbe3ff;font-weight:500}}.card .v.long{{font-size:92px}}
main.grid{{display:grid;align-content:center;gap:26px 56px}}.cell p{{font-size:.62em;color:#dbe3ff;font-weight:500}}
.title h1{{position:static;font-size:132px}}.title main{{top:120px}}.off{{visibility:hidden}}'''
def place(x):
    if 'r' not in x:return ''
    return f' style="grid-row:{x["r"]};grid-column:{x["c"]}'+(f'/span {x["w"]}' if 'w' in x else '')+(f';font-size:{x["z"]}px;padding-left:70px;justify-self:start' if 'z' in x else f';justify-self:{x.get("j","center")};padding-left:{x.get("p",0)}px')+(';line-height:.35' if x['t'][0]=='—' else ';line-height:1.15')+'"'
def page(s,n):
    items=''
    for i,it in enumerate(s['items']):
        if s.get('layout')=='cards':
            long=len(re.sub(r'[{}$^]|[abcg]:','',it['t']))>12
            items+=f'<div class="card it" data-i="{i}"><h2 data-t="h">{html.escape(it["h"])}</h2><div class="v{" long" if long else ""}" data-t="t">{hx(it["t"])}</div>{"<p data-t=s>"+html.escape(it["s"])+"</p>" if it.get("s") else ""}</div>'
        elif s.get('layout')=='grid':
            for c,x in enumerate(it['cells']):
                x=x if isinstance(x,dict) else {'t':x};items+=f'<div class="it cell" data-i="{i}"{place(x)}><div data-t="c{c}">{hx(x["t"])}</div>'+(f'<p data-t="n{c}">{hx(x["s"])}</p>' if x.get('s') else '')+'</div>'
        else:items+=f'<div class="it {it.get("k","mid")}" data-i="{i}" data-t="t">{hx(it["t"])}</div>'
    gs=''
    if s.get('layout')=='grid':gs=f' style="grid-template-columns:repeat({s["cols"]},auto);font-size:{s.get("fs",60)}px'+(';justify-content:start;gap:6px 34px' if s.get('col') else '')+(f';grid-template-rows:repeat({s["rows"]},auto);grid-auto-flow:column;gap:14px 40px' if s.get('rows') else '')+'"'
    lay=s.get('layout','');h=f'<h1 data-t="title">{html.escape(s["title"])}</h1>'
    return f'<body class="{lay if lay=="title" else ""}">{h if lay!="title" else ""}{"<div class=top data-t=top>"+hx(s["top"])+"</div>" if s.get("top") else ""}<main class="{lay}"{gs}>{h if lay=="title" else ""}{items}</main><div class="brand" data-t="brand">Counting to Calculus</div><div class="bar" style="width:{100*n/len(J["slides"])}%"></div></body>'
th=J['thumb'];thumb=f'<body><div style="padding:110px 120px"><div style="font-size:120px;font-weight:900;color:#F5B70A;line-height:1">{th[0]}</div><div style="font-size:300px;line-height:1.35;white-space:nowrap;margin-top:60px">{hx(th[1])}</div><div style="font-size:104px;font-weight:800;margin-top:50px">{th[2]}</div></div></body>'
json.dump(dict(css=CSS,pages=[page(s,n+1) for n,s in enumerate(J['slides'])],counts=[len(s['items']) for s in J['slides']],thumb=thumb,out=str(W),thumbOut=str(D/'thumbnail.png')),open(W/'p.json','w'))
(W/'r.js').write_text('''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const P=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch(),geo=[];
const p=await b.newPage({viewport:{width:1920,height:1080}});fs.writeFileSync(P.out+'/x.html','x');await p.goto('file://'+P.out+'/x.html');
for(let n=0;n<P.pages.length;n++){await p.setContent('<style>'+P.css+'</style>'+P.pages[n]);await p.evaluate(()=>document.fonts.ready);
const g=await p.evaluate(()=>({t:[...document.querySelectorAll('[data-t]')].map(e=>{const r=e.getBoundingClientRect(),it=e.closest('.it');return{f:e.dataset.t,i:it?+it.dataset.i:-1,x:r.x,y:r.y,w:r.width,h:r.height,sw:e.scrollWidth,z:parseFloat(getComputedStyle(e).fontSize)}}),c:[...document.querySelectorAll('.card')].map(e=>{const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height]}),bad:[...document.querySelectorAll('.it,[data-t]')].filter(e=>{const r=e.getBoundingClientRect(),M=e.closest('.card')?.getBoundingClientRect();return r.bottom>1010&&e.dataset.t!=='brand'||r.right>1801||(M&&e.dataset.t&&e.scrollWidth>e.clientWidth+1)}).map(e=>e.textContent)}));
if(g.bad.length)throw Error('slide '+(n+1)+' does not fit: '+g.bad);geo.push(g);
for(let k=0;k<=P.counts[n];k++){await p.evaluate(k=>document.querySelectorAll('.it').forEach(e=>e.classList.toggle('off',+e.dataset.i>=k)),k);await p.screenshot({path:`${P.out}/s${n}_${k}.png`})}}
await p.setContent('<style>'+P.css+'</style>'+P.thumb);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:P.out+'/thumb.png'});fs.writeFileSync(P.out+'/geo.json',JSON.stringify(geo));await b.close()})().catch(e=>{console.error(e.message);process.exit(1)})''')
subprocess.run(['node',str(W/'r.js'),str(W/'p.json')],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(W/'thumb.png'),'-vf','scale=1280:720:flags=lanczos',str(D/'thumbnail.png')],check=True)
# ---- narration ----
steps=[(n,k,it,k==len(s['items'])) for n,s in enumerate(J['slides']) for k,it in enumerate([s.get('pre')]+s['items']) if it]
pcm=bytearray();where=[];cues=[];con='';OWN=os.environ.get('AUDIO') if any('clip' in x[2] for x in steps) else None
if OWN:
    import array
    sr=48000;subprocess.run(['ffmpeg','-y','-v','error','-i',OWN,'-af','highpass=f=75,afftdn=nr=10:nf=-50','-ac','1','-ar','48000','-f','s16le',str(W/'own.pcm')],check=True)
    src=array.array('h',(W/'own.pcm').read_bytes());room=src[int(J.get('room',[61.9,62.6])[0]*sr):int(J.get('room',[61.9,62.6])[1]*sr)];loop=room+room[::-1]
    def sil(t):n=int(sr*t);return (loop*(n//len(loop)+1))[:n].tobytes()
    clips=[x[2].get('clip') for x in steps]
    def cut(j):
        a,b=clips[j];x=src[int(a*sr):int(b*sr)];m=int(.012*sr)
        if j==0 or clips[j-1] is None or clips[j-1][1]!=a or steps[j-1][2].get('wait'):
            for i in range(m):x[i]=x[i]*i//m
        if j+1==len(clips) or clips[j+1] is None or clips[j+1][0]!=b or steps[j][2].get('wait'):
            for i in range(m):x[-1-i]=x[-1-i]*i//m
        return x.tobytes()
else:
    from piper import PiperVoice,SynthesisConfig
    V=PiperVoice.load(os.environ['VOICE']);sr=V.config.sample_rate;cfg=SynthesisConfig(length_scale=1.12,noise_scale=.5,noise_w_scale=.333);sil=lambda s:bytes(2*int(sr*s))
for j,(n,k,it,last) in enumerate(steps):
    st=len(pcm)/2/sr
    if not OWN:pcm+=sil(.35 if k<2 else .1)
    a=len(pcm)/2/sr
    if OWN and it.get('clip'):where.append((*it['clip'],a));pcm+=cut(j)
    elif not OWN and it['say']:
        for ch in V.synthesize(it['say'],cfg):pcm+=ch.audio_int16_bytes+sil(.12)
    if it['say']:cues.append((a,len(pcm)/2/sr,it['say'].replace('eigh','a')))
    pcm+=sil(it.get('wait',0)+(0 if OWN else .7 if last else .45));con+=f"file 's{n}_{k}.png'\nduration {len(pcm)/2/sr-st:.4f}\n"
con+=f"file 's{n}_{k}.png'\n";(W/'c.txt').write_text(con)
with wave.open(str(W/'v.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(bytes(pcm))
name=D.name+SUF
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',str(W/'c.txt'),'-i',str(W/'v.wav'),'-vf','fps=10,format=yuv420p','-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-preset','veryfast','-crf','18','-tune','stillimage','-c:a','aac','-b:a','160k','-t',f'{len(pcm)/2/sr:.3f}','-movflags','+faststart',str(D/f'{name}.mp4')],check=True)
if J.get('cam') and os.environ.get('VIDEO'):
    cam=J['cam'];o,d=cam['offset'];L=[];X,Y,CW,CH=280,214,1360,764
    pg=[f'<body><h1 style="position:absolute;left:0;right:0;top:64px;margin:0;text-align:center">{html.escape(c)}</h1><div style="position:absolute;left:{X-8}px;top:{Y-8}px;width:{CW+16}px;height:{CH+16}px;background:#F5B70A"></div><div class="brand">Counting to Calculus</div></body>' for *_,c in cam['shots']]
    json.dump(dict(css=CSS,pg=pg,out=str(W)),open(W/'k.json','w'))
    (W/'k.js').write_text('''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const P=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+P.out+'/x.html');
for(let i=0;i<P.pg.length;i++){await p.setContent('<style>'+P.css+'</style>'+P.pg[i]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${P.out}/k${i}.png`})}await b.close()})()''')
    subprocess.run(['node',str(W/'k.js'),str(W/'k.json')],check=True)
    for i,(u,v,c) in enumerate(cam['shots']):
        for a,b,t in where:
            x,y=max(a,u),min(b,v)
            if y-x>.6:L.append((i,x-(o+d*x),y-x,t+x-a))
    cmd=['ffmpeg','-y','-v','error','-i',str(D/f'{name}.mp4')];fc='[0:v]fps=30[z0]'
    for n,(i,vs,du,t) in enumerate(L):
        cmd+=['-loop','1','-framerate','30','-t',f'{du:.3f}','-i',str(W/f'k{i}.png'),'-ss',f'{vs:.3f}','-t',f'{du:.3f}','-i',os.environ['VIDEO']]
        fc+=f';[{2*n+2}:v]fps=30,scale={CW}:{CH}:flags=lanczos,setsar=1[c{n}];[{2*n+1}:v][c{n}]overlay={X}:{Y}:eof_action=repeat,setpts=PTS-STARTPTS+{t:.3f}/TB[d{n}];[z{n}][d{n}]overlay=eof_action=pass:enable=\'between(t,{t:.3f},{t+du:.3f})\'[z{n+1}]'
    cmd+=['-filter_complex',fc+f';[z{len(L)}]format=yuv420p[vo]','-map','[vo]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','copy','-movflags','+faststart',str(W/'cam.mp4')]
    subprocess.run(cmd,check=True);__import__('shutil').move(str(W/'cam.mp4'),str(D/f'{name}.mp4'));print('camera:',', '.join(f'{int(t//60)}:{t%60:04.1f} ({du:.0f} s)' for _,_,du,t in L))
def ts(t):return f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02},{int(t*1000)%1000:03}'
srt=[]
for a,b,t in cues:
    parts=re.findall(r'[^.?!]+[.?!,]?',t);tot=sum(map(len,parts));u=a
    for p in parts:v=u+(b-a)*len(p)/tot;srt.append((u,v,p.strip()));u=v
(D/f'captions{SUF}.srt').write_text('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(srt)))
# ---- PowerPoint, placed exactly like the video ----
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
E=6350;P=Presentation();P.slide_width=Emu(1920*E);P.slide_height=Emu(1080*E);geo=json.load(open(W/'geo.json'));cell=lambda it,f:(lambda x:(x if isinstance(x,dict) else {'t':x})['t' if f[0]=='c' else 's'])(it['cells'][int(f[1:])]);rgb=lambda h:RGBColor.from_string(h.lstrip('#'))
for s,g in zip(J['slides'],geo):
    S=P.slides.add_slide(P.slide_layouts[5]);S.background.fill.solid();S.background.fill.fore_color.rgb=rgb('#0B2470')
    for c in g['c']:
        b=S.shapes.add_shape(5,*[Emu(int(v*E)) for v in c]);b.adjustments[0]=.05;b.fill.solid();b.fill.fore_color.rgb=rgb('#16317f');b.line.fill.background()
    for t in g['t']:
        f=t['f'];it=s['items'][t['i']] if t['i']>=0 else None;src=s['title'] if f=='title' else 'Counting to Calculus' if f=='brand' else s['top'] if f=='top' else cell(it,f) if f[0] in 'cn' and f[1:].isdigit() else it[f];f='t' if f[0]=='c' and f[1:].isdigit() else 's' if f[0]=='n' and f[1:].isdigit() else f
        box=S.shapes.title if f=='title' else S.shapes.add_textbox(0,0,0,0);box.left,box.top,box.width,box.height=[Emu(int(v*E)) for v in(t['x'],t['y'],max(t['w'],t['sw'])+(60 if f in('t','top') else 0),t['h'])]
        F=box.text_frame;F.margin_left=F.margin_right=F.margin_top=F.margin_bottom=0;F.word_wrap=True;F.vertical_anchor=MSO_ANCHOR.MIDDLE;p=F.paragraphs[0];p.alignment=1
        for tx,m,c,sup in (runs(src) if f in('t','top') or (it and 'cells' in it) else [(src,0,None,False)]):
            for seg in (re.findall(r'[a-z]+|[^a-z]+',tx) if m else [tx]):
                r=p.add_run();r.text=seg;r.font.size=Pt(t['z']*.5*(1.0 if m else .95));r.font.name='Cambria' if m else 'Arial';r.font.bold=f=='title';r.font.italic=bool(m and len(seg)==1 and seg.isalpha());r.font.color.rgb=rgb(COL[c] if c else '#dbe3ff' if f in('h','s','brand') or (it and it.get('k')=='note') else '#ffffff')
                if sup:r.font._element.set('baseline','30000')
    S.notes_slide.notes_text_frame.text='\n'.join(i['say'].replace('eigh','a') for i in [s.get('pre')]+s['items'] if i and i['say'])
P.save(D/f'{name}.pptx');print(f'{name}: {len(pcm)/2/sr:.0f} seconds, {len(J["slides"])} slides')
