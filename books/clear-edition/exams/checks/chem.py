"""Chemistry data and checks used by every exams/checks/chemistry_*.py. The data are the ones printed in formulas.tex."""
import re,math,os,sys,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
R=0.08206;RJ=8.314;NA=6.022e23;h=6.626e-34;c=2.998e8;F=96485;cw=4.18
M=dict(H=1.008,He=4.00,Li=6.94,Be=9.01,B=10.81,C=12.01,N=14.01,O=16.00,F=19.00,Ne=20.18,Na=22.99,Mg=24.31,Al=26.98,Si=28.09,P=30.97,S=32.06,Cl=35.45,Ar=39.95,K=39.10,Ca=40.08,Sc=44.96,Ti=47.87,V=50.94,Cr=52.00,Mn=54.94,Fe=55.85,Co=58.93,Ni=58.69,Cu=63.55,Zn=65.38,Ga=69.72,Ge=72.63,As=74.92,Se=78.97,Br=79.90,Kr=83.80,Rb=85.47,Sr=87.62,Ag=107.87,Cd=112.41,Sn=118.71,I=126.90,Xe=131.29,Cs=132.91,Ba=137.33,Pt=195.08,Au=196.97,Hg=200.59,Pb=207.2,U=238.03,Mo=95.95,Pd=106.42,W=183.84)
Hf={'H2O(l)':-285.8,'H2O(g)':-241.8,'CO2':-393.5,'CO':-110.5,'CH4':-74.8,'C2H6':-84.7,'C3H8':-103.8,'C2H4':52.3,'C2H2':226.7,'C2H5OH':-277.7,'NH3':-46.1,'NO':90.3,'NO2':33.2,'N2O4':11.1,'SO2':-296.8,'SO3':-395.7,'HCl':-92.3,'CaCO3':-1206.9,'CaO':-635.1,'Fe2O3':-824.2,'Al2O3':-1675.7,'MgO':-601.6,'NaCl':-411.2}
S0={'H2O(l)':70.0,'H2O(g)':188.8,'CO2':213.7,'CO':197.7,'CH4':186.3,'C2H6':229.6,'C3H8':269.9,'C2H4':219.5,'C2H2':200.9,'C2H5OH':160.7,'NH3':192.5,'NO':210.8,'NO2':240.1,'N2O4':304.4,'SO2':248.2,'SO3':256.8,'HCl':186.9,'CaCO3':92.9,'CaO':39.8,'Fe2O3':87.4,'Al2O3':50.9,'MgO':27.0,'NaCl':72.1,'O2':205.2,'H2':130.7,'N2':191.6,'C':5.7,'Fe':27.3,'Al':28.3,'Mg':32.7,'Cl2':223.1,'Na':51.3}
Gf={'H2O(l)':-237.1,'H2O(g)':-228.6,'CO2':-394.4,'CO':-137.2,'CH4':-50.7,'C2H6':-32.9,'C3H8':-23.5,'C2H4':68.1,'C2H2':209.2,'C2H5OH':-174.8,'NH3':-16.5,'NO':86.6,'NO2':51.3,'N2O4':99.8,'SO2':-300.1,'SO3':-371.1,'HCl':-95.3,'CaCO3':-1128.8,'CaO':-604.0,'Fe2O3':-742.2,'Al2O3':-1582.3,'MgO':-569.3,'NaCl':-384.1}
for _d in(Hf,Gf):
    for _e in 'O2 H2 N2 C Fe Al Mg Cl2 Na'.split():_d[_e]=0.
BE={'HH':436,'CH':413,'NH':391,'OH':463,'HCl':431,'HF':567,'HBr':366,'HI':299,'CC':348,'C=C':614,'C#C':839,'CO':358,'C=O':799,'CCl':328,'NN':163,'N=N':418,'N#N':941,'OO':146,'O=O':495,'ClCl':242,'FF':155,'BrBr':193,'II':151,'CBr':276}
E0={'F2':2.87,'Au3':1.50,'Cl2':1.36,'O2':1.23,'Br2':1.07,'Ag':.80,'Fe3':.77,'I2':.54,'Cu':.34,'H':0.,'Pb':-.13,'Sn':-.14,'Ni':-.26,'Co':-.28,'Cd':-.40,'Fe':-.44,'Cr':-.74,'Zn':-.76,'H2O':-.83,'Mn':-1.18,'Al':-1.66,'Mg':-2.37,'Na':-2.71,'Ca':-2.87,'K':-2.93,'Li':-3.04}
def atoms(f):
    """atoms and charge of a species written as in \\ce"""
    f=re.sub(r'\((?:s|l|g|aq)\)','',f).strip();q=0
    if f in('e-','e^-'):return {},-1
    m=re.search(r'\^\{?(\d*)([+-])\}?$',f) or re.search(r'()([+-])$',f)
    if m:q=int(m[1] or 1)*(1 if m[2]=='+' else -1);f=f[:m.start()]
    f=f.replace('_','').replace('{','').replace('}','');tot={}
    for part in re.split(r'\s*\*\s*',f):
        k=re.match(r'\d+',part);mult=1
        if k:mult=int(k[0]);part=part[k.end():]
        st=[{}]
        for t in re.finditer(r'([A-Z][a-z]?)(\d*)|([(\[])|([)\]])(\d*)|(.)',part):
            if t[6]:raise ValueError(f)
            if t[1]:
                if t[1] not in M:raise ValueError(t[1])
                st[-1][t[1]]=st[-1].get(t[1],0)+int(t[2] or 1)
            elif t[3]:st.append({})
            else:
                g=st.pop()
                for e,n in g.items():st[-1][e]=st[-1].get(e,0)+n*int(t[5] or 1)
        for e,n in st[0].items():tot[e]=tot.get(e,0)+n*mult
    return tot,q
