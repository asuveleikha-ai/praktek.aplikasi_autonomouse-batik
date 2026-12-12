### GENIOS Guardian - 1 Ecosystem, 1 Host + 5 Node

**HOST - GENIOS Guardian Neural Index** - [Buka Host](https://asuveleikha-ai.github.io/praktek.aplikasi_autonomouse-batik/) - Otak ecosystem. 1 Ecosystem seragam, simulasi di 1 router seperti Qwen di OpenRouter untuk Zindi RAN. Safety Green safe, Yellow warning 1-2-3, Red STOP TOTAL.

### 5 Node - Semua di akun AIchaliveret

**1. Batik Guard 8in1** - [Buka Repo](https://github.com/AIchaliveret/batik-guard-8in1) - Pabrik batik autonomous 8in1. Ketel uap, turbin, katup, suhu, infrared + Meta AI sebagai mata.

**2. Super Secure Bio Healthy** - [Buka Repo](https://github.com/AIchaliveret/super-secure-syst-v23) - Bio Healthy Room. 6 deteksi dalam 1 agent, auto pause kalau bahaya. Untuk mall, pabrik, departemen.

**3. Super Infrared** - [Buka Repo](https://github.com/AIchaliveret/super-infrared) - Sensor full automatic 24 jam. Deteksi manusia tanpa kamera wajah, WiFi-CSI + thermal + CO2 / CO / PM2.5. Live: https://super-infrared-giago2j38xeb3pdqmaxcqb.streamlit.app

**4. IR-7Detik Lensa Infra** - [Buka Repo](https://github.com/AIchaliveret/ir-7detik-lensa-infra) - Deteksi cepat 7 detik. Lensa infra, alarm + respon cepat buat bahaya pabrik.

**5. SaaS SCM + GPS** - [Buka Repo](https://github.com/AIchaliveret/saas-scm-accurate-fashion-market-v3) - Stok, penjualan, marketing, GPS mapping alat microcontroller. Dari pabrik sampai toko ke-track.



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

st.subheader("Obyek yang Diamati - 5 Node")
st.markdown("""
**GENIOS-001 Batik Guard 8in1 (Factory) - Obyek Pabrik**
GitHub: https://github.com/AIchaliveret/batik-guard-8in1
Demo: https://batik-guard-8in1.streamlit.app/

**GENIOS-002 Super Secure V23 (Bio Healthy Room)**
GitHub: https://github.com/AIchaliveret/super-secure-syst-v23
Demo: https://super-secure-syst-v23.streamlit.app/

**GENIOS-003 Super Infrared**
GitHub: https://github.com/AIchaliveret/super-infrared
Demo: https://super-infrared-giago2j38xeb3pdqmaxcqb.streamlit.app/

**GENIOS-004 IR-7Detik Lensa Infra**
GitHub: https://github.com/AIchaliveret/ir-7detik-lensa-infra

**GENIOS-005 SaaS SCM + GPS**
GitHub: https://github.com/AIchaliveret/saas-scm-accurate-fashion-market-v3
""")
st.info("Host ini di akun asuveleikha-ai. Host membuka konektivitas maintenance sebagai observasi pengamatan dan pengendalian atas kuasa pelanggan. 5 Node di atas ada di akun AIchaliveret.")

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
