import streamlit as st

st.set_page_config(page_title="GENIOS Guardian - Practical Application", layout="wide")
st.title("GENIOS Guardian - Practical Application")
st.caption("Autonomous Factory 8in1 - Mengawasi, Maintaining, Menjaga, Mengendalikan")

st.success("Buka Neural Index di Web: index_neural.html - untuk pantau pabrik LIVE dengan kotak-kotak kontrol, kamera, dan beep.")
st.info("Obyek yang diamati: https://github.com/AIchaliveret/batik-guard-8in1")

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.subheader("Mata")
    st.write("Infrared + Meta AI")
    st.write("Baca suhu, volume, RPM, Watt")
with c2:
    st.subheader("Otak")
    st.write("Jadwal Otomatis")
    st.write("Putuskan aman / warning / emergency")
with c3:
    st.subheader("Tangan")
    st.write("Stop Kran Hybrid")
    st.write("Otomatis / Manual / Remote")
with c4:
    st.subheader("Mulut")
    st.write("Buzzer + Voice")
    st.write("Hijau / Kuning 1 / Kuning 2 / Kuning 3 / Merah")

st.markdown("---")
st.subheader("8in1 Tools")
tools = ["Ketel Uap 2x250L", "Pipa + Stop Kran", "Glassmeter Isometrik", "Turbin Turbo", "Alternator + DC", "PLN", "Pompa + IPAL", "ESP32S3 Pusat"]
cols = st.columns(4)
for i, t in enumerate(tools):
    with cols[i % 4]:
        st.success(t)

st.markdown("---")
st.subheader("2 Pilihan Jual - Ruang Intelligent Market")
st.write("**1. Premium - Tidak dijual murah:** Observasi + Podcast Intelligent Market + Autonomous full terkoneksi. Harga awal untuk rakit semuanya.")
st.write("**2. Murah - Untuk pedagang market:** Langganan disesuaikan murah. Observasi + Podcast Intelligent Market saja.")
st.write("Pembeli bisa pilih: Terhubung atau Tidak Terhubung.")

st.markdown("---")
st.caption("Team: GENIOS Guardian - Tuan Cin, Nishanth Ponugoti, Tony Wijaya | AGENT STACK 48")
