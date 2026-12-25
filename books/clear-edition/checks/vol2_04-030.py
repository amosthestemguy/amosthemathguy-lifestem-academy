import importlib.util,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
s=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'vol2_04-029.py')); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.run('04-030',12,16)
