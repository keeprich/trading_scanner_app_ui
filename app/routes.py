from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from functools import wraps
from app import db
from app.models import User, BlogPost
from app.forms import RegistrationForm, LoginForm, BlogPostForm

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
main_bp = Blueprint('main', __name__)

# Admin-only decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('You do not have access to this page.', 'error')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! You can now login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html', form=form)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html', form=form)

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))

@main_bp.route('/')
def index():
    return render_template('home.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/blog')
def blog():
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', None)
    
    # Query based on category filter
    if category:
        posts = BlogPost.query.filter_by(category=category).order_by(BlogPost.created_at.desc()).paginate(page=page, per_page=6)
    else:
        posts = BlogPost.query.order_by(BlogPost.created_at.desc()).paginate(page=page, per_page=6)
    
    # Get featured post (only show if not filtering by category)
    featured_post = None
    if not category:
        featured_post = BlogPost.query.filter_by(featured=True).order_by(BlogPost.created_at.desc()).first()
    
    return render_template('blog.html', posts=posts, featured_post=featured_post, category=category)

# Admin Routes
@main_bp.route('/admin')
@login_required
@admin_required
def admin_dashboard():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template('admin/dashboard.html', posts=posts)

@main_bp.route('/admin/blog/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_blog_post():
    form = BlogPostForm()
    if form.validate_on_submit():
        post = BlogPost(
            title=form.title.data,
            category=form.category.data,
            author=form.author.data,
            content=form.content.data,
            excerpt=form.excerpt.data,
            read_time=form.read_time.data,
            featured=form.featured.data
        )
        db.session.add(post)
        db.session.commit()
        flash('Blog post created successfully!', 'success')
        return redirect(url_for('main.admin_dashboard'))
    return render_template('admin/blog_form.html', form=form, title='Add New Blog Post')

@main_bp.route('/admin/blog/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_blog_post(id):
    post = BlogPost.query.get_or_404(id)
    form = BlogPostForm()
    if form.validate_on_submit():
        post.title = form.title.data
        post.category = form.category.data
        post.author = form.author.data
        post.content = form.content.data
        post.excerpt = form.excerpt.data
        post.read_time = form.read_time.data
        post.featured = form.featured.data
        db.session.commit()
        flash('Blog post updated successfully!', 'success')
        return redirect(url_for('main.admin_dashboard'))
    elif request.method == 'GET':
        form.title.data = post.title
        form.category.data = post.category
        form.author.data = post.author
        form.content.data = post.content
        form.excerpt.data = post.excerpt
        form.read_time.data = post.read_time
        form.featured.data = post.featured
    return render_template('admin/blog_form.html', form=form, title='Edit Blog Post', post=post)

@main_bp.route('/admin/blog/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_blog_post(id):
    post = BlogPost.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    flash('Blog post deleted successfully!', 'success')
    return redirect(url_for('main.admin_dashboard'))

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Handle contact form submission
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('main.contact'))
    return render_template('contact.html')

@main_bp.route('/api/scanner')
@login_required
def get_scanner_data():
    # Simulated trading scanner data
    mock_data = {
        'stocks': [
            {'symbol': 'AAPL', 'price': 182.50, 'change': '+2.35%', 'signal': 'BUY'},
            {'symbol': 'MSFT', 'price': 378.91, 'change': '-1.20%', 'signal': 'HOLD'},
            {'symbol': 'GOOGL', 'price': 142.80, 'change': '+3.10%', 'signal': 'BUY'},
            {'symbol': 'TSLA', 'price': 245.60, 'change': '-2.50%', 'signal': 'SELL'},
            {'symbol': 'NVDA', 'price': 875.45, 'change': '+5.20%', 'signal': 'BUY'},
        ]
    }
    return mock_data
