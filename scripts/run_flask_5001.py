import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
app = create_app()
app.run(host='127.0.0.1', port=5001, debug=False)
