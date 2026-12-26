import importlib.util,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
s=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vol2_04-029.py')); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
new=m.run('04-030',15,16,(10,))
# added examples: 6, 9, 10, 16
from vol2_04_common import *
assert solve([(x+3*y-9,'='),(2*x+5*y-16,'=')])==(3,2)==pts(new[0][1])[-1]
