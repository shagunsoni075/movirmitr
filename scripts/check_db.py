import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import Movie, Theater

app = create_app()
with app.app_context():
    print('movies:', [m.title for m in Movie.query.all()])
    print('theaters:', [t.name for t in Theater.query.all()])
