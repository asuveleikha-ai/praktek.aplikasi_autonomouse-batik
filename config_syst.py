# GENIOS Guardian - CONFIG SYST - The Best
# File ini dibaca oleh Neural Index + MCP Server + ESP32S3
# Satu config untuk semua: GPU, Sensor, WiFi, Safety, MCP

# ============================================================
# 1. GPU - Meta AI Inference (Mata)
# ============================================================
# GPU dipakai untuk: deteksi Infrared, baca Glassmeter, baca kamera, prediksi bahaya
# Kalau GPU tidak ada, otomatis fallback ke CPU, sistem tetap jalan, hanya lebih lambat

GPU = {
    "enabled": True,
    "provider": "AMD / NVIDIA / Intel - auto detect",
    "mode": "auto",  # auto | gpu | cpu
    "model_meta_ai": "meta-ai-vision-sensor",
    "inference_every_seconds": 2,  # Mata memindai tiap 2 detik
    "confidence_min": 0.85,  # Di bawah 0.85, Otak minta scan ulang, tidak langsung putuskan
    "camera_list": [
        "KAMERA_1_Ketel_Depan",
        "KAMERA_2_Turbin_Kiri",
        "KAMERA_3_Turbin_Kanan",
        "KAMERA_4_Pipa_Atas",
        "KAMERA_5_Pipa_Bawah_Jambangan",
        "KAMERA_6_Ruang_Kerja",
        "KAMERA_7_Pintu",
        "KAMERA_8_Gudang",
    ],
    "auto_scan_seconds": 10,  # CCTV bergantian otomatis tiap 10 detik
}

# ============================================================
# 2. SENSOR MENYELURUH - 8in1 - Deteksi Semua
# ============================================================
# Semua sensor dibaca tiap 2 detik, dikirim via WiFi ke MCP Server

SENSORS = {
    "ketel": {
        "node": "ESP32-KETEL",
        "ip": "192.168.1.11",
        "suhu_normal": (150, 185),
        "suhu_kuning1": 190,
        "suhu_kuning2": 205,
        "suhu_merah": 220,  # >=220 = STOP OTOMATIS TOTAL
        "tekanan_normal_bar": (1.5, 2.5),
        "tekanan_merah_bar": 3.0,
    },
    "glassmeter": {
        "node": "ESP32-GLASS",
        "ip": "192.168.1.13",
        "volume_max_liter": 250,
        "level_aman": "3/5 - 4/5",  # 150L - 200L
        "level_kuning": "2/5 atau 5/5",  # Terlalu rendah / terlalu penuh
        "infrared_enabled": True,
        "baca_via": "Infrared + Meta AI Vision",
    },
    "turbin": {
        "node": "ESP32-TURBIN",
        "ip": "192.168.1.14",
        "rpm_target": 2800,
        "rpm_normal": (2500, 3000),
        "pwm_normal": 72,
        "getaran_max": "aman",
    },
    "alternator_dc": {
        "node": "ESP32-DC",
        "ip": "192.168.1.15",
        "watt_target": (2400, 3000),
        "volt_dc": "12V / 24V / 48V - auto",
    },
    "pln": {
        "node": "ESP32-PLN",
        "ip": "192.168.1.16",
        "volt_normal": 220,
        "fallback": "DC - Pompa pendingin tidak pernah mati",
    },
    "pompa_ipal": {
        "node": "ESP32-POMPA",
        "ip": "192.168.1.17",
        "suhu_buangan_max": 40,  # Di atas 40, tahan di Jambangan dulu, jangan ke IPAL
        "alur": "Ketel > Jambangan Pendingin > IPAL > IPAL Utama > Dibuang Bersih",
    },
    "kran": {
        "node": "ESP32-KRAN",
        "ip": "192.168.1.12",
        "mode": "HYBRID",  # Otomatis / Manual / Remote - semua tercatat
        "list": ["utama", "uap", "dingin", "buang_ke_jambangan"],
    },
    "pusat": {
        "node": "ESP32-PUSAT",
        "ip": "192.168.1.18",
        "wifi_ssid": "GENIOS-PABRIK-8in1",
        "wifi_freq": "2.4GHz",
        "fail_safe_detik": 10,  # 10 detik tidak ada perintah = mode AMAN sendiri
    },
}

# ============================================================
# 3. MATA - OTAK - TANGAN - MULUT - Aturan Utama
# ============================================================

RULES = {
    "HIJAU_Aman": "Jadwal jalan terus. Beep 1x pelan. Log: Aman.",
    "KUNING_1_Ringan": "Otak: Turunkan PWM heater. Tangan: Buka kran dingin 25%. Mulut: Voice 'Perhatian, suhu naik'.",
    "KUNING_2_Sedang": "Otak: Buka kran 50%. Tangan: Naikkan pompa. Mulut: Voice keras + Notif HP.",
    "KUNING_3_Diabaikan": "Jika Kuning 2 selama 3 menit tanpa tombol 'Saya Cek', Otak ambil alih. Voice keras: 'Warning diabaikan'.",
    "MERAH_Emergency": "STOP OTOMATIS TOTAL: Heater OFF, Turbin STOP, Kran Utama TERBUKA, Air dingin terus mengalir ke Jambangan > IPAL. Tabung dan pipa TIDAK RUSAK karena uap tidak terkunci.",
}

# ============================================================
# 4. MCP SERVER - GENIOS MCP Server (1 Server untuk 1 Pabrik)
# ============================================================
# Host: Neural Index (Browser) -> Client: JS fetch -> Server: MCP Server ini

MCP_SERVER = {
    "name": "genios-guardian-mcp",
    "version": "1.0.0",
    "transport": "Streamable HTTP",  # Untuk remote / pabrik ke HP pemilik
    "local_transport": "STDIO",  # Untuk demo di laptop
    "tools": [
        "baca_sensor",
        "buka_kran",
        "tutup_kran",
        "set_pwm",
        "set_jadwal",
        "pindah_listrik",
        "buzzer",
        "voice_warning",
    ],
    "resources": [
        "ketel/status",
        "glassmeter/volume",
        "turbin/rpm",
        "listrik/dc-pln",
        "log/terakhir",
    ],
    "prompts": [
        "cek_keselamatan",
    ],
    "discovery": "server/discover - Client selalu cek versi + kemampuan server dulu",
}

# ============================================================
# 5. RUANG INTELLIGENT MARKET - 2 Pilihan Jual
# ============================================================

MARKET = {
    "premium": "Observasi + Podcast Intelligent Market + Autonomous full terkoneksi. Harga awal untuk rakit semuanya. Tidak dijual murah.",
    "murah_pedagang": "Observasi + Podcast Intelligent Market saja. Langganan disesuaikan murah.",
    "pilihan_koneksi": ["Terhubung", "Tidak Terhubung"],
    "prinsip": "Ruangnya sama, sistemnya sama. Yang beda hanya apakah alatnya terhubung atau tidak.",
}

print("GENIOS Guardian - CONFIG SYST loaded")
print("GPU:", GPU["enabled"], "| Sensors:", len(SENSORS), "| MCP Tools:", len(MCP_SERVER["tools"]))
print("Mode: Mata > Otak > Tangan > Mulut - Siap")
