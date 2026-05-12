import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request, abort
from site_sim.models import db, Article, Author, TrendingTopic
from site_sim.env_routes import env_bp
from site_sim.seed_data import seed

# ---------------------------------------------------------------------------
# Category configuration
# ---------------------------------------------------------------------------

CATEGORIES = {
    'cpus': {'name': 'CPUs', 'description': 'CPU news, reviews and benchmarks...'},
    'gpus': {'name': 'GPUs', 'description': 'GPU and graphics card coverage...'},
    'laptops': {'name': 'Laptops', 'description': 'Laptop reviews and buying guides...'},
    'desktops': {'name': 'Desktops', 'description': 'Desktop PC reviews and guides...'},
    'pc-components': {'name': 'PC Components', 'description': 'Components including motherboards, RAM, cases...'},
    'software-ai': {'name': 'Software & AI', 'description': 'Software, AI, and machine learning coverage...'},
    'monitors': {'name': 'Monitors', 'description': 'Monitor reviews and buying guides...'},
    'storage': {'name': 'Storage', 'description': 'SSD and HDD reviews, news, and guides...'},
    'gaming': {'name': 'Gaming', 'description': 'Gaming hardware and peripherals...'},
}

SUBCATEGORIES = [
    '3D Printing', 'CPUs', 'Cooling', 'External HDDs', 'External SSDs',
    'GPUs', 'Gaming Headsets', 'Gaming Keyboards', 'Gaming Laptops',
    'Gaming Mice', 'Gaming Monitors', 'Gaming PCs', 'HDDs', 'Keyboards',
    'Laptops', 'Maker and STEM', 'Mechanical Keyboards', 'Mice', 'Monitors',
    'Motherboards', 'PC Building', 'PC Cases', 'PC Gaming', 'Portable Monitors',
    'Power Supplies', 'RAM', 'Routers', 'SSDs', 'Speakers', 'Webcams',
]

# ---------------------------------------------------------------------------
# Pagination helper
# ---------------------------------------------------------------------------

class Pagination:
    """Lightweight pagination wrapper around a list of items."""

    def __init__(self, items, page, per_page, total):
        self.items = items
        self.page = page
        self.per_page = per_page
        self.total = total
        self.pages = max(1, math.ceil(total / per_page))
        self.has_prev = page > 1
        self.has_next = page < self.pages


def paginate_query(query, page, per_page=10):
    """Execute *query* with LIMIT/OFFSET and return a Pagination object."""
    total = query.count()
    items = query.offset((page - 1) * per_page).limit(per_page).all()
    return Pagination(items=items, page=page, per_page=per_page, total=total)

# ---------------------------------------------------------------------------
# Application factory-ish setup
# ---------------------------------------------------------------------------

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/tomshardware.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(env_bp)

with app.app_context():
    db.create_all()
    if Article.query.count() == 0:
        seed()

# ---------------------------------------------------------------------------
# Context processor -- inject trending topics into every template
# ---------------------------------------------------------------------------

@app.context_processor
def inject_trending_topics():
    trending_topics = TrendingTopic.query.all()
    return dict(trending_topics=trending_topics)

# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """Homepage."""
    featured = (
        Article.query
        .filter_by(article_type='news')
        .order_by(Article.published_date.desc())
        .first()
    )

    news_stream = (
        Article.query
        .order_by(Article.published_date.desc())
        .limit(5)
        .all()
    )

    reviews = (
        Article.query
        .filter_by(article_type='review')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    best_picks = (
        Article.query
        .filter_by(article_type='best-pick')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    cpus = (
        Article.query
        .filter_by(category='cpus')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    gpus = (
        Article.query
        .filter_by(category='gpus')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    laptops = (
        Article.query
        .filter_by(category='laptops')
        .order_by(Article.published_date.desc())
        .limit(2)
        .all()
    )

    features = (
        Article.query
        .filter_by(article_type='feature')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    deals = (
        Article.query
        .filter_by(article_type='deal')
        .order_by(Article.published_date.desc())
        .limit(3)
        .all()
    )

    return render_template(
        'index.html',
        featured=featured,
        news_stream=news_stream,
        reviews=reviews,
        best_picks=best_picks,
        cpus=cpus,
        gpus=gpus,
        laptops=laptops,
        features=features,
        deals=deals,
    )


# ---- Type-based listing routes --------------------------------------------

@app.route('/news')
def news():
    page = request.args.get('page', 1, type=int)
    query = (
        Article.query
        .filter_by(article_type='news')
        .order_by(Article.published_date.desc())
    )
    pagination = paginate_query(query, page, per_page=10)
    return render_template(
        'listing.html',
        title='News',
        description='The latest technology news covering CPUs, GPUs, laptops, PC hardware, and more.',
        articles=pagination.items,
        pagination=pagination,
        explore_categories=SUBCATEGORIES,
    )


@app.route('/reviews')
def reviews():
    page = request.args.get('page', 1, type=int)
    query = (
        Article.query
        .filter_by(article_type='review')
        .order_by(Article.published_date.desc())
    )
    pagination = paginate_query(query, page, per_page=10)
    return render_template(
        'listing.html',
        title='Reviews',
        description='In-depth hardware reviews with benchmarks, testing, and expert analysis.',
        articles=pagination.items,
        pagination=pagination,
        explore_categories=SUBCATEGORIES,
    )


@app.route('/best-picks')
def best_picks():
    page = request.args.get('page', 1, type=int)
    query = (
        Article.query
        .filter_by(article_type='best-pick')
        .order_by(Article.published_date.desc())
    )
    pagination = paginate_query(query, page, per_page=10)
    return render_template(
        'listing.html',
        title='Best Picks',
        description='Our top product recommendations and buying guides for every budget.',
        articles=pagination.items,
        pagination=pagination,
        explore_categories=SUBCATEGORIES,
    )


# ---- Category-based listing routes ----------------------------------------

@app.route('/cpus')
def cpus():
    return _category_listing('cpus')


@app.route('/gpus')
def gpus():
    return _category_listing('gpus')


@app.route('/laptops')
def laptops():
    return _category_listing('laptops')


@app.route('/desktops')
def desktops():
    return _category_listing('desktops')


@app.route('/pc-components')
def pc_components():
    return _category_listing('pc-components')


@app.route('/software-ai')
def software_ai():
    return _category_listing('software-ai')


@app.route('/monitors')
def monitors():
    return _category_listing('monitors')


@app.route('/storage')
def storage():
    return _category_listing('storage')


@app.route('/gaming')
def gaming():
    return _category_listing('gaming')


def _category_listing(category_slug):
    """Shared logic for all category listing pages."""
    cat_info = CATEGORIES.get(category_slug)
    if cat_info is None:
        abort(404)

    page = request.args.get('page', 1, type=int)
    query = (
        Article.query
        .filter_by(category=category_slug)
        .order_by(Article.published_date.desc())
    )
    pagination = paginate_query(query, page, per_page=10)
    return render_template(
        'listing.html',
        title=cat_info['name'],
        description=cat_info['description'],
        articles=pagination.items,
        pagination=pagination,
        explore_categories=SUBCATEGORIES,
    )


# ---- Article detail -------------------------------------------------------

@app.route('/article/<slug>')
def article_detail(slug):
    article = Article.query.filter_by(slug=slug).first_or_404()
    related = (
        Article.query
        .filter(Article.category == article.category, Article.id != article.id)
        .order_by(Article.published_date.desc())
        .limit(4)
        .all()
    )
    return render_template('article.html', article=article, related=related)


# ---- Search ---------------------------------------------------------------

@app.route('/search')
def search():
    search_term = request.args.get('searchTerm', '').strip()
    type_filter = request.args.get('type', 'all').strip()
    sort = request.args.get('sort', 'relevant').strip()

    results = []
    if search_term:
        query = Article.query.filter(
            db.or_(
                Article.title.ilike(f'%{search_term}%'),
                Article.synopsis.ilike(f'%{search_term}%'),
            )
        )

        if type_filter and type_filter != 'all':
            query = query.filter_by(article_type=type_filter)

        if sort == 'newest':
            query = query.order_by(Article.published_date.desc())
        else:
            # Default "relevant" -- keep database ordering (matches are all relevant)
            query = query.order_by(Article.published_date.desc())

        results = query.all()

    return render_template(
        'search.html',
        search_term=search_term,
        type_filter=type_filter,
        sort=sort,
        results=results,
    )


# ---- Author page ----------------------------------------------------------

@app.route('/author/<slug>')
def author_detail(slug):
    author = Author.query.filter_by(slug=slug).first_or_404()
    page = request.args.get('page', 1, type=int)
    query = (
        Article.query
        .filter_by(author_id=author.id)
        .order_by(Article.published_date.desc())
    )
    pagination = paginate_query(query, page, per_page=10)
    return render_template(
        'author.html',
        author=author,
        articles=pagination.items,
        pagination=pagination,
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
