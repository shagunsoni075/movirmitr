from flask import render_template, abort, request, redirect, url_for, flash
from . import movies_bp
from ..models import Movie, Showtime, Seat, Booking
from ..extensions import db
from flask_wtf import FlaskForm
from wtforms import HiddenField, SubmitField
from flask_login import login_required, current_user


@movies_bp.route('', strict_slashes=False)
@movies_bp.route('/')
def index():
    movies = Movie.query.order_by(Movie.title).all()
    return render_template('movies/index.html', movies=movies)


@movies_bp.route('/<int:movie_id>')
def detail(movie_id):
    movie = Movie.query.get(movie_id)
    if not movie:
        abort(404)
    return render_template('movie_detail.html', movie=movie)


class BookForm(FlaskForm):
    seats = HiddenField('seats')
    submit = SubmitField('Book selected seats')


@movies_bp.route('/<int:movie_id>/showtimes/<int:showtime_id>/seats', methods=['GET', 'POST'])
def seats(movie_id, showtime_id):
    showtime = Showtime.query.get_or_404(showtime_id)
    seats = Seat.query.filter_by(showtime_id=showtime_id).order_by(Seat.id).all()
    form = BookForm()

    if form.validate_on_submit():
        if not current_user.is_authenticated:
            flash('Please log in to complete booking', 'warning')
            return redirect(url_for('auth.login'))
        selected = (form.seats.data or '').split(',')
        selected = [s for s in selected if s]
        if not selected:
            flash('No seats selected', 'warning')
            return redirect(url_for('movies.seats', movie_id=movie_id, showtime_id=showtime_id))

        # optimistic locking: try to atomically mark each seat as booked using its current version
        from sqlalchemy import update
        seats_rows = Seat.query.filter(Seat.showtime_id == showtime_id, Seat.seat_number.in_(selected)).all()
        seat_map = {s.seat_number: s for s in seats_rows}
        total_price = 0
        try:
            for sname in selected:
                seat = seat_map.get(sname)
                if not seat or seat.is_booked:
                    flash(f'Seat {sname} is no longer available', 'danger')
                    return redirect(url_for('movies.seats', movie_id=movie_id, showtime_id=showtime_id))
                # attempt to update where version matches
                res = db.session.execute(
                    update(Seat).
                    where(Seat.id == seat.id, Seat.version == seat.version, Seat.is_booked == False).
                    values(is_booked=True, version=seat.version + 1)
                )
                if res.rowcount == 0:
                    db.session.rollback()
                    flash(f'Seat {sname} could not be reserved (concurrent booking). Please try again.', 'danger')
                    return redirect(url_for('movies.seats', movie_id=movie_id, showtime_id=showtime_id))
                total_price += seat.price

            booking = Booking(user_id=current_user.id, showtime_id=showtime_id, seats=','.join(selected), total_price=total_price, paid=False)
            db.session.add(booking)
            db.session.commit()

            flash('Booking created — you will receive confirmation (stub)', 'success')
            return redirect(url_for('main.index'))
        except Exception as e:
            db.session.rollback()
            flash('An error occurred while booking. Please try again.', 'danger')
            return redirect(url_for('movies.seats', movie_id=movie_id, showtime_id=showtime_id))

    return render_template('seats.html', showtime=showtime, seats=seats, form=form)


@movies_bp.route('/api/showtimes/<int:showtime_id>/seats')
def seats_api(showtime_id):
    st = Showtime.query.get_or_404(showtime_id)
    seats = Seat.query.filter_by(showtime_id=showtime_id).order_by(Seat.id).all()
    seats_data = [{'id': s.id, 'seat_number': s.seat_number, 'is_booked': s.is_booked, 'category': s.category, 'price': s.price, 'version': s.version} for s in seats]
    return {'seats': seats_data, 'movie': st.movie.title, 'start_time': st.start_time.strftime('%b %d • %I:%M %p')}
