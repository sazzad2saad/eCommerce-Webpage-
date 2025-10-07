#imports
from flask import Flask, flash, redirect, render_template, request, session
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session
import os
from sqlalchemy import or_

# module-level DB so models can import it
db = SQLAlchemy()

def create_app():

    #app config
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'secret_key'

    # Configure session to use filesystem (instead of signed cookies)
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_TYPE"] = "filesystem"
    Session(app)

    #database

    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL','sqlite:///db.sqlite')
    # initialize the module-level db with this app
    db.init_app(app)

    from .views import views
    from .auth import auth
    from .models import User, product, orders, order_items

    def init_db():
        # create tables
        db.create_all()

        # add sample products if none exist
        if product.query.first() is None:
            sample_products = [
                product(name='Product 1', description='Description for product 1', price=10.99),
                product(name='Product 2', description='Description for product 2', price=15.49),
                product(name='Product 3', description='Description for product 3', price=7.99)
            ]
            db.session.bulk_save_objects(sample_products)
            db.session.commit()

        # ensure admin user exists
        if not User.query.filter(or_(User.username == 'admin', User.email == 'admin@techshop.com')).first():
            admin = User(username='admin', email='admin@techshop.com', is_admin=True)
            # set a default password - consider changing this in production
            admin.set_password('Admin.pass')
            db.session.add(admin)
            db.session.commit()
    
    with app.app_context():
        init_db()


    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')
    
    # make some helper values available to all templates
    @app.context_processor
    def inject_template_globals():
        cart = session.get('cart', {})
        cart_count = sum(item.get('quantity', 0) for item in cart.values()) if isinstance(cart, dict) else 0
        return {
            'cart_count': cart_count,
            'is_admin': session.get('is_admin', False)
        }
    
    return app
