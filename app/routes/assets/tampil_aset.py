from flask import render_template, request
from app.models import Asset, Location, Category
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/assets', methods=['GET'])
@login_required
def assets():
    # Filters
    loc_id = request.args.get('location')
    cat_id = request.args.get('category')
    
    query = Asset.query
    if loc_id:
        query = query.filter_by(lokasi_id=loc_id)
    if cat_id:
        query = query.filter_by(kategori_id=cat_id)
        
    all_assets = query.order_by(Asset.id.desc()).all()
    locations = Location.query.all()
    categories = Category.query.all()
    
    return render_template('assets.html', assets=all_assets, locations=locations, categories=categories)
