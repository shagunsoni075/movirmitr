import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app

app = create_app()
print('Flask app name:', app.name)
print('Config loaded:', bool(app.config.get('SECRET_KEY')))
print('Registered blueprints:', list(app.blueprints.keys()))

# list some routes
routes = []
for r in app.url_map.iter_rules():
    routes.append((r.endpoint, str(r)))

print('\nTotal routes:', len(routes))
for ep, rule in sorted(routes)[:40]:
    print(ep.ljust(40), rule)
