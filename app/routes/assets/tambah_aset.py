from flask import render_template, request, redirect, url_for, flash, current_app
from app.models import db, Asset, Location, Category, Prodi, KodeLokasi, KodeBarang
from app.routes import bp
from app.routes.main.dashboard import login_required
import qrcode
import os

@bp.route('/assets/create', methods=['GET', 'POST'])
@login_required
def create_asset():
    if request.method == 'POST':
        nama_aset = request.form['nama_aset']
        kategori_id = request.form['kategori_id']
        prodi_id = request.form['prodi_id']
        lokasi_id = request.form['lokasi_id']
        deskripsi = request.form['deskripsi']
        kondisi = request.form['kondisi']
        
        # New Codification Inputs
        c_yayasan = request.form['code_yayasan'] # 4
        c_rektorat = request.form['code_rektorat'] # 2
        c_fakultas = request.form['code_fakultas'] # 2
        
        # Get Prodi Code Component
        prodi = Prodi.query.get(prodi_id)
        c_prodi = prodi.kode_aset # Use kode_aset from master data
        c_lokasi = request.form['code_lokasi'] # 2
        
        c_gol = request.form['code_golongan'] # 2
        c_bid = request.form['code_bidang'] # 2
        c_kel = request.form['code_kelompok'] # 2
        c_sub = request.form['code_subkel'] # 2
        c_tahun = request.form['code_tahun'] # 4
        c_urut_lok = request.form['code_urutan_lok'] # 1
        c_no_urut = request.form['code_nomor_urut'] # 2
        
        # Construct Final Code
        final_code = f"{c_yayasan} {c_rektorat} {c_fakultas} {c_prodi} {c_lokasi} {c_gol} {c_bid} {c_kel} {c_sub} {c_tahun} {c_urut_lok}{c_no_urut}"
        
        # 1. Create KodeLokasi
        new_kl = KodeLokasi(
            yayasan=c_yayasan,
            rektorat=c_rektorat,
            fakultas=c_fakultas,
            prodi_id=prodi_id,
            ruangan=c_lokasi
        )
        db.session.add(new_kl)
        db.session.flush()

        # 2. Create KodeBarang
        loc_for_urut = Location.query.filter_by(kode_aset=c_urut_lok).first()
        l_id_urut = loc_for_urut.id if loc_for_urut else None

        new_kb = KodeBarang(
            golongan=c_gol,
            bidang=c_bid,
            kelompok=c_kel,
            subkelompok=c_sub,
            tahun_pengadaan=c_tahun,
            urutan_ruangan_id=l_id_urut,
            nomor_urut=c_no_urut
        )
        db.session.add(new_kb)
        db.session.flush()

        # 3. Create Asset
        new_asset = Asset(
            kode_aset=final_code, 
            nama_aset=nama_aset,
            kategori_id=kategori_id,
            lokasi_id=lokasi_id,
            prodi_id=prodi_id,
            kode_lokasi_id=new_kl.id,
            kode_barang_id=new_kb.id,
            deskripsi=deskripsi,
            kondisi=kondisi,
            tahun_pengadaan=int(c_tahun)
        )
        db.session.add(new_asset)
        db.session.commit()
        
        # 4. Generate QR Code with detailed info
        qr_content = f"Kode Aset : {final_code}\nNama Aset : {nama_aset}\nDeskripsi Aset : {deskripsi}"
        qr = qrcode.make(qr_content)
        
        qr_filename = f"asset_{new_asset.id}.png"
        qr_path = os.path.join(current_app.root_path, 'static', 'qrcodes', qr_filename)
        qr.save(qr_path)
        
        # Save relative path to DB
        new_asset.qr_code_path = f"qrcodes/{qr_filename}"
        db.session.commit()
        
        flash(f'Asset created successfully. Code: {final_code}')
        return redirect(url_for('main.assets'))
        
    locations = Location.query.all()
    categories = Category.query.all()
    prodis = Prodi.query.all()
    return render_template('asset_form.html', locations=locations, categories=categories, prodis=prodis)
