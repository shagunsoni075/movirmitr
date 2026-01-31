import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.extensions import db
from app.models import Movie, Theater, Screen, Showtime, Seat, User, Booking


def ensure_seed(app):
    with app.app_context():
        db.create_all()
        if not Movie.query.first():
            m1 = Movie(title='E2E Movie', description='End-to-end test movie', duration=100)
            db.session.add(m1)
            t = Theater(name='Test Theater', location='Local')
            db.session.add(t)
            db.session.commit()
            s = Screen(theater_id=t.id, name='Screen 1', total_seats=16)
            db.session.add(s)
            db.session.commit()
            st = Showtime(movie_id=m1.id, screen_id=s.id, start_time=__import__('datetime').datetime.utcnow())
            db.session.add(st)
            db.session.commit()
            # seats
            seats_per_row = 8
            total = s.total_seats
            for i in range(total):
                row = chr(ord('A') + (i // seats_per_row))
                num = (i % seats_per_row) + 1
                seat_number = f"{row}{num}"
                seat = Seat(showtime_id=st.id, seat_number=seat_number, is_booked=False)
                db.session.add(seat)
            db.session.commit()


def run():
    app = create_app()
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    ensure_seed(app)
    client = app.test_client()

    # register
    r = client.post('/auth/register', data={'email': 'e2e@example.com', 'password': 'password123', 'confirm': 'password123'}, follow_redirects=True)
    print('register status', r.status_code)

    # login
    r = client.post('/auth/login', data={'email': 'e2e@example.com', 'password': 'password123'}, follow_redirects=True)
    print('login status', r.status_code)

    with app.app_context():
        movie = Movie.query.first()
        st = movie.showtimes[0]
        seats_q = Seat.query.filter_by(showtime_id=st.id, is_booked=False).limit(2).all()
        seat_numbers = ','.join([s.seat_number for s in seats_q])

    r = client.post(f'/movies/{movie.id}/showtimes/{st.id}/seats', data={'seats': seat_numbers}, follow_redirects=True)
    print('booking POST status', r.status_code)

    with app.app_context():
        booking = Booking.query.filter_by(showtime_id=st.id, seats=seat_numbers).first()
        print('booking exists:', bool(booking))


if __name__ == '__main__':
    run()
