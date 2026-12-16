import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
from structure import *
if clay:blockout()
else:
 from director import build
 build()
