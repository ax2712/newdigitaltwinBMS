SI-BMS V5.0 — Inventarisasi A.3 & Estimasi Umur Layan
======================================================
Basis: SI-BMS V4 Element Based. Seluruh modul lama disertakan.

JALANKAN
Ekstrak ZIP. Buka index.html di Chrome/Edge. Internet diperlukan untuk
Tailwind/Leaflet/Chart.js dan peta online. Cadangkan data lama menggunakan
Ekspor JSON di GIS 3D sebelum mengganti lokasi file/browser; penyimpanan
localStorage tidak otomatis berpindah. Aplikasi masih prototipe lokal.

INVENTARISASI
Menu 1 > Lampiran A.1 > Bagian ke-3 / ke-4. Kolom TBA, BHN, SBA,
TIPE fondasi/pilon, KJP dan jenis sandaran tersedia sebagai dropdown
kode + uraian sesuai gambar Tabel A.3 yang diberikan. Tipe lintasan
sudah ada pada form. C2 bersifat opsional dan disimpan terpisah dari C1
untuk mencegah ambiguitas kode yang sama. KJP dibedakan kepala dan pilar
berdasarkan nama lokasi; gunakan nama Kepala Jbt. A1/A2 atau PILAR P1 dst.
Kode warisan yang di luar daftar dipertahankan dengan tanda verifikasi.
Kode L4 bukan bagian dari gambar A.3 dan tetap memakai isian lama.
Tombol lengkapi baris menambahkan baris kosong sesuai jumlah bentang
serta asumsi konfigurasi dua kepala dan n-1 pilar. Tidak menimpa data
lama. Jangan anggap data awal aplikasi sebagai hasil survei terverifikasi.
Peta dan model 3D tetap menggunakan konfigurasi parametrik V4; kode
inventaris terperinci belum otomatis membentuk geometri per bentang.

UMUR LAYAN
Menu 1 > Estimasi umur ekuivalen & sisa umur layan. Isi umur rencana,
NK Level 1, tanggal, status verifikasi dan sumber (laporan, dokumen desain,
atau asumsi). Klik Simpan & hitung. Tidak ada umur rencana atau NK default.
Gunakan NK maksimum temuan hanya untuk simulasi. Tidak ada temuan bukan
bukti NK 0. Penilaian Level 1 lama tidak diubah oleh modul ini.
Rumus: NK=5-[(100-100Y/N)/4.66]^(1/1.9051).
EA=N*(1-4.66*(5-NK)^1.9051/100); RUL=N-EA.
EA dibatasi [0,N]; pada NK 0 pembulatan koefisien menyebabkan EA sangat
kecil dan mendekati 0. Waktu ke NK 3=max(0,EA(NK3)-EA saat ini).
Umur kronologis=selisih tahun survei dan tahun bangun bila valid.
Estimasi merujuk tanggal pemeriksaan yang diinput (bukan tanggal buka app).
Hasil, sumber, dan status simulasi masuk ke cetak inventarisasi dan
ikut ekspor JSON lengkap (bridges[].serviceLifeV5). Konverter SQLite V4
tidak mengekstrak kolom V5 menjadi tabel khusus.

ACUAN
Direktorat Jenderal Bina Marga. Pedoman Perencanaan dan Pemrograman
Penanganan Jembatan 2025, Subpasal 5.5.3.1, Persamaan (1), Gambar 4,
halaman tercetak 26-27 dari 53.
https://binamarga.pu.go.id/uploads/files/2087/05PBM2025-Pedoman-Perencanaan-dan-Pemrograman-Penanganan-Jembatan.pdf
Model tipikal tanpa penanganan efektif, bukan jaminan umur aktual.
NK 4/5 memerlukan evaluasi/tindakan segera. Jangan menunda berdasarkan RUL.

UJI
Chromium headless, penyimpanan disimulasikan dan CDN diblokir:
- katalog kode, penggantian aset, penyimpanan C2, penambahan baris tanpa
  duplikasi, perhitungan N=50 NK=3 (8.73 tahun), batas NK=0 dan NK=5,
  cetak ringkasan, pembukaan viewer V4.
- Peta online dan WebGL serta regresi penuh semua modul belum diuji.
