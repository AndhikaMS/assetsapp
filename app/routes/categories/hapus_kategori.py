from flask import redirect, url_for, flash
from app.models import db, Category
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/categories/delete/<int:id>')
@login_required
def delete_category(id):
    cat = Category.query.get_or_404(id)
    if cat.assets:
        flash('Cannot delete category because it has assets assigned.')
    else:
        db.session.delete(cat)
        db.session.commit()
        flash('Category deleted successfully')
    return redirect(url_for('main.categories'))
