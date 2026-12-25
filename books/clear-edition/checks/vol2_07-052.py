from tex_v2c78 import *
T=items('07-052'); ONLYX=[a for k,a,b in T if 'Find the excluded' in a]+[a for k,a,b in T if k=='pr'][:3]
simplify_topic('07-052',skip=lambda a:a in ONLYX)
for k,a,b in T:                          # excluded values only
    if a in ONLYX:
        d=[]; sym(max(maths(a),key=len),d); assert conds(d)==printed(CONDS(k,b)),a
