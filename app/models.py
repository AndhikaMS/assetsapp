from datetime import datetime
from app import db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='admin')

class KepalaLab(db.Model):
    __tablename__ = 'kepala_lab'
    id = db.Column(db.Integer, primary_key=True)
    nik = db.Column(db.String(20), unique=True, nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    periode = db.Column(db.String(50), nullable=False)
    is_active = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return self.nama

class AsistenLab(db.Model):
    __tablename__ = 'asisten_lab'
    id = db.Column(db.Integer, primary_key=True)
    kode_asisten = db.Column(db.String(20), unique=True, nullable=False)
    nama = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return self.nama

class Prodi(db.Model):
    __tablename__ = 'prodi'
    id = db.Column(db.Integer, primary_key=True)
    kode_aset = db.Column(db.String(20), nullable=False)
    kode_prodi = db.Column(db.String(20), unique=True, nullable=False)
    nama_prodi = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return self.nama_prodi

class Location(db.Model):
    __tablename__ = 'locations'
    id = db.Column(db.Integer, primary_key=True)
    nama_lab = db.Column(db.String(50), nullable=False)
    kode_aset = db.Column(db.String(20), nullable=True) # Manually entered code (e.g. 1, 2)
    kode_lab = db.Column(db.String(20), unique=True)
    kapasitas = db.Column(db.Integer)
    
    # Relationship
    assets = db.relationship('Asset', backref='location', lazy=True)

    def __repr__(self):
        return self.nama_lab

class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    nama_kategori = db.Column(db.String(50), nullable=False, unique=True)
    
    # Relationship
    assets = db.relationship('Asset', backref='category', lazy=True)

class KodeLokasi(db.Model):
    __tablename__ = 'kode_lokasi'
    id = db.Column(db.Integer, primary_key=True)
    yayasan = db.Column(db.String(4))
    rektorat = db.Column(db.String(2))
    fakultas = db.Column(db.String(2))
    prodi_id = db.Column(db.Integer, db.ForeignKey('prodi.id'))
    ruangan = db.Column(db.String(2))
    
    # Relationship
    prodi = db.relationship('Prodi', backref='kode_lokasi_refs', lazy=True)

class KodeBarang(db.Model):
    __tablename__ = 'kode_barang'
    id = db.Column(db.Integer, primary_key=True)
    golongan = db.Column(db.String(2))
    bidang = db.Column(db.String(2))
    kelompok = db.Column(db.String(2))
    subkelompok = db.Column(db.String(2))
    tahun_pengadaan = db.Column(db.String(4))
    urutan_ruangan_id = db.Column(db.Integer, db.ForeignKey('locations.id'))
    nomor_urut = db.Column(db.String(2))
    
    # Relationship
    location = db.relationship('Location', backref='kode_barang_refs', lazy=True)

class Asset(db.Model):
    __tablename__ = 'assets'
    id = db.Column(db.Integer, primary_key=True)
    kode_aset = db.Column(db.String(50), unique=True, nullable=False)
    nama_aset = db.Column(db.String(100), nullable=False)
    kategori_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    lokasi_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    prodi_id = db.Column(db.Integer, db.ForeignKey('prodi.id'), nullable=True) 
    
    # New separate code tables
    kode_lokasi_id = db.Column(db.Integer, db.ForeignKey('kode_lokasi.id'), nullable=True)
    kode_barang_id = db.Column(db.Integer, db.ForeignKey('kode_barang.id'), nullable=True)
    
    deskripsi = db.Column(db.Text)
    kondisi = db.Column(db.String(20)) 
    tahun_pengadaan = db.Column(db.Integer)
    qr_code_path = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    prodi = db.relationship('Prodi', backref='assets', lazy=True)
    kode_lokasi = db.relationship('KodeLokasi', backref='asset', lazy=True)
    kode_barang = db.relationship('KodeBarang', backref='asset', lazy=True)
