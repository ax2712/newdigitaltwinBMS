SI-BMS V6 — REVISI RESPONSIVE DISPLAY

CARA MEMBUKA (Windows)
1. Ekstrak ZIP seluruhnya; jangan membuka index.html dari dalam arsip.
2. Buka index.html dengan Google Chrome atau Microsoft Edge.
3. Ukuran tampilan menyesuaikan viewport secara otomatis. Gunakan zoom browser 100%.
4. Pada ponsel, pilih halaman lewat menu dropdown. Pada tablet/laptop, menu dan tabel lebar dapat digeser secara horizontal.

PEMBARUAN
- Header, dashboard, form, peta dan viewer 3D memanfaatkan lebar layar.
- Tata letak tablet/ponsel, tombol sentuh, modal, dan studio sketsa disesuaikan.
- Lembar pratinjau laporan bisa digeser; CSS responsif baru tidak diberlakukan saat mencetak A4.
- Tambahan CSS utilitas lokal (Tailwind v4.1.10, lisensi MIT) digunakan hanya jika CDN Tailwind asli gagal dimuat. Layanan peta, grafik Chart.js, dan AI tetap bergantung pada ketersediaan pustaka/koneksi yang relevan.
- Cache service worker diperbarui agar CSS baru ikut tersimpan.
- Logika perhitungan, struktur data, kunci localStorage, dan modul BMS lainnya tidak diubah.

PENTING: DATA LAMA
Data tersimpan di localStorage browser. Sebelum mengganti versi, cadangkan data melalui fitur ekspor yang tersedia dan simpan salinan folder lama. Lokasi file/origin baru dapat menyebabkan browser memakai penyimpanan berbeda. Untuk mempertahankan penyimpanan lama, gunakan browser, profil dan lokasi/origin yang sama. Jangan hapus data situs.

VALIDASI
Uji DOM Chromium terisolasi dengan stylesheet lokal dan penyimpanan simulasi: tujuh halaman pada 1920, 1366, 1024, 768, 390, dan 320 piksel (42 kombinasi); tidak ada overflow horizontal halaman atau error JavaScript yang tercatat pada pengujian ini. Tabel dan pratinjau laporan sengaja dapat digeser sendiri. Modal tambah jembatan diuji buka/tutup. Akses CDN, peta online, Gemini, persistensi browser asli dan hasil cetak fisik belum diuji end-to-end.
