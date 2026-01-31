import os
import sys

# ensure project root is on sys.path so `from app import ...` works when run from scripts/
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app

app = create_app()
with app.app_context():
    c = app.test_client()
    r = c.get('/')
    data = r.data.decode('utf-8')
    print('/static/img/navbar-banner.png', 'found' if '/static/img/navbar-banner.png' in data else 'missing')
    # print a small snippet for confirmation
    start = data.find('<nav')
    print('\nPAGE NAV SNIPPET:\n', data[start:start+400])