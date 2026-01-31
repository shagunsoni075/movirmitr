import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app

app = create_app()
with app.app_context():
    c = app.test_client()
    r = c.get('/')
    print('STATUS', r.status_code)
    data = r.data.decode('utf-8')
    for marker in ['10% Cashback', '/static/img/hero.svg', 'promo-banner', 'poster-card']:
        print(marker, 'found' if marker in data else 'missing')
    print('\nPAGE SNIPPET\n', data[:800])