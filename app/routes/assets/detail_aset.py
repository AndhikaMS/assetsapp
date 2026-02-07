from flask import render_template
from app.models import Asset
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/assets/detail/<int:id>', methods=['GET'])
@login_required
def detail_asset(id):
    asset = Asset.query.get_or_404(id)
    return render_template('detail_asset.html', asset=asset)
