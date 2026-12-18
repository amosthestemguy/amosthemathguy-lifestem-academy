import json
def r(a,b,l): return [(s,l) for s in range(a,b+1)]
kid = dict(r(1,1,'E')+r(8,8,'E')+r(10,11,'E')+r(13,13,'E')+r(38,41,'E')+r(46,46,'E')
  +r(50,55,'A')+r(58,59,'E')+r(61,61,'F')+r(67,72,'A')+r(79,83,'E')+r(87,92,'E')
  +r(107,108,'M')+r(152,153,'L')+r(155,155,'A')+r(160,166,'S')+r(175,194,'W1')
  +r(195,199,'W3')+r(202,204,'H'))
cuts=[float(x) for x in open('../cuts.txt').read().split()]
END=221.03
# per-second intervals, merged by label
iv=[]
for s in sorted(kid):
    a,b=max(0,s-0.5),s+0.5
    if iv and iv[-1][2]==kid[s] and abs(iv[-1][1]-a)<1e-6: iv[-1][1]=b
    else: iv.append([a,b,kid[s]])
def snap(t):
    c=min(cuts,key=lambda c:abs(c-t))
    return c if abs(c-t)<=0.7 else t
out=[]
for a,b,l in iv:
    a2,b2=snap(a),snap(b)
    # never shrink: extend to cover original
    a2=min(a2,a); b2=max(b2,b)
    if out and out[-1][2]==l and a2-out[-1][1]<0.8: out[-1][1]=b2; continue
    out.append([round(a2,2),round(b2,2),l])
# merge different-label touching intervals boundaries fine
json.dump(out,open('intervals.json','w'))
tot=0
for a,b,l in out: print(f"{a:7.2f}-{b:7.2f} {l}"); tot+=b-a
print('covered',round(tot,1),'s of',END)

# --- extend to enclosing cuts, merge small gaps
ext=[]
for a,b,l in out:
    pc=[c for c in cuts if c<=a and a-c<1.5]; nc=[c for c in cuts if c>=b and c-b<1.5]
    a2=max(pc) if pc else a; b2=min(nc) if nc else b
    ext.append([a2,b2,l])
fin=[]
for a,b,l in ext:
    if fin and a-fin[-1][1]<1.2:
        if fin[-1][2]==l: fin[-1][1]=max(fin[-1][1],b); continue
        a=fin[-1][1]  # abut
    fin.append([round(a,2),round(b,2),l])
json.dump(fin,open('intervals.json','w'))
print('---final')
for a,b,l in fin: print(f"{a:7.2f}-{b:7.2f} {l}")
