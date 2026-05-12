from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Author(db.Model):
    __tablename__ = 'authors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)
    role = db.Column(db.String(200), default='Contributing Writer')
    description = db.Column(db.Text, default='')
    image_url = db.Column(db.String(500), default='')

    articles = db.relationship('Article', backref='author', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
            'role': self.role,
            'description': self.description,
            'image_url': self.image_url,
        }


class Article(db.Model):
    __tablename__ = 'articles'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(500), nullable=False)
    slug = db.Column(db.String(500), unique=True, nullable=False)
    synopsis = db.Column(db.Text, default='')
    content = db.Column(db.Text, default='')
    category = db.Column(db.String(100), nullable=False)  # cpus, gpus, laptops, desktops, pc-components, software-ai, coupons
    article_type = db.Column(db.String(50), nullable=False)  # news, review, best-pick, feature, deal, coupon
    author_id = db.Column(db.Integer, db.ForeignKey('authors.id'), nullable=True)
    published_date = db.Column(db.DateTime, default=datetime.utcnow)
    image_url = db.Column(db.String(500), default='')
    is_premium = db.Column(db.Boolean, default=False)
    subcategory = db.Column(db.String(100), default='')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'slug': self.slug,
            'synopsis': self.synopsis,
            'content': self.content,
            'category': self.category,
            'article_type': self.article_type,
            'author_id': self.author_id,
            'author_name': self.author.name if self.author else None,
            'published_date': self.published_date.isoformat() if self.published_date else None,
            'image_url': self.image_url,
            'is_premium': self.is_premium,
            'subcategory': self.subcategory,
        }


class TrendingTopic(db.Model):
    __tablename__ = 'trending_topics'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
        }
