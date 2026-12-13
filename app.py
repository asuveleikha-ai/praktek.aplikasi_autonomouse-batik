import streamlit as st
import datetime
st.set_page_config(page_title="GENIOS Guardian - Practical Application", layout="wide")
st.title("GENIOS Guardian - Practical Application")
st.caption("Autonomous Factory 8in1 - Mengawasi, Maintaining, Menjaga, Mengendalikan")

st.success("TERKONEKSI - Mode Demo MCP | Host: Neural Index | Obyek: batik-guard-8in1")
st.link_button("BUKA NEURAL INDEX LIVE - GitHub Pages", "https://asuveleikha-ai.github.io/praktek.aplikasi_autonomouse-batik/index_neural.html")
st.info("Obyek yang diamati: https://github.com/AIchaliveret/batik-guard-8in1")
# --- BUKTI TERKONEKSI - START ---
if "log" not in st.session_state:
    st.session_state.log = ["10:02 - Sistem siap. Host terkoneksi ke GENIOS MCP Server (Mode Demo)."]

s1, s2, s3 = st.columns(3)
with s1:
    st.metric("Suhu", "178 C")
with s2:
    st.metric("Tekanan", "2.1 bar")
with s3:
    st.metric("Volume", "150L / 250L")

if st.button("SCAN INFRARED SEKARANG"):
    jam = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.log.append(f"{jam} - MCP tools/call: baca_sensor - Suhu 178C, Tekanan 2.1 bar")
    st.rerun()

st.code("\n".join(st.session_state.log), language="text")
st.caption("Mode Demo: angka simulasi untuk juri, bukan sensor hardware beneran.")
# --- BUKTI TERKONEKSI - END ---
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
