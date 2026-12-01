SI-BMS V4.0 | ELEMENT-BASED BRIDGE MANAGEMENT
================================================
Versi pengembangan dari SI-BMS Georeferenced 3D Bridge.

MENJALANKAN
1. Ekstrak seluruh ZIP (jangan menjalankan dari dalam arsip).
2. Buka index.html di Chrome/Edge. Untuk GIS 3D, gunakan internet dan WebGL.
   Alternatif lebih stabil jika browser membatasi file lokal:
   - Buka terminal di folder ini, jalankan python -m http.server 8000
   - Buka http://localhost:8000 di browser.
   Ini server statis lokal, BUKAN backend database multiuser.
3. Buka menu 6. GIS 3D & Digital Twin. Pilih aset.
4. Jika pindah lokasi file/browser/origin, penyimpanan localStorage versi lama
   mungkin tidak ikut pindah. ZIP berisi data awal aplikasi, bukan data browser Anda.
   Cadangkan data lama sebelum mengganti versi. Pada origin yang sama, V4 memakai
   kunci penyimpanan lama tanpa menghapus data awal.

FITUR V4
- ID objek deterministik: bridge ID / tipe struktur / A-P-B / jenis / jumlah
  objek sejenis pada lokasi / nomor urut. Gelagar, batang rangka, komponen
  sandaran, kolom/kepala dipisah. Pelat, pelengkung, box girder, oprit dan
  perletakan yang belum rinci tetap objek skematis/grup. ID bukan IFC GUID.
- Model lokal: orbit, zoom, tampak atas/samping, filter lokasi, isolasi,
  exploded view, potongan memanjang (setengah lebar; tanpa penutup bidang potong).
  Exploded view dan potongan memanjang hanya pada viewer lokal; peta menjaga
  posisi geografis. Filter lokasi dan isolasi juga berlaku pada layer peta.
- Input temuan langsung melalui objek: pilih objek dari daftar/model/peta,
  isi klasifikasi BMS, kerusakan, tanggal, volume, S/R/K/F/P, penyebab dan foto.
  Masuk ke array defects yang sama dengan pemeriksaan rutin, detail, dan RAB.
  Koordinat XYZ 0 hanya placeholder tidak diukur; pin pada centroid skematis.
- Temuan lama: tidak diasosiasikan otomatis ke gelagar/batang tertentu.
  Pilih temuan dari daftar, konfirmasi tautan objek tunggal yang sesuai
  A/P/B dan klasifikasi. Temuan multi-lokasi tidak bisa ditautkan otomatis.
  Warna individu hanya untuk tautan eksplisit. Pin lama tetap indikatif.
- Snapshot inspeksi: pilih tanggal dan observasi untuk objek, lalu simpan.
  Snapshot menyalin temuan aktif saat tombol ditekan, tidak menghasilkan
  histori otomatis dari inspeksi lama. 'Tidak ada kerusakan teramati' dicatat
  terpisah dengan NK kosong; tidak mengubah penilaian BMS secara otomatis.
  Untuk mencatat kondisi pascaperbaikan, arsipkan snapshot sebelum mengubah/
  menghapus temuan aktif. Snapshot tidak terhapus ketika temuan aktif dihapus.
- Basis data: satu sumber data browser (localStorage) ditambah registri objek,
  tautan ID dan snapshot. Registri dibentuk saat aset dibuka di modul GIS.
  ID yang tidak cocok setelah perubahan topologi tetap tersimpan, tetapi
  temuan tidak diwariskan otomatis. Verifikasi ulang saat geometri berubah;
  perubahan geometri dengan jumlah komponen sama juga perlu dicek manual.
- Ekspor JSON seluruh inventaris, temuan, registri yang sudah dibentuk dan
  snapshot. CSV registri. JSON memuat data foto yang tersimpan; lindungi file.
  Ekspor adalah backup/pertukaran data, belum tersedia tombol impor kembali.
- Konverter SQLite (opsional):
    python export_sqlite.py SI-BMS-V4-database.json hasil.sqlite
  Python 3 standar, tidak perlu instal pustaka tambahan. SQLite adalah salinan
  relasional untuk analisis, bukan sumber data aktif atau database terpusat.
  Tabel: bridge, element, finding, snapshot, snapshot_finding, metadata.
  File tujuan harus belum ada. Dapat dibuka dengan DB Browser for SQLite.

BATASAN
- Model parametrik bukan BIM IFC/as-built dan bukan analisis struktural.
  Jumlah/dimensi dan konfigurasi beberapa objek masih asumsi. Verifikasi
  inventaris dan klasifikasi sebelum menggunakan data untuk keputusan teknis.
- Georeferensi tetap memakai koordinat awal/akhir dan DEM dari versi sebelumnya.
  Koordinat arah <1 m menahan penempatan model peta. Elevasi perlu survei.
- Tautan elemen tidak mengubah cara BMS lama menghitung NK jaringan/roll-up.
  Ketiadaan temuan tidak otomatis berarti aman. Tampilan lama yang menganggap
  tanpa temuan = NK 0 belum direvisi sepenuhnya.
- Belum ada import IFC, akses multiuser, server PostgreSQL/PostGIS, SHMS,
  model deteriorasi, RUL, risk scoring atau optimasi anggaran.
- localStorage memiliki batas kuota dan bukan backup permanen. Bila pesan
  gagal menyimpan muncul, segera ekspor JSON. Foto maksimal 1 MB per temuan V4.

PENGUJIAN
Pemeriksaan sintaks JavaScript lulus. Uji DOM Chromium dengan skrip lokal
inline, penyimpanan simulasi, jaringan eksternal diblokir: pemilihan aset,
registri ID, input temuan, NK S/R/K/F/P, snapshot, kontrol isolasi/exploded/
filter lokasi, serta ekspor JSON berhasil. Konversi SQLite dan integritas
foreign key diuji. Navigasi langsung file/HTTP dibatasi lingkungan uji;
peta online, WebGL, penyimpanan browser nyata, dan regresi seluruh modul lama
belum diuji end-to-end. Tidak ada data uji dimasukkan dalam paket aplikasi.
