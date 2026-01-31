import os
import sys
import traceback

# ensure project root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

modules = [
    'app',
    'app.models',
    'app.extensions',
    'app.auth',
    'app.events',
    'app.movies',
    'app.main',
]

for m in modules:
    try:
        mod = __import__(m, fromlist=['*'])
        print(f'OK: Imported {m} (file: {getattr(mod, "__file__", "<pkg>" )})')
    except Exception:
        print(f'ERROR importing {m}')
        traceback.print_exc()
