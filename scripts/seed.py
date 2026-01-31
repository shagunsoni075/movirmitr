"""Small seed script to add sample movies and minimal data for dev"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from datetime import datetime, timedelta
from flask import url_for
from app import create_app
from app.extensions import db
from app.models import Movie, Theater, Screen, Showtime, Seat, Event, EventTicket

app = create_app()

with app.app_context():
    # rebuild DB for schema changes (dev convenience)
    db.drop_all()
    db.create_all()

    # add sample movies
    if not Movie.query.first():
        sample_movies = [
            ('Inception', 'A mind-bending sci-fi thriller where a skilled thief specializes in extraction, stealing corporate secrets from the subconscious during the dream state. Directed by Christopher Nolan, this groundbreaking film blends action, mystery, and philosophical depth.', 148, 'img/inception.png', 'img/banners/inception_banner.png'),
            ('The Dark Knight', 'Batman faces the Joker, a criminal mastermind, in this landmark action-drama. With stunning visuals and a captivating cat-and-mouse game, this film redefined the superhero genre. A masterpiece of modern cinema.', 152, 'img/darkknight.png', 'img/banners/darkknight_banner.png'),
            ('Dune', 'Epic sci-fi adapted from Frank Herbert\'s monumental novel. Set on the desert planet of Arrakis, Paul Atreides must navigate politics, religion, and destiny. A visual spectacle with phenomenal storytelling.', 155, 'img/dune.png', 'img/banners/dune_banner.png'),
            ('3 Idiots', 'A heartfelt Bollywood comedy-drama about three engineering students and their journey of education and friendship. This film celebrates unconventional thinking and has inspired millions worldwide.', 170, 'img/3idiots.png', 'img/banners/3idiots_banner.png'),
            ('RRR', 'A high-energy Telugu blockbuster with spectacular set pieces and gravity-defying action sequences. This film about two freedom fighters became a global phenomenon, showcasing Indian cinema\'s creativity.', 187, 'img/rrr.png', 'img/banners/rrr_banner.png'),
            ('Lagaan', 'A period sports drama set in colonial India. When villagers challenge the British to a cricket match to avoid taxes, they embark on an impossible journey. A stunning and ambitious Hindi film.', 224, 'img/lagaan.png', 'img/banners/lagaan_banner.png'),
            ('Oppenheimer', 'A biographical drama chronicling the life of J. Robert Oppenheimer and his pivotal role in the Manhattan Project. The film explores genius, morality, and the weight of scientific discovery.', 180, 'img/oppenheimer.png', 'img/banners/oppenheimer_banner.png'),
            ('Killers of the Flower Moon', 'A western thriller about the Osage Indian murders in 1920s Oklahoma. Leonardo DiCaprio and Robert De Niro deliver powerful performances in this dark chapter of American history.', 206, 'img/killer.png', 'img/banners/killer_banner.png'),
            ('Poor Things', 'A visually stunning gothic fantasy about a woman brought back to life through unconventional means. This darkly comedic film explores identity, freedom, and the nature of humanity.', 141, 'img/poorthings.png', 'img/banners/poorthings_banner.png'),
            ('Barbie', 'A colorful and witty film that brings the iconic doll to life. With vibrant visuals, clever humor, and surprisingly deep themes about identity and purpose, it\'s fun for all ages.', 114, 'img/barbie.png', 'img/banners/barbie_banner.png'),
            ('The Brutalist', 'An epic drama about an ambitious architect navigating ambition and compromise in post-war America. A sweeping story of creativity, betrayal, and redemption in grand scale.', 215, 'img/brutalist.png', 'img/banners/brutalist_banner.png'),
            ('Aavesham', 'A contemporary Indian thriller that blends action with dark humor. Following a group caught in a web of crime, this fast-paced film keeps you on the edge of your seat.', 135, 'img/aavesham.png', 'img/banners/aavesham_banner.png'),
        ]
        for title, desc, duration, poster_file, banner_file in sample_movies:
            # store a static path (avoids needing request context in seed)
            m = Movie(title=title, description=desc, duration=duration, poster=poster_file, banner=banner_file)
            db.session.add(m)
        db.session.commit()

    if not Theater.query.first():
        t = Theater(name='Main Street Cinema', location='Downtown')
        db.session.add(t)
        db.session.commit()
        s = Screen(theater_id=t.id, name='Screen 1', total_seats=40)
        db.session.add(s)
        db.session.commit()

        # create two showtimes for each movie
        movies = Movie.query.all()
        for i, movie in enumerate(movies):
            st = Showtime(movie_id=movie.id, screen_id=s.id, start_time=datetime.utcnow() + timedelta(days=i, hours=18))
            db.session.add(st)
        db.session.commit()

        # create seat rows for each showtime (A1.. style seating) with categories/prices
        showtimes = Showtime.query.all()
        seats_per_row = 8
        for st in showtimes:
            if not Seat.query.filter_by(showtime_id=st.id).first():
                total = s.total_seats
                for i in range(total):
                    row = chr(ord('A') + (i // seats_per_row))
                    num = (i % seats_per_row) + 1
                    seat_number = f"{row}{num}"
                    # simple pricing: row A premium, others regular
                    if row == 'A':
                        category = 'Premium'
                        price = 250
                    else:
                        category = 'Regular'
                        price = 150
                    seat = Seat(showtime_id=st.id, seat_number=seat_number, is_booked=False, category=category, price=price)
                    db.session.add(seat)
        db.session.commit()

    # sample events
    if not Event.query.first():
        events = [
            ('Live Comedy Night', 'A fun night of stand-up comedy.', 3, 'Town Hall', 120),
            ('Indie Music Fest', 'Local bands & artists performing live.', 10, 'City Park', 300),
            ('Food & Film Pop-up', 'Outdoor movies with local food stalls.', 7, 'Riverside', 200),
        ]
        ev_objs = []
        for title, desc, days, venue, tickets in events:
            e = Event(title=title, description=desc, date=datetime.utcnow() + timedelta(days=days), venue=venue, total_tickets=tickets)
            db.session.add(e)
            ev_objs.append(e)
        db.session.commit()

        # add ticket types
        etickets = [
            (ev_objs[0].id, 'General', 299, 100),
            (ev_objs[0].id, 'VIP', 799, 20),
            (ev_objs[1].id, 'Early bird', 199, 150),
            (ev_objs[1].id, 'Regular', 349, 150),
            (ev_objs[2].id, 'Standard', 199, 150),
            (ev_objs[2].id, 'Family Pack', 499, 30),
        ]
        for event_id, name, price, qty in etickets:
            et = EventTicket(event_id=event_id, name=name, price=price, quantity=qty)
            db.session.add(et)
        db.session.commit()

        # create seat rows for each showtime (simple A1.. style seating)
        showtimes = Showtime.query.all()
        seats_per_row = 8
        for st in showtimes:
            if not Seat.query.filter_by(showtime_id=st.id).first():
                total = s.total_seats
                for i in range(total):
                    row = chr(ord('A') + (i // seats_per_row))
                    num = (i % seats_per_row) + 1
                    seat_number = f"{row}{num}"
                    seat = Seat(showtime_id=st.id, seat_number=seat_number, is_booked=False)
                    db.session.add(seat)
        db.session.commit()

    print('Seed complete')
