# GENIOS Guardian - Practical Application
### Autonomous Factory 8in1 - Mengawasi, Maintaining, Menjaga, Mengendalikan

Keputusan yang baik tidak lahir dari kecepatan, melainkan dari kejernihan.
Akurasi sebelum kecepatan, tanggung jawab sebelum popularitas.

Practical Application adalah sistem utama yang membuat produk selamat dan laris
karena aktif terpantau otomatis.

Bukan operator. Sistem yang mengawasi operatornya.

### Mata - Otak - Tangan - Mulut

- **Mata:** Infrared + Meta AI sebagai alat observasi. Baca suhu ketel, volume glassmeter, putaran turbin, beban PLN/DC.
- **Otak:** Jadwal aktivitas otomatis, prediksi maintenance, keputusan aman / warning / emergency.
- **Tangan:** Stop Kran Hybrid Otomatis / Manual / Remote, Pompa PWM, Turbin.
- **Mulut:** Report, Buzzer, Beep, Voice Warning. Hasil observasi disiarkan, dilaporkan, diarahkan ke pemilik / operator.

### Act to Publish - Indeks Pabrik

Dulu indeks market Forex, sekarang indeks pabrik:
- Indeks Aman / Safety Index
- Indeks Aktif / 8in1 aktif berapa
- Indeks Laris / Produk siap jual

Pemilik buka HP sudah tahu pabriknya selamat atau tidak.

### 8in1 Tools - Semua Terkoneksi di Neural Index

1. Ketel Uap 2x250L - Berjenjang 36cm
2. Pipa Uap + Stop Kran Hybrid - Otomatis / Manual / Remote
3. Glassmeter Isometrik + Infrared Volume - Volume terukur
4. Turbin Turbo - 2800 RPM
5. Alternator + Instalasi DC - Target 2400-3000W
6. Instalasi PLN - Utama + Backup
7. Pompa + Sirkulasi Air Dingin + Pipa IPAL - Pendingin + Buangan ke Jambangan > IPAL
8. Mikro Kontroler ESP32S3 - Sensor, Buzzer, Voice, Security

### Sistem Warning

- Hijau: Aman - Bip 1x pelan
- Kuning 1: Warn Ringan - Turunkan PWM, Voice Perhatian
- Kuning 2: Warn Sedang - Buka kran setengah, alirkan air dingin
- Kuning 3: Diabaikan 3 menit - Sistem ambil alih, Voice keras
- Merah: Emergency - STOP OTOMATIS TOTAL, Heater mati, Kran terbuka, Air dingin terus mengalir ke Jambangan > IPAL. Tabung dan pipa tidak rusak.

### File di Repo Ini

- `index.html` + `app.py` = Halaman Utama Practical Application
- `index_neural.html` + `app_neural.py` = Neural Index - 4 Halaman: Ruang Kerja / Ketel, Keran + Glassmeter, Turbin + Listrik, Semua Tools 8in1

### Obyek yang Diamati

Obyek pengamatan Neural Index ini adalah:
https://github.com/AIchaliveret/batik-guard-8in1

### Cara Jalankan

Jalankan Streamlit: `streamlit run app.py`
Neural Index Streamlit: `streamlit run app_neural.py`
Buka Web: `index.html`
Buka Neural Index Web: `index_neural.html`

### Status Koneksi

Saat ini Neural Index mode demo simulasi.
Di pabrik, data yang sama diambil via WiFi dari ESP32S3 di masing-masing alat 8in1.
Struktur log Mata > Otak > Tangan > Mulut sudah siap untuk data real.

### Team

GENIOS Guardian - Tuan Cin, Nishanth Ponugoti, Tony Wijaya
Submission utama AGENT STACK 48
