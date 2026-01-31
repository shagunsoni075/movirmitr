from flask import render_template, request, redirect, url_for, flash
from . import main_bp
from ..models import Movie, Theater, Booking, EventBooking, User
from flask_login import login_required, current_user, logout_user
from ..extensions import db
from datetime import datetime


@main_bp.route('/')
def index():
    movies = Movie.query.all()
    return render_template('index.html', movies=movies)


@main_bp.route('/theaters')
def theaters():
    theaters = Theater.query.all()
    return render_template('theaters.html', theaters=theaters)


@main_bp.route('/upcoming')
def upcoming():
    movies = Movie.query.order_by(Movie.id.desc()).limit(6).all()
    return render_template('upcoming.html', movies=movies)


@main_bp.route('/profile')
@login_required
def profile():
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.created_at.desc()).all()
    event_bookings = EventBooking.query.filter_by(user_id=current_user.id).order_by(EventBooking.created_at.desc()).all()
    
    # Calculate total spent
    total_spent = sum([b.total_price for b in bookings]) + sum([e.total_price for e in event_bookings])
    
    return render_template('profile.html', 
                         bookings=bookings, 
                         event_bookings=event_bookings,
                         total_spent=f"₹{total_spent}")


@main_bp.route('/dashboard')
@login_required
def dashboard():
    """User account dashboard with bookings, statistics, and settings"""
    # Get all bookings
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.created_at.desc()).all()
    event_bookings = EventBooking.query.filter_by(user_id=current_user.id).order_by(EventBooking.created_at.desc()).all()
    
    # Calculate statistics
    total_bookings = len(bookings)
    total_event_bookings = len(event_bookings)
    total_spent = sum([b.total_price for b in bookings]) + sum([e.total_price for e in event_bookings])
    
    # Get recent bookings (last 3)
    recent_bookings = bookings[:3]
    
    # Format member join date
    join_date = current_user.id  # We'll use account creation date if available
    current_year = datetime.now().year
    join_date_display = f"{current_year - 1}"  # Assuming users joined last year
    
    return render_template('dashboard.html',
                         bookings=bookings,
                         event_bookings=event_bookings,
                         recent_bookings=recent_bookings,
                         total_bookings=total_bookings,
                         total_event_bookings=total_event_bookings,
                         total_spent=int(total_spent),
                         join_date=join_date_display)



@main_bp.route('/account/change_email', methods=['POST'])
@login_required
def change_email():
    new_email = request.form.get('new_email')
    if not new_email:
        flash('Please provide a new email address.', 'warning')
        return redirect(url_for('main.dashboard'))

    # Check if email already used
    if User.query.filter_by(email=new_email).first():
        flash('This email is already registered.', 'warning')
        return redirect(url_for('main.dashboard'))

    current_user.email = new_email
    db.session.commit()
    flash('Email address updated.', 'success')
    return redirect(url_for('main.dashboard'))


@main_bp.route('/account/change_password', methods=['POST'])
@login_required
def change_password():
    current_password = request.form.get('current_password')
    new_password = request.form.get('new_password')
    confirm_password = request.form.get('confirm_password')

    if not (current_password and new_password and confirm_password):
        flash('Please fill all password fields.', 'warning')
        return redirect(url_for('main.dashboard'))

    if not current_user.check_password(current_password):
        flash('Current password is incorrect.', 'danger')
        return redirect(url_for('main.dashboard'))

    if new_password != confirm_password:
        flash('New passwords do not match.', 'warning')
        return redirect(url_for('main.dashboard'))

    current_user.set_password(new_password)
    db.session.commit()
    flash('Password updated successfully.', 'success')
    return redirect(url_for('main.dashboard'))


@main_bp.route('/account/delete', methods=['POST'])
@login_required
def delete_account():
    confirm = request.form.get('confirm')
    if confirm != 'DELETE':
        flash('Please type DELETE to confirm account deletion.', 'warning')
        return redirect(url_for('main.dashboard'))

    user = User.query.get(current_user.id)
    logout_user()
    db.session.delete(user)
    db.session.commit()
    flash('Your account has been deleted.', 'info')
    return redirect(url_for('main.index'))
