from flask import render_template, session, redirect, url_for
from app.models import Asset, Location
from app.routes import bp
from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/')
@login_required
def dashboard():
    total_assets = Asset.query.count()
    total_labs = Location.query.count()
    
    # Active vs Broken
    good_assets = Asset.query.filter(Asset.kondisi == 'Baik').count()
    broken_assets = Asset.query.filter(Asset.kondisi != 'Baik').count()
    
    # Recent Assets (Limit 5)
    recent_assets = Asset.query.order_by(Asset.created_at.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                           total_assets=total_assets, 
                           total_labs=total_labs, 
                           good_assets=good_assets, 
                           broken_assets=broken_assets,
                           recent_assets=recent_assets)
