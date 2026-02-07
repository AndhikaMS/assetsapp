from flask import render_template, request, redirect, url_for, flash
from app.models import db, KepalaLab
from app.routes import bp
from app.routes.main.dashboard import login_required

# --- LIST ---
@bp.route('/kepala-lab')
@login_required
def kepala_lab():
    all_kepala = KepalaLab.query.all()
    return render_template('kepala_lab.html', kepala_list=all_kepala)

# --- ADD ---
@bp.route('/kepala-lab/add', methods=['GET', 'POST'])
@login_required
def tambah_kepala_lab():
    if request.method == 'POST':
        nik = request.form['nik']
        nama = request.form['nama']
        periode = request.form['periode']
        
        # Check uniqueness of NIK
        if KepalaLab.query.filter_by(nik=nik).first():
            flash('NIK sudah ada!', 'danger')
            return redirect(url_for('main.tambah_kepala_lab'))
            
        is_active = 'is_active' in request.form

        if is_active:
            # Set all others to inactive
            KepalaLab.query.update({KepalaLab.is_active: False})
            
        new_kepala = KepalaLab(
            nik=nik,
            nama=nama, 
            periode=periode,
            is_active=is_active
        )
        db.session.add(new_kepala)
        db.session.commit()
        flash('Data Kepala Lab berhasil ditambahkan')
        return redirect(url_for('main.kepala_lab'))
    
    return render_template('add_kepala_lab.html')

# --- EDIT ---
@bp.route('/kepala-lab/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_kepala_lab(id):
    k = KepalaLab.query.get_or_404(id)
    if request.method == 'POST':
        k.nik = request.form['nik']
        k.nama = request.form['nama']
        k.periode = request.form['periode']
        
        is_active = 'is_active' in request.form
        if is_active:
            # Set all others to inactive
            KepalaLab.query.update({KepalaLab.is_active: False})
        k.is_active = is_active
        
        db.session.commit()
        flash('Data Kepala Lab berhasil diperbarui')
        return redirect(url_for('main.kepala_lab'))
    return render_template('edit_kepala_lab.html', kepala=k)

# --- DELETE ---
@bp.route('/kepala-lab/delete/<int:id>')
@login_required
def delete_kepala_lab(id):
    k = KepalaLab.query.get_or_404(id)
    db.session.delete(k)
    db.session.commit()
    flash('Data Kepala Lab berhasil dihapus')
    return redirect(url_for('main.kepala_lab'))
