import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.extensions import db
from app.models import Movie, Theater, Screen, Showtime, Seat, Event, User

app = create_app()
app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)

with app.app_context():
    # ensure tables and seed minimum data
    db.create_all()

    # helper to get id for models
    def get_id(model):
        obj = model.query.first()
        return obj.id if obj else None

    model_id_map = {
        'movie_id': get_id(Movie),
        'showtime_id': get_id(Showtime),
        'event_id': get_id(Event),
        'theater_id': get_id(Theater),
        'user_id': get_id(User),
    }

    client = app.test_client()

    errors = []
    print('Visiting routes...')
    for rule in sorted(app.url_map.iter_rules(), key=lambda r: str(r)):
        # skip static
        if rule.endpoint == 'static':
            continue
        # only try GET/HEAD
        if not (rule.methods & {'GET', 'HEAD'}):
            print('Skipping (no GET):', rule)
            continue

        url = str(rule)
        try:
            # replace common int placeholders
            for key, val in model_id_map.items():
                if val is not None and f"<int:{key}>" in url:
                    url = url.replace(f"<int:{key}>", str(val))
            # if any remaining <int:...> placeholder, replace with 1
            import re
            url = re.sub(r"<int:[^>]+>", "1", url)

            print('\nGET', url)
            resp = client.get(url)
            print('->', resp.status_code)
            if resp.status_code >= 500:
                print('Server error at', url)
                errors.append((url, resp.status_code, resp.data.decode('utf-8')[:400]))
        except Exception:
            tb = traceback.format_exc()
            print('Exception GET', url)
            print(tb)
            errors.append((url, 'exception', tb))

    print('\nDone. Errors:')
    for e in errors:
        print('---')
        print(e[0])
        print(e[1])
        print(e[2][:800])

    if not errors:
        print('No route/template exceptions found')
