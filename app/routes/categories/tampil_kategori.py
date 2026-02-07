from flask import render_template
from app.models import Category
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/categories', methods=['GET'])
@login_required
def categories():
    all_categories = Category.query.all()
    return render_template('categories.html', categories=all_categories)
