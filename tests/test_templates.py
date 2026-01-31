from app import create_app
from app.extensions import db


def test_movie_detail_renders():
    app = create_app()
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    with app.app_context():
        db.create_all()
        # minimal seeding: ensure at least one movie exists
        from app.models import Movie
        if not Movie.query.first():
            m = Movie(title='Test Movie', description='desc', duration=90)
            db.session.add(m)
            db.session.commit()
    client = app.test_client()
    resp = client.get('/movies/1')
    assert resp.status_code == 200, resp.data.decode('utf-8')[:400]