def mm(f):return sum(M[e]*n for e,n in atoms(f)[0].items())
def pct(e,f):return 100*M[e]*atoms(f)[0][e]/mm(f)
def rxn(d,reac,prod):
    """sum over products minus reactants; each a dict species:coefficient"""
    return sum(n*d[k] for k,n in prod.items())-sum(n*d[k] for k,n in reac.items())
_txt='';_n=0;_file=''
def use(f):
    global _txt,_file;_file=f if '/' in f and f.endswith('.tex') else f'exams/chemistry/{f}.tex';_txt=open(_file).read().replace('{,}','').replace('\\,','').replace(' ','')
def ck(x,*s):
    """x (computed) must round to each typed value s ('0.250', '1.2e-3') and s must be in the topic file"""
    global _n
    for t in s:
        t=t.replace(' ','');m=re.fullmatch(r'([-+]?[\d.]+)(?:e([-+]?\d+))?',t);assert m,t
        d=len(m[1].split('.')[1]) if '.' in m[1] else 0;e=int(m[2] or 0);u=10.0**(e-d)
        if '.' not in m[1] and abs(float(t))>=100:                 # trailing zeros may not be significant
            z=len(m[1])-len(m[1].rstrip('0'));u=10.0**(e+max(0,min(z,len(m[1].lstrip('-'))-2)))
        assert abs(x-float(t))<=.5001*u*(1+1e-9)+1e-12*abs(x),f'{_file}: computed {x}, typed {t}'
        w=(m[1].lstrip('+')+('\\ten{%d}'%e if m[2] else ''))
        assert w in _txt or w.lstrip('-') in _txt,f'{_file}: {w} is not in the file'
        _n+=1
def equations(s):
    """every \\ce{... -> ...} must balance in atoms and charge; returns how many were checked"""
    n=0;s=re.sub(r'(?m)(?<!\\)%.*$','',s)
    for m in re.finditer(r'\\ce\{',s):
        d=1;j=m.end()
        while d:d+=(s[j]=='{')-(s[j]=='}');j+=1
        e=re.sub(r'(<=>|->)(\[[^]]*\])+',r'\1',s[m.end():j-1])
        if not re.search(r'<=>|->',e) or re.search(r'[$?\\]|_\{?-?\d+\}?[A-Zen]',e):continue
        side=re.split(r'<=>|->',e);tot=[]
        try:
            for x in side:
                t={};q=0
                for sp in re.split(r'\s+\+\s+',x.strip()):
                    if not sp:raise ValueError('empty')
                    k=re.match(r'(\d+/\d+|[\d.]+)\s*(?=[A-Z(\[e])',sp);co=1
                    if k:co=eval(k[1]);sp=sp[k.end():]
                    a,z=atoms(sp);q+=co*z
                    for el,v in a.items():t[el]=t.get(el,0)+co*v
                t={k:round(v,6) for k,v in t.items() if v};tot.append((t,round(q,6)))
        except ValueError as er:
            if '-v' in sys.argv:print('   skipped',e,er)
            continue
        assert all(x==tot[0] for x in tot),f'{_file}: not balanced: {e} {tot}'
        n+=1
    return n
def done():
    s=open(_file).read();k=equations(s)
    npr=len(re.findall(r'\\pr\s*\{',s));nmc=len(re.findall(r'\\opt(?:sl|sv|lv|s)\s*\{',s));nex=len(re.findall(r'\\ex(?:w?fig|w)?\s*\{',s))
    print(f'{_file}: {_n} numbers, {k} equations, {nex} examples, {npr} problems ({nmc} choice)')
