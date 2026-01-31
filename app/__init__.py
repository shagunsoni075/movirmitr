from flask import Flask, app
from pathlib import Path
from .config import Config
from .extensions import db, migrate, login_manager

BASE_DIR = Path(__file__).resolve().parent.parent


def create_app():
    # Use absolute paths so Flask serves the project-level static and templates directories
    app = Flask(__name__, static_folder=str(BASE_DIR / 'static'), template_folder=str(BASE_DIR / 'templates'))
    app.config.from_object(Config)

    # initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
   
    # register blueprints
    from .main import main_bp
    from .auth import auth_bp
    from .movies import movies_bp
    from .events import events_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(movies_bp, url_prefix='/movies')
    app.register_blueprint(events_bp, url_prefix='/events')

    from flask_wtf.csrf import CSRFProtect
    csrf = CSRFProtect()
    csrf.init_app(app)

    # create DB tables (dev convenience)
    with app.app_context():
        from . import models  # noqa: F401
        db.create_all()

    @login_manager.user_loader
    def load_user(user_id):
        from .models import User
        return User.query.get(int(user_id))

    # Inject account stats into templates when user is authenticated
    @app.context_processor
    def inject_account_stats():
        from flask_login import current_user
        if not current_user or not current_user.is_authenticated:
            return dict(account_stats={})
        # import models here to avoid circular imports at top-level
        from .models import Booking, EventBooking, Showtime, Movie
        try:
            bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.created_at.desc()).all()
            event_bookings = EventBooking.query.filter_by(user_id=current_user.id).all()
            total_bookings = len(bookings)
            total_spent = sum([b.total_price for b in bookings]) + sum([e.total_price for e in event_bookings])

            # Prepare recent bookings (last 3)
            recent = []
            for b in bookings[:3]:
                # attempt to resolve movie/showtime info safely
                try:
                    st = Showtime.query.get(b.showtime_id)
                    movie_title = st.movie.title if st and st.movie else '—'
                    start = st.start_time.strftime('%b %d • %I:%M %p') if st and st.start_time else ''
                except Exception:
                    movie_title = '—'
                    start = ''
                recent.append({
                    'id': b.id,
                    'movie': movie_title,
                    'start_time': start,
                    'seats': b.seats,
                    'total_price': int(b.total_price or 0)
                })
        except Exception:
            # If DB not available or error, return empty stats
            return dict(account_stats={})

        return dict(account_stats={
            'total_bookings': total_bookings,
            'total_spent': int(total_spent),
            'recent_bookings': recent
        })

    return app
