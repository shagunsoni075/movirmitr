import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import traceback

try:
    import importlib
    importlib.invalidate_caches()
    from app import create_app
    print('Imported create_app OK')
except Exception:
    traceback.print_exc()