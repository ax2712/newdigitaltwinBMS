SI-BMS — GIS 3D & MODEL JEMBATAN TEREFERENSI
========================================

CARA MENJALANKAN
1. Ekstrak seluruh isi ZIP ke folder yang sama. Jangan hanya membuka index.html dari dalam ZIP.
2. Gunakan Chrome/Edge/Firefox terbaru, dengan koneksi internet dan WebGL aktif.
3. Buka index.html. Untuk kompatibilitas yang lebih baik, jalankan server lokal
   dari folder ini: python -m http.server 8000
   Lalu buka http://localhost:8000/index.html.
4. Pilih tab "6. GIS 3D & Digital Twin".
5. Pilih aset dari daftar atau dari pemilih jembatan aktif. Gunakan tab inventarisasi
   untuk mengubah panjang, lebar, tipe, jumlah bentang, data A.5/A.6, koordinat.
   Nilai kondisi mengikuti temuan dan S/R/K/F/P di pemeriksaan detail.

KONTROL
- GIS: fokus jembatan, semua aset, medan 3D/2D, navigasi dan rotasi MapLibre.
  Klik titik tengah aset untuk memilih, klik titik ujung untuk membaca koordinat.
  Pada Fokus jembatan, model 3D lengkap ditampilkan dalam custom layer WebGL pada peta.
  Klik permukaan model untuk memilih elemen di inspektor. Filter elemen berlaku pada
  kedua viewer. Gunakan centang Model 3D untuk menyembunyikan/menampilkan struktur.
  Koreksi elevasi (m) bersifat visual, tidak mengubah data inventaris.
  Semua aset menampilkan titik/garis jaringan; mesh detail hanya aset aktif dalam Fokus.
- Model 3D: drag untuk orbit, scroll atau tombol +/- untuk zoom, reset, atas, samping.
  Klik elemen atau pin/daftar temuan; tombol Fokus temuan memperbesar area terpilih.
- Elemen berwarna sesuai NK maksimum temuan yang dapat diasosiasikan, bukan
  nilai kondisi lengkap hasil inspeksi setiap elemen; abu-abu = tanpa temuan terpetakan.

DATA & ASUMSI
- Menggunakan tiga data awal aplikasi: KALI PAY, Kali Progo Srandakan, Kali Pemali.
  Tidak menambah atau memverifikasi data lapangan. Data yang tersimpan di browser lama
  mungkin tidak ikut terbawa saat folder/origin berubah. Kunci penyimpanan lama dipertahankan.
- Jarak geodesik dan azimut dihitung dari dua titik inventaris (WGS84 diasumsikan).
  Jarak lurus dan panjang struktur berbeda; selisih >5% ditandai untuk verifikasi.
- Model panjang total, jumlah bentang, lebar lantai/trotoar berasal dari inventaris.
  Panjang tiap bentang menggunakan tabel A.5/A.6 hanya bila lengkap/konsisten;
  jika tidak, dibagi merata. Jumlah gelagar memakai baris terkait jika tersedia.
  Lebar per bentang, skew, radius, pelebaran, detail fondasi tidak direkonstruksi.
  Rangka, gelagar, abutmen, pilar, perletakan, siar muai dan oprit adalah geometri ilustratif.
- Pin kerusakan memakai A/P/B, atau jika kosong, teks lokasi. X/Y/Z ditampilkan sebagai
  atribut, tidak dikonversi menjadi posisi metrik. Temuan yang tidak dapat dipetakan tetap ada di daftar.
- GIS menggunakan MapLibre GL JS 4.7.1, raster OpenStreetMap dan DEM Terrarium Mapzen/AWS.
  Mesh struktur yang sama dengan viewer lokal ditransformasikan ke Web Mercator
  berdasarkan titik tengah dan arah pangkal-ujung, dengan skala meter inventaris.
  Panjang tidak dipaksa mengikuti jarak koordinat; selisih dapat terlihat di ujung.
  Bila titik berjarak <1 m (misalnya Kali Pay pada data awal), model di peta ditahan.
  Elevasi dek indikatif = maksimum DEM kedua ujung + 0,5 m + koreksi pengguna;
  jika DEM belum lengkap, memakai tinggi lokal inventaris + koreksi pengguna.
  Elevasi tersebut bukan hasil survei; tidak untuk analisis hidraulik/struktur.
  Ketersediaan sumber eksternal, internet dan WebGL diperlukan. Tanpa itu modul
  menampilkan grid koordinat dan model 3D lokal tetap tersedia; CSS/CDN aplikasi lama
  juga memerlukan internet agar UI tampil sepenuhnya. Penggunaan produksi perlu tile provider
  yang sesuai kebijakan, SLA, dan skala pemakaian.
- Ini prototipe representasi digital/digital shadow berbasis data BMS, bukan digital twin
  real-time, bukan IFC/as-built atau model untuk analisis struktur. Untuk level tersebut
  diperlukan survei geometri/elevasi, data as-built, ID elemen unik, database dan sensor.

PENGUJIAN REVISI GEOREFERENSI
- Sintaks JavaScript diperiksa dengan Node.js.
- Uji Chromium dengan API peta/WebGL simulasi dan DOM lokal: pergantian Kali Progo
  Srandakan dan Kali Pemali, pembuatan mesh dan matriks transformasi, kontrol visibilitas,
  koreksi elevasi, serta penahanan Kali Pay berhasil. Ini bukan uji render GPU nyata.
- Akses CDN, tile dan WebGL nyata tidak tersedia pada lingkungan pengujian. Peta/DEM
  dan rendering custom layer belum diuji end-to-end; uji pada browser dengan internet
  dan akselerasi perangkat keras aktif. Grid koordinat dan viewer lokal tetap tersedia.
