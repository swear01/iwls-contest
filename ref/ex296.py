import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from unified_ca import f as _f

def f(x):
    return _f(x, 13)
