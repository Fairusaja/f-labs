import streamlit as st
import json
import base64
import re
import urllib.parse
import random

def render_dev_tools(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>💻 Lab Developer & Utilitas Web</h2>
        <p style="color:#94a3b8;">Kumpulan perintah praktis untuk pengolahan data JSON, Base64, pengujian Regex, dan URL Encoder.</p>
    </div>
    """, unsafe_allow_html=True)

    t1, t2, t3 = st.tabs(["📦 JSON Formatter & Validator", "🔐 Base64 & URL Encoder", "🔍 Penguji Pola Regex"])

    with t1:
        raw_json = st.text_area("Tempel kode JSON mentah di sini:", value='{"project":"F-LABS","version":2.0,"features":["Glassmorphism","Modular","Fast"],"active":true}', height=130)
        c1, c2 = st.columns(2)
        if c1.button("✨ Rapikan JSON (Beautify)", type="primary"):
            try:
                parsed = json.loads(raw_json)
                tambah_aktivitas("Dev Tools", "Merapikan struktur JSON", 10)
                st.code(json.dumps(parsed, indent=4, ensure_ascii=False), language="json")
            except Exception as e:
                st.error(f"Format JSON tidak valid: {e}")
        if c2.button("🗜️ Padatkan JSON (Minify)"):
            try:
                parsed = json.loads(raw_json)
                st.code(json.dumps(parsed, separators=(',', ':'), ensure_ascii=False), language="json")
            except Exception as e:
                st.error(f"Format JSON tidak valid: {e}")

    with t2:
        teks_encode = st.text_input("Masukkan teks yang ingin diubah:", value="F-LABS Digital Creative Lab")
        b1, b2, b3, b4 = st.columns(4)
        if b1.button("Encode Base64"):
            res = base64.b64encode(teks_encode.encode()).decode()
            st.code(res, language="text")
        if b2.button("Decode Base64"):
            try:
                res = base64.b64decode(teks_encode.encode()).decode()
                st.code(res, language="text")
            except Exception:
                st.error("Teks bukan format Base64 yang valid.")
        if b3.button("URL Encode"):
            st.code(urllib.parse.quote(teks_encode), language="text")
        if b4.button("URL Decode"):
            st.code(urllib.parse.unquote(teks_encode), language="text")

    with t3:
        pola = st.text_input("Pola Regex:", value=r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
        uji_teks = st.text_area("Teks Pengujian:", value="Hubungi admin@flabs.id atau support@domain.com sekarang.")
        if st.button("🔎 Jalankan Pencarian Regex", type="primary"):
            try:
                cocok = re.findall(pola, uji_teks, flags=re.IGNORECASE)
                if cocok:
                    st.success(f"Ditemukan {len(cocok)} kecocokan: {cocok}")
                else:
                    st.warning("Tidak ada teks yang cocok dengan pola tersebut.")
            except re.error as e:
                st.error(f"Pola Regex salah: {e}")

def render_qr_warna(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>📱 Pembuat QR Code & Generator Palet Warna Harmonis</h2>
        <p style="color:#94a3b8;">Buat QR Code kustom dan racik palet warna untuk kebutuhan desain antarmuka (UI/UX).</p>
    </div>
    """, unsafe_allow_html=True)

    q1, q2 = st.columns(2)
    with q1:
        st.markdown('<div class="glass-panel"><h4>🔳 Generator QR Code Instan</h4>', unsafe_allow_html=True)
        isi_qr = st.text_input("Masukkan Tautan / Teks QR:", value="https://github.com")
        warna_qr = st.color_picker("Warna Titik QR:", "#0f172a")
        if st.button("⚡ Hasilkan QR Code", type="primary"):
            if isi_qr.strip():
                encoded = urllib.parse.quote(isi_qr.strip())
                hex_clean = warna_qr.lstrip("#")
                qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=240x240&data={encoded}&color={hex_clean}"
                tambah_aktivitas("QR Generator", "Membuat QR Code baru", 10)
                st.image(qr_url, caption="Pindai dengan kamera ponsel")
        st.markdown('</div>', unsafe_allow_html=True)

    with q2:
        st.markdown('<div class="glass-panel"><h4>🎨 Generator Palet Warna Acak</h4>', unsafe_allow_html=True)
        if st.button("🎲 Acak 4 Kombinasi Warna Baru", type="primary") or "palet_warna" not in st.session_state:
            st.session_state.palet_warna = [f"#{random.randint(0, 0xFFFFFF):06x}".upper() for _ in range(4)]

        cols_w = st.columns(4)
        for idx, hex_w in enumerate(st.session_state.palet_warna):
            with cols_w[idx]:
                st.markdown(f"""
                <div style="background:{hex_w}; height:95px; border-radius:14px; border:2px solid rgba(255,255,255,0.4); margin-bottom:6px;"></div>
                <div style="text-align:center; font-family:monospace; font-weight:bold; font-size:0.85rem;">{hex_w}</div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
