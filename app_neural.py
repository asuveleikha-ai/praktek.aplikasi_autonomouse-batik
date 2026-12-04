import streamlit as st

st.set_page_config(page_title="GENIOS Guardian - Neural Index 8in1", layout="wide")
st.title("GENIOS Guardian - Neural Index 8in1")
st.caption("Semua Aktif Terpantau | WiFi: Terkoneksi | Mata: Infrared + Meta AI | Obyek: batik-guard-8in1")

tab1, tab2, tab3, tab4 = st.tabs(["1. Ruang Kerja / Ketel", "2. Keran + Glassmeter", "3. Turbin + Listrik", "4. Semua Tools 8in1"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("KAMERA 1 - Ketel Uap Depan")
        st.info("● LIVE - Ketel Uap 2x250L - 4 sudut terpantau")
        st.button("GANTI SUDUT", key="cam1")
        st.subheader("Kamera Turbin + Pipa - 4 Sudut")
        st.write("KAMERA 2 - Turbin Kiri ● LIVE")
        st.write("KAMERA 3 - Turbin Kanan ● LIVE")
        st.write("KAMERA 4 - Pipa Atas ● LIVE")
        st.write("KAMERA 5 - Pipa Bawah / Jambangan ● LIVE")
    with c2:
        st.subheader("Status Ketel")
        st.success("Hijau - Aman | Suhu: 178 C | Tekanan: 2.1 bar")
        st.slider("Suhu Ketel", 0, 300, 178)
        if st.button("BUNYIKAN BEEP"):
            st.write("Beep! Bip pendek - Aman")
        if st.button("VOICE WARNING"):
            st.write('Voice: "Perhatian, suhu naik - Kuning 1"')

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Kontrol Stop Kran")
        for nama in ["Kran Utama Ketel", "Kran Pipa Uap", "Kran Air Dingin", "Kran Buang ke Jambangan"]:
            st.write(f"**{nama}** - OTOMATIS / HYBRID / REMOTE")
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button(f"BUKA - {nama}"):
                    st.success(f"{nama} DIBUKA")
            with col_b:
                if st.button(f"TUTUP - {nama}"):
                    st.warning(f"{nama} DITUTUP")
    with c2:
        st.subheader("Glassmeter Isometrik")
        vol = st.slider("Volume Liter", 0, 250, 150)
        st.write(f"Volume: {vol}L / 250L | Level: 3/5 | Terukur Infrared")
        st.progress(vol / 250)
        st.caption("Meta AI Mata - Deteksi Infrared")

with tab3:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Turbin Turbo")
        st.write("RPM: 2800 | PWM: 72%")
        st.button("START Turbin")
        st.button("STOP Turbin")
        st.button("KURANGI PWM")
        st.button("TAMBAH PWM")
    with c2:
        st.subheader("Alternator + DC")
        st.write("DC: 2600W | PLN: ON")
        st.button("PINDAH KE DC")
        st.button("PINDAH KE PLN")

with tab4:
    st.subheader("Semua Tools 8in1 - Terkoneksi WiFi")
    tools = [
        ("1. Ketel Uap", "Aman - 178 C"),
        ("2. Pipa + Stop Kran", "Aman"),
        ("3. Glassmeter", "150L / 250L"),
        ("4. Turbin Turbo", "2800 RPM"),
        ("5. Alternator + DC", "2600W"),
        ("6. PLN", "ON"),
        ("7. Pompa + IPAL", "Aman"),
        ("8. ESP32S3 Pusat", "Terkoneksi"),
    ]
    cols = st.columns(4)
    for i, (nama, val) in enumerate(tools):
        with cols[i % 4]:
            st.success(f"**{nama}**\n{val}")
            st.button(f"KONTROL - {nama}", key=f"k{i}")

st.markdown("---")
st.subheader("LOG Otomatis")
st.code("10:02 - Infrared deteksi suhu naik - Otak turunkan PWM - Tangan buka kran 50% - Mulut: Voice Warning Kuning 1")
st.caption("Warning: Hijau=Aman | Kuning 1=Ringan | Kuning 2=Sedang | Kuning 3=Diabaikan | Merah=Emergency STOP OTOMATIS + Air dingin ke Jambangan > IPAL")
