from flask import render_template, request, redirect, url_for, flash
from app.models import db, Category
from app.routes import bp
from app.routes.main.dashboard import login_required

@bp.route('/categories/add', methods=['GET', 'POST'])
@login_required
def tambah_kategori():
    if request.method == 'POST':
        nama_kategori = request.form['nama_kategori']
        
        # Check duplicate
        if Category.query.filter_by(nama_kategori=nama_kategori).first():
            flash('Category already exists')
        else:
            new_cat = Category(nama_kategori=nama_kategori)
            db.session.add(new_cat)
            db.session.commit()
            flash('Category added successfully')
            return redirect(url_for('main.categories'))
            
    return render_template('add_category.html')
