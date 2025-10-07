from flask import Blueprint, render_template
from .helpers import admin_required

views = Blueprint('views', __name__)

@views.route('/')
def home():
    return render_template('index.html')

@views.route('/cart')
def cart():
    return render_template('cart.html')

@views.route('/checkout')
def checkout():
    return render_template('checkout.html')

@views.route('/orders')
def orders():
    return render_template('orders.html')

@views.route('/products')
def products():
    return render_template('products.html')

@views.route('/product/<int:product_id>')
def product_detail(product_id):
    return render_template('product_detail.html', product_id=product_id)

## admin routes

@views.route('/admin')
@admin_required
def admin_dashboard():
    return render_template('admin/dashboard.html')

@views.route('/admin/products')
@admin_required
def admin_products():
    return render_template('admin/products.html')

@views.route('/admin/orders')
@admin_required
def admin_orders():
    return render_template('admin/orders.html')

@views.route('/admin/products/add')
@admin_required
def admin_add_product():
    return render_template('admin/add_product.html')

@views.route('/admin/products/edit/<int:product_id>')
@admin_required
def admin_edit_product(product_id):
    return render_template('admin/edit_product.html', product_id=product_id)

@views.route('/admin/products/delete/<int:product_id>')
@admin_required
def admin_delete_product(product_id):
    return render_template('admin/delete_product.html', product_id=product_id)

## error handlers

@views.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@views.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500
