from flask import Blueprint, request, jsonify
from .models import db, Article, Author, TrendingTopic
from datetime import datetime
import re

env_bp = Blueprint('env', __name__, url_prefix='/_env')


@env_bp.route('/reset', methods=['POST'])
def reset():
    db.drop_all()
    db.create_all()
    from .seed_data import seed
    seed()
    return jsonify({'status': 'ok', 'message': 'Database reset to seed state'})


@env_bp.route('/state', methods=['GET'])
def state():
    return jsonify({
        'articles': Article.query.count(),
        'authors': Author.query.count(),
        'trending_topics': TrendingTopic.query.count(),
        'categories': db.session.query(Article.category).distinct().all(),
    })


@env_bp.route('/article/create', methods=['POST'])
def create_article():
    data = request.get_json()
    slug = re.sub(r'[^a-z0-9]+', '-', data['title'].lower()).strip('-')
    article = Article(
        title=data['title'],
        slug=slug,
        synopsis=data.get('synopsis', ''),
        content=data.get('content', ''),
        category=data.get('category', 'news'),
        article_type=data.get('article_type', 'news'),
        author_id=data.get('author_id'),
        published_date=datetime.utcnow(),
        is_premium=data.get('is_premium', False),
        subcategory=data.get('subcategory', ''),
    )
    db.session.add(article)
    db.session.commit()
    return jsonify(article.to_dict()), 201


@env_bp.route('/article/<int:article_id>/delete', methods=['DELETE', 'POST'])
def delete_article(article_id):
    article = Article.query.get_or_404(article_id)
    db.session.delete(article)
    db.session.commit()
    return jsonify({'status': 'ok', 'message': f'Article {article_id} deleted'})
