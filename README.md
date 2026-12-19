# CASN 2026 Tracker

Aplikasi Android independen untuk menelusuri formasi yang dimuat oleh [SSCASN](https://sscasn.bkn.go.id/daftar-formasi/). Gunakan Android 8 atau lebih baru dengan Android System WebView terkini.

## Penggunaan versi 2.3.0

Katalog diperiksa otomatis pada pembukaan pertama dan setiap kali aplikasi kembali ke latar depan. Halaman daftar SSCASN dimuat di WebView terpisah. Aplikasi memilih tiap tab seleksi secara berurutan dan membaca entri publik formasi-cache: di portal-sscasn/kv. Data dapat berasal dari cache SSCASN yang masih berlaku selama 15 menit. Pembaruan disimpan setelah semua seleksi selesai. Saat pengguna membaca detail atau memilih filter, data baru diterapkan setelah kembali ke halaman pemilihan seleksi. Jika jaringan gagal, cache kedaluwarsa atau akses dibatasi, katalog terakhir dipertahankan. Menu Sinkron menampilkan progres dan menyediakan percobaan ulang. Banner awal memuat status dan waktu data terlama. Persentase dihitung berdasarkan tahapan pemuatan halaman, pemeriksaan seleksi, dan transfer data. Angka 100% muncul setelah transaksi penyimpanan selesai.

Pilih 5, 10, 20 (bawaan), 50, 100 atau Semua pada menu Per halaman. Pilihan tersimpan di perangkat. Semua menampilkan daftar berkelanjutan dengan penambahan otomatis saat digulir. Tombol kembali ke atas muncul setelah menggulir daftar.

Tombol Sinkron membuka status pembaruan. Ketuk salah satu tombol Filter aktif untuk menghapusnya. Geser kepala panel detail ke bawah untuk menutupnya, atau geser isi ke bawah saat sudah berada di awal detail. Tombol tutup tetap tersedia.

Untuk lompat halaman, ketik nomor halaman lalu tekan Enter di keyboard. Navigasi mempertahankan posisi baris nomor halaman sejauh ruang layar memungkinkan.

Pilih seleksi, filter formasi, lalu ketuk kartu untuk favorit dan checklist. Daftar Sekarang membuka login resmi untuk CASN Nasional. Pengguna tetap memilih formasi di situs resmi. Aplikasi tidak membaca atau menulis papan klip.

Tes memakai simulasi dua tab dan penyimpanan lokal. Sinkronisasi di perangkat Android dengan data langsung bergantung pada ketersediaan dan struktur halaman BKN.

## Build lokal

Gunakan Linux, JDK 17+, Android SDK Platform 35 dan Build Tools 35.0.0. Atur ANDROID_HOME ke path absolut SDK, lalu jalankan `bash build.sh`. APK uji ditandatangani dengan kunci lokal di out/debug.jks. Build baru dari kunci berbeda tidak dapat dipasang sebagai pembaruan langsung. Gunakan kunci rilis tersendiri untuk distribusi produksi.

## Pengujian

Jalankan `python test_ui.py` setelah menginstal Playwright Python dan Chromium. Tes menggunakan data simulasi dan cache buatan. Integrasi langsung dengan server BKN di perangkat Android belum diverifikasi.

## Versi 1.1.0

Pilih seleksi dari katalog lokal atau buka semua seleksi. Pada filter pilih jenjang terlebih dahulu, kemudian jurusan. Setiap daftar dapat digulir atau dicari dengan mengetik. Kartu hasil menampilkan pendidikan untuk jenjang yang dipilih. Buka detail untuk melihat kualifikasi lengkap. Favorit dan progres dokumen tersedia dalam satu tab. [Logo](LOGOS.md) dibundel dari SSCASN. Instansi tanpa logo yang cocok memakai inisial.

## Versi 1.2.0

Kartu dan detail menyorot rentang penghasilan, usia dan kuota. Dokumen memiliki penanda Wajib, Opsional atau Cek pengumuman. Filter jenjang mengikuti tingkat pendidikan. Gaji tertinggi memakai maksimum dan gaji terendah memakai minimum. Jika hanya satu nilai tersedia, aplikasi menggunakan nilai itu. Data tanpa penghasilan muncul terakhir.

## Versi 1.3.0

Pilihan filter mengikuti urutan kolom, mulai dari jenjang tertinggi. Pilihan berikutnya dibatasi oleh pilihan sebelumnya. Pengurutan gaji kedua arah hanya menggunakan minimum. Formasi tanpa angka minimum berada di akhir.

Tombol browser membuka tautan formasi HTTPS dari domain BKN jika disertakan. Jika tidak ada, aplikasi membuka daftar SSCASN dengan fragmen teks jabatan dan lokasi atau instansi. Penyorotan bergantung pada dukungan browser dan keberadaan kartu di halaman yang sedang dimuat. Pilih seleksi dan cari jabatan secara manual jika perlu.

## Versi 1.4.0

Tombol hijau Cari di SSCASN membuka halaman resmi di WebView dan mencoba memilih seleksi, instansi atau jenis pengadaan, jabatan, lokasi dan jenis formasi. Detail dibuka jika ada satu kartu yang cocok. Jika pencarian gagal atau ambigu, pilih hasil secara manual. Di detail lokal pilih Buka daftar di browser untuk memakai browser luar. Tautan khusus resmi jika tersedia tetap dibuka langsung. Tombol ungu muda Tampilkan lagi menambah 20 hasil. Pengujian pencarian menggunakan halaman simulasi, perubahan situs dapat memengaruhi pencocokan.

## Versi 1.5.0

CASN 2026 Tracker memakai nama dan ikon baru dengan ID aplikasi yang sama. Cari di SSCASN menampilkan detail katalog lokal seketika saat tautan khusus tidak tersedia. Aplikasi mencoba memuat detail resmi di latar belakang. Jika tidak ada satu hasil cocok, pengguna tetap dapat membaca data lokal atau memilih manual. Daftar Sekarang untuk CASN Nasional membuka halaman masuk resmi, tanpa mengirim pendaftaran.

## Versi 1.6.0

Cari di SSCASN membuka tautan BKN melalui browser eksternal Android. Jika tautan khusus tidak tersedia, aplikasi membuka daftar SSCASN dengan fragmen teks. Pemilihan seleksi dan formasi di browser mungkin perlu dilakukan manual. Ringkasan formasi tetap tersedia di detail. Sinkronisasi tetap menggunakan halaman dalam aplikasi. Daftar saran menyesuaikan tinggi area yang terlihat saat mengetik dan label Ganti mendapat ruang tersendiri.

## Versi 1.7.1

Pilih jenjang dan jurusan spesifik, lalu buka Jumlah jurusan per formasi. Hanya 1 jurusan membatasi hasil ke jurusan pilihan. Maksimal 2 jurusan juga menerima satu jurusan tambahan. Semua menghapus batas jumlah tetapi mempertahankan jenjang dan jurusan pilihan. Setiap pasangan jenjang dan jurusan dihitung terpisah. D-IV Akuntansi dan S-1 Akuntansi dihitung dua. Duplikat dengan jenjang dan jurusan identik hanya dihitung sekali. Formasi terbuka untuk semua jurusan hanya masuk hasil tanpa batas. Kualifikasi yang cocok ditandai dan diurutkan paling atas pada detail.

## Versi 1.8.0

Setelah memilih jenjang dan jurusan, buka Jumlah jurusan per formasi. Gulir hingga angka tertinggi dalam data atau ketik batas sendiri. Jumlah hasil mengikuti filter dan pencarian aktif. Semua menghapus batas dan menyertakan formasi terbuka untuk semua jurusan pada jenjang yang cocok. Pilih Urutkan → Jurusan paling sedikit untuk mendahulukan kualifikasi paling spesifik. Formasi tanpa jumlah pasti ditempatkan terakhir.

## Versi 1.8.1

Batas jurusan mengikuti jenjang, jurusan, kata pencarian dan filter aktif. Hanya batas terkecil untuk setiap jumlah hasil yang ditampilkan. Jika angka yang diketik menghasilkan jumlah yang sama dengan batas lebih rendah, aplikasi menawarkan batas terendah yang setara. Saat jurusan berubah, batas lama dihapus.

## Versi 1.9.0

Daftar menampilkan 20 formasi per halaman. Pilih nomor halaman, panah atau ketik tujuan. Urutan tambahan mencakup Jurusan paling banyak dan Jabatan Z–A. Formasi dengan syarat semua jurusan diurutkan di atas jumlah terbatas saat memilih paling banyak.

Jika tidak ada tautan detail, Salin lokasi & buka SSCASN menyalin teks penempatan ke papan klip Android dan membuka daftar resmi di browser. Jika lokasi kosong, nama jabatan digunakan. Pilih seleksi dan instansi, tempel di kolom terkait, pilih saran lalu tekan Cari. Gunakan Buka tanpa menyalin untuk mempertahankan isi papan klip. Browser tidak mengisi kolom otomatis.
