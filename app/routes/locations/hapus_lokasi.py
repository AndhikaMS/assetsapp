from flask import redirect, url_for, flash
from app.models import db, Location
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/locations/delete/<int:id>')
@login_required
def delete_location(id):
    loc = Location.query.get_or_404(id)
    # Check if used
    if loc.assets:
        flash('Cannot delete location because it has assets assigned.')
    else:
        db.session.delete(loc)
        db.session.commit()
        flash('Location deleted successfully')
    return redirect(url_for('main.locations'))
