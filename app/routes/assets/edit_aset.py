from flask import render_template, request, redirect, url_for, flash, current_app
from app.models import db, Asset, Location, Category, Prodi, KodeLokasi, KodeBarang
from app.routes import bp
from app.routes.main.dashboard import login_required
import qrcode
import os

@bp.route('/assets/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_asset(id):
    asset = Asset.query.get_or_404(id)
    if request.method == 'POST':
        # New Codification Inputs
        c_yayasan = request.form['code_yayasan'] 
        c_rektorat = request.form['code_rektorat'] 
        c_fakultas = request.form['code_fakultas'] 
        
        # Prodi Logic
        prodi_id = request.form['prodi_id']
        prodi = Prodi.query.get(prodi_id)
        c_prodi = prodi.kode_aset # Use kode_aset from master data
        
        c_lokasi = request.form['code_lokasi'] 
        
        c_gol = request.form['code_golongan'] 
        c_bid = request.form['code_bidang'] 
        c_kel = request.form['code_kelompok'] 
        c_sub = request.form['code_subkel'] 
        c_tahun = request.form['code_tahun'] 
        c_urut_lok = request.form['code_urutan_lok'] 
        c_no_urut = request.form['code_nomor_urut']
        
        # Construct Final Code
        final_code = f"{c_yayasan} {c_rektorat} {c_fakultas} {c_prodi} {c_lokasi} {c_gol} {c_bid} {c_kel} {c_sub} {c_tahun} {c_urut_lok}{c_no_urut}"

        # Update or Create KodeLokasi
        if not asset.kode_lokasi:
            kl = KodeLokasi()
            db.session.add(kl)
            asset.kode_lokasi = kl
        
        asset.kode_lokasi.yayasan = c_yayasan
        asset.kode_lokasi.rektorat = c_rektorat
        asset.kode_lokasi.fakultas = c_fakultas
        asset.kode_lokasi.prodi_id = prodi_id
        asset.kode_lokasi.ruangan = c_lokasi
        
        # Update or Create KodeBarang
        if not asset.kode_barang:
            kb = KodeBarang()
            db.session.add(kb)
            asset.kode_barang = kb
            
        loc_for_urut = Location.query.filter_by(kode_aset=c_urut_lok).first()
        asset.kode_barang.golongan = c_gol
        asset.kode_barang.bidang = c_bid
        asset.kode_barang.kelompok = c_kel
        asset.kode_barang.subkelompok = c_sub
        asset.kode_barang.tahun_pengadaan = c_tahun
        asset.kode_barang.urutan_ruangan_id = loc_for_urut.id if loc_for_urut else None
        asset.kode_barang.nomor_urut = c_no_urut

        asset.kode_aset = final_code
        asset.nama_aset = request.form['nama_aset']
        asset.kategori_id = request.form['kategori_id']
        asset.prodi_id = prodi_id
        asset.lokasi_id = request.form['lokasi_id']
        asset.deskripsi = request.form['deskripsi']
        asset.kondisi = request.form['kondisi']
        asset.tahun_pengadaan = int(c_tahun)
        
        # Regenerate QR Code
        qr_content = f"Kode Aset : {final_code}\nNama Aset : {asset.nama_aset}\nDeskripsi Aset : {asset.deskripsi}"
        qr = qrcode.make(qr_content)
        qr_filename = f"asset_{asset.id}.png"
        qr_path = os.path.join(current_app.root_path, 'static', 'qrcodes', qr_filename)
        qr.save(qr_path)
        asset.qr_code_path = f"qrcodes/{qr_filename}"
        
        db.session.commit()
        flash('Asset updated successfully')
        return redirect(url_for('main.assets'))
    
    locations = Location.query.all()
    categories = Category.query.all()
    prodis = Prodi.query.all()
    
    # Pre-fill form from separate tables
    components = {}
    if asset.kode_lokasi:
        kl = asset.kode_lokasi
        components.update({
            'yayasan': kl.yayasan,
            'rektorat': kl.rektorat,
            'fakultas': kl.fakultas,
            'prodi': kl.prodi.kode_aset if kl.prodi else '',
            'lokasi': kl.ruangan
        })
    
    if asset.kode_barang:
        kb = asset.kode_barang
        components.update({
            'golongan': kb.golongan,
            'bidang': kb.bidang,
            'kelompok': kb.kelompok,
            'subkel': kb.subkelompok,
            'tahun': kb.tahun_pengadaan,
            'urutan_lok': kb.location.kode_aset if kb.location else '',
            'nomor_urut': kb.nomor_urut
        })
    elif asset.kode_aset:
        # Fallback to parsing if tables are empty
        try:
            parts = asset.kode_aset.split(' ')
            if len(parts) >= 11:
                components = {
                    'yayasan': parts[0],
                    'rektorat': parts[1],
                    'fakultas': parts[2],
                    'prodi': parts[3],
                    'lokasi': parts[4],
                    'golongan': parts[5],
                    'bidang': parts[6],
                    'kelompok': parts[7],
                    'subkel': parts[8],
                    'tahun': parts[9],
                    'urutan_lok': parts[10][0] if len(parts[10]) > 0 else '',
                    'nomor_urut': parts[10][1:] if len(parts[10]) > 1 else ''
                }
        except Exception as e:
            print(f"Error parsing code: {e}")

    return render_template('edit_asset.html', asset=asset, locations=locations, categories=categories, prodis=prodis, components=components)
