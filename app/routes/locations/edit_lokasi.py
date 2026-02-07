from flask import render_template, request, redirect, url_for, flash
from app.models import db, Location
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/locations/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_location(id):
    loc = Location.query.get_or_404(id)
    if request.method == 'POST':
        loc.kode_lab = request.form['kode_lab']
        loc.nama_lab = request.form['nama_lab']
        loc.kapasitas = request.form['kapasitas']
        loc.kode_aset = request.form['kode_aset']
        db.session.commit()
        flash('Location updated successfully')
        return redirect(url_for('main.locations'))
    return render_template('edit_location.html', loc=loc)
