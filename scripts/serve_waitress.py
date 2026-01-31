import os
import sys
# Ensure project root is on sys.path so `import app` works when run from scripts/
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from waitress import serve
from app import create_app

app = create_app()

if __name__ == '__main__':
    # bind to 127.0.0.1 to avoid exposing to LAN unless desired
    serve(app, host='127.0.0.1', port=5000)
