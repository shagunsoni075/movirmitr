import pytest
from app import create_app
from app.extensions import db
from app.models import Movie, Theater, Screen, Showtime, Seat, User, Booking


@pytest.fixture
def client():
    app = create_app()
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'WTF_CSRF_ENABLED': False,
    })
    with app.app_context():
        db.drop_all(); db.create_all()
        # seed minimal
        t = Theater(name='Test', location='Now')
        db.session.add(t); db.session.commit()
        s = Screen(theater_id=t.id, name='S1', total_seats=8)
        db.session.add(s); db.session.commit()
        m = Movie(title='M', description='D', duration=90)
        db.session.add(m); db.session.commit()
        st = Showtime(movie_id=m.id, screen_id=s.id, start_time=__import__('datetime').datetime.utcnow())
        db.session.add(st); db.session.commit()
        # seats
        for i in range(8):
            sn = f"A{i+1}"
            seat = Seat(showtime_id=st.id, seat_number=sn, is_booked=False, category='Regular', price=150)
            db.session.add(seat)
        db.session.commit()
        yield app.test_client()


def test_double_booking_fails(client):
    # register and login a user
    client.post('/auth/register', data={'email': 'user1@example.com', 'password': 'password123', 'confirm': 'password123'}, follow_redirects=True)
    client.post('/auth/login', data={'email': 'user1@example.com', 'password': 'password123'}, follow_redirects=True)

    # first booking success
    r = client.post('/movies/1/showtimes/1/seats', data={'seats': 'A1'}, follow_redirects=True)
    assert b'Booking created' in r.data

    # second booking should fail because seat booked
    client.post('/auth/login', data={'email': 'user1@example.com', 'password': 'password123'}, follow_redirects=True)
    r2 = client.post('/movies/1/showtimes/1/seats', data={'seats': 'A1'}, follow_redirects=True)
    assert b'no longer available' in r2.data.lower() or b'could not be reserved' in r2.data.lower()
