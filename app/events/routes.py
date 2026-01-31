from flask import render_template, abort, request, redirect, url_for, flash
from . import events_bp
from ..models import Event, EventTicket, EventBooking
from ..extensions import db
from flask_login import current_user


@events_bp.route('', strict_slashes=False)
@events_bp.route('/')
def index():
    events = Event.query.order_by(Event.date).all()
    return render_template('events/index.html', events=events)


@events_bp.route('/<int:event_id>')
def detail(event_id):
    event = Event.query.get_or_404(event_id)
    return render_template('events/detail.html', event=event)


@events_bp.route('/<int:event_id>/book', methods=['GET', 'POST'])
def book(event_id):
    event = Event.query.get_or_404(event_id)
    if request.method == 'POST':
        total = 0
        bookings = []
        for t in event.tickets:
            q = int(request.form.get(f'qty_{t.id}', 0))
            if q > 0:
                if q > t.quantity:
                    flash(f'Not enough {t.name} tickets available', 'danger')
                    return redirect(url_for('events.book', event_id=event_id))
                total += q * t.price
                bookings.append((t, q))
        if not bookings:
            flash('No tickets selected', 'warning')
            return redirect(url_for('events.book', event_id=event_id))

        # create bookings and decrement ticket quantities
        for t, q in bookings:
            t.quantity -= q
            eb = EventBooking(user_id=current_user.get_id() if current_user.is_authenticated else None,
                              event_id=event.id, ticket_id=t.id, quantity=q, total_price=q * t.price)
            db.session.add(eb)
        db.session.commit()
        flash('Event tickets booked (stub)', 'success')
        return redirect(url_for('events.index'))

    return render_template('events/book.html', event=event)
