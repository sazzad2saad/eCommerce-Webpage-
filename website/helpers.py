from functools import wraps
from flask import session, redirect, url_for, flash

from . import db
from .models import User


def get_cart():
    """Get cart from session"""
    return session.get('cart', {})


def save_cart(cart):
    """Save cart to session"""
    session['cart'] = cart


def admin_required(f):
    """Decorator to require admin privileges using SQLAlchemy models.

    Behaviour:
    - If no user is logged in (no 'user_id' in session) redirect to auth.login.
    - If the logged-in user is not an admin redirect to views.home with a flash.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = session.get('user_id')
        if not user_id:
            flash('Please login first', 'error')
            return redirect(url_for('auth.login'))

        # use the SQLAlchemy session to load the user
        user = db.session.get(User, user_id) if hasattr(db.session, 'get') else User.query.get(user_id)

        if not user or not getattr(user, 'is_admin', False):
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('views.home'))

        return f(*args, **kwargs)

    return decorated_function
