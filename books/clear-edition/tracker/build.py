# Mastery Tracker: three PDFs in the order of the new book. Topic names and page numbers come from the built books' contents
# (run foundations/build.sh us and ng first).   python3 tracker/build.py [ids recorded, e.g. 1.1 1.2]
import re,sys,html,json,subprocess,pathlib
B=pathlib.Path(__file__).resolve().parent.parent;O=B/'tracker'
done=set(sys.argv[1:]) or {'1.1','1.2','1.3','1.4','1.5','1.6','10.4'}; NOCAM={'1.1','10.4'}
def toc(f):
    ch=[]
    for l in open(B/'out'/f'{f}.toc'):
        m=re.match(r'\\contentsline \{(section|subsection)\}\{(.*?)\\hskip 1em\\relax (.*)\}\{(\d+)\}\{',l)
        if not m: continue
        k,n,t,p=m.groups(); t=t.strip().replace('\\%','%').replace('\\&','&').replace("'",'’'); n=n.strip()
        if k=='section':
            if n.startswith('Chapter'): ch.append((n,t,[]))
            else: ch.append((None,t,[]))
        elif ch and ch[-1][0] and re.fullmatch(r'\d+\.\d+',n): ch[-1][2].append((n,t,p))
    ch=[c for c in ch if c[0]]
    assert len(ch)==15 and sum(len(c[2]) for c in ch)==145,(f,len(ch),sum(len(c[2]) for c in ch))
    bad=[t for c in ch for _,t,_ in c[2] if '\\' in t or '$' in t]; assert not bad,bad
    return ch
CSS='''@page{size:Letter;margin:.55in .6in .6in}*{box-sizing:border-box}body{margin:0;font:10.5pt/1.3 "Helvetica Neue",Arial,sans-serif;color:#17223b}
.b{color:#c8641c;font-weight:700;font-size:9pt}h1{font-size:25pt;margin:2pt 0 4pt;color:#0a246e;line-height:1.1}p{margin:0 0 6pt}.how{border-top:1.5pt solid #0a246e;border-bottom:1.5pt solid #0a246e;padding:8pt 0 4pt;margin:8pt 0 12pt}
.how b{color:#0a246e}.nm{margin:10pt 0;display:flex;gap:18pt}.nm span{flex:1;border-bottom:.8pt solid #777;padding-bottom:3pt}
table{width:100%;border-collapse:collapse;margin-bottom:12pt;table-layout:fixed}thead{display:table-header-group}tr{break-inside:avoid}
th{font-size:8.5pt;text-align:center;padding:3pt 2pt;color:#333;border-bottom:1pt solid #0a246e;vertical-align:bottom}th.c{text-align:left;font-size:12.5pt;color:#0a246e;padding-left:0}
td{border-bottom:.5pt solid #bbb;padding:4.2pt 2pt;text-align:center;vertical-align:middle}td.n{font-weight:700;text-align:left}td.t{text-align:left}
i{display:inline-block;width:12pt;height:12pt;border:1pt solid #444;font-style:normal;line-height:10.5pt;font-size:10pt;font-weight:700}i.y{background:#0a246e;border-color:#0a246e;color:#fff}
tr.next td{background:#fff1cf}tr.next td.t::after{content:"  Record next";font-weight:700;color:#a34a10}'''
Y='<i class="y">✓</i>';X='<i></i>'
def page(kind,ed):
    ch=toc({'us':'ctc-volume-1','ng':'primary1-jss3'}[ed]);rec=kind=='recording'
    brand='NIGERIAN SCHOOL OF MATHEMATICS' if ed=='ng' else 'COUNTING TO CALCULUS'
    book='Mathematics: Primary 1 to JSS 3' if ed=='ng' else 'Counting to Calculus, Volume 1'
    cols=['Page','Sound','Transcript','Video','Date recorded'] if rec else ['Page','Watched','Practice score','Mastered','Date']
    w=['8%','9%','12%','9%','15%'] if rec else ['8%','11%','13%','12%','14%']
    if rec:
        intro=f'<h1>Mastery Tracker: Recording Order</h1><p>{book}. 15 chapters, 145 topics, in the order of the book.</p><div class="how"><p><b>For each topic:</b> open the book to the page shown. Read the definitions and the key idea, then work the examples.</p><p><b>Then send three things:</b> the sound, the transcript and the camera video. Tick each one here.</p><p><b>So far:</b> {len(done)} of 145 topics have a sound recording. Next is 1.7.</p><p><b>Order:</b> finish Chapter 1, then record Chapter 0, then go on from Chapter 2.</p></div>'
    else:
        intro=f'<h1>Mastery Tracker</h1><p>{book}. 15 chapters, 145 topics.</p><div class="nm"><span>Name:</span><span>Start date:</span></div><div class="how"><p><b>Watch</b> the lesson, or read it in the book at the page shown.</p><p><b>Practice</b> without help. Write your score out of 10.</p><p><b>Mastered</b> means 9 or 10 out of 10, working alone. Then tick the box and write the date.</p><p><b>Not there yet?</b> Study the examples again and try again tomorrow. Nobody is behind. You are only at your next lesson.</p></div>'
        if ed=='ng': intro=intro.replace('<b>Practice</b>','<b>Practise</b>')
    o=f'<div class="b">{brand}</div>'+intro
    for n,t,r in ch:
        o+=f'<table><colgroup><col style="width:7%"><col>'+''.join(f'<col style="width:{a}">' for a in w)+f'</colgroup><thead><tr><th class="c" colspan="2">{n.replace("Chapter ","")}. {html.escape(t)}</th>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr></thead><tbody>'
        for a,b,p in r:
            if rec: c=[p]+[Y if a in done else X]*2+[Y if a in done-NOCAM else X,'']
            else: c=[p,X,'&nbsp;&nbsp;&nbsp;&nbsp;/ 10',X,'']
            o+=f'<tr{" class=next" if rec and a=="1.7" else ""}><td class="n">{a}</td><td class="t">{html.escape(b)}</td>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
        o+='</tbody></table>'
    return f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Mastery Tracker</title><style>{CSS}</style>{o}',brand
jobs=[]
for name,k,e in [('Mastery_Tracker_Recording_Order','recording','us'),('Mastery_Tracker_Student_Volume_1','student','us'),('Mastery_Tracker_Student_Primary1_JSS3','student','ng')]:
    h,b=page(k,e);jobs.append(dict(html=h,out=str(O/f'{name}.pdf'),brand=b))
js='''const{chromium}=require('playwright');let s='';process.stdin.on('data',d=>s+=d).on('end',async()=>{const b=await chromium.launch();for(const j of JSON.parse(s)){const p=await b.newPage();await p.setContent(j.html);await p.pdf({path:j.out,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="font:8px Arial;width:100%;padding:0 .6in;display:flex;justify-content:space-between;color:#555"><span>${j.brand}</span><span>CountingToCalculus.org</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`})}await b.close()})'''
import os
g=subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()
subprocess.run(['node','-e',js],input=json.dumps(jobs),text=True,check=True,env={**os.environ,'NODE_PATH':g})
