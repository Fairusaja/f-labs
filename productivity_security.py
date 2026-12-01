import streamlit as st
import streamlit.components.v1 as components
import random
from datetime import datetime, date

def render_produktivitas(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>📝 Ruang Produktivitas, Daftar Tugas & Timer Fokus</h2>
        <p style="color:#94a3b8;">Kelola daftar tugas sesi ini, tulis catatan cepat, dan gunakan timer fokus Pomodoro interaktif.</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["✅ Daftar Tugas (To-Do)", "📒 Catatan Cepat", "⏱️ Timer Fokus Pomodoro"])

    with tab1:
        c1, c2 = st.columns([3, 1])
        tugas_baru = c1.text_input("Tambah tugas baru:", placeholder="Contoh: Uji semua tombol perintah di F-LABS...")
        if c2.button("➕ Tambah", type="primary"):
            if tugas_baru.strip():
                st.session_state.daftar_tugas.append({"tugas": tugas_baru.strip(), "selesai": False})
                tambah_aktivitas("To-Do", f"Menambah tugas: {tugas_baru}", 5)
                st.rerun()

        for idx, item in enumerate(st.session_state.daftar_tugas):
            col_c, col_t, col_d = st.columns([0.4, 4.2, 0.8])
            cek = col_c.checkbox("", value=item["selesai"], key=f"todo_v2_{idx}")
            if cek != item["selesai"]:
                st.session_state.daftar_tugas[idx]["selesai"] = cek
                if cek: tambah_aktivitas("Tugas Selesai", item["tugas"], 15)
                st.rerun()
            style = "text-decoration: line-through; color: #64748b;" if item["selesai"] else "color: #f8fafc; font-weight: 600;"
            col_t.markdown(f"<div style='padding-top:6px; {style}'>{item['tugas']}</div>", unsafe_allow_html=True)
            if col_d.button("🗑️", key=f"del_v2_{idx}"):
                st.session_state.daftar_tugas.pop(idx)
                st.rerun()

    with tab2:
        cat_input = st.text_area("Tulis catatan singkat atau potongan ide:", placeholder="Ketik catatan di sini...")
        if st.button("📌 Tempel ke Papan Catatan", type="primary"):
            if cat_input.strip():
                st.session_state.catatan_list.insert(0, f"[{datetime.now().strftime('%H:%M')}] {cat_input.strip()}")
                tambah_aktivitas("Catatan", "Menambahkan catatan sesi", 5)
                st.rerun()
        for c in st.session_state.catatan_list:
            st.markdown(f'<div class="glass-panel" style="padding:0.9rem 1.2rem;">📌 {c}</div>', unsafe_allow_html=True)

    with tab3:
        menit = st.select_slider("Durasi Fokus (Menit):", options=[5, 10, 15, 25, 30, 45, 60], value=25)
        components.html(f"""
        <div style="background: linear-gradient(135deg, #1e293b, #0f172a); border: 1px solid rgba(56,189,248,0.4); border-radius: 22px; padding: 24px; text-align: center; font-family: sans-serif; color: white;">
            <div style="color: #7dd3fc; font-weight: bold; letter-spacing: 1px;">F-LABS POMODORO TIMER</div>
            <div id="waktu_pomo" style="font-size: 60px; font-weight: 800; font-family: monospace; color: #facc15; margin: 8px 0;">{menit:02d}:00</div>
            <div style="display: flex; gap: 10px; justify-content: center;">
                <button onclick="startP()" style="background: #10b981; color: #052e16; border: none; padding: 10px 22px; border-radius: 12px; font-weight: bold; cursor: pointer;">▶ Mulai</button>
                <button onclick="pauseP()" style="background: #f59e0b; color: #1c1917; border: none; padding: 10px 22px; border-radius: 12px; font-weight: bold; cursor: pointer;">⏸ Jeda</button>
                <button onclick="resetP()" style="background: #ef4444; color: white; border: none; padding: 10px 22px; border-radius: 12px; font-weight: bold; cursor: pointer;">↺ Reset</button>
            </div>
        </div>
        <script>
            let detik = {menit} * 60, timerId = null;
            function updateP() {{
                let m = Math.floor(detik / 60), s = detik % 60;
                document.getElementById('waktu_pomo').innerText = String(m).padStart(2,'0') + ':' + String(s).padStart(2,'0');
            }}
            function startP() {{
                if (timerId) return;
                timerId = setInterval(() => {{
                    if (detik > 0) {{ detik--; updateP(); }}
                    else {{ clearInterval(timerId); timerId = null; alert("Waktu fokus selesai!"); }}
                }}, 1000);
            }}
            function pauseP() {{ clearInterval(timerId); timerId = null; }}
            function resetP() {{ pauseP(); detik = {menit} * 60; updateP(); }}
        </script>
        """, height=220)

def render_keamanan(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>🔐 Brankas Sandi, Passphrase & Enkripsi Pesan</h2>
        <p style="color:#94a3b8;">Buat kata sandi acak super kuat, frasa sandi yang mudah diingat, atau kunci pesan rahasia.</p>
    </div>
    """, unsafe_allow_html=True)

    t1, t2 = st.tabs(["🔑 Generator Sandi & Passphrase", "🕵️ Kunci Pesan Rahasia"])
    with t1:
        panjang = st.slider("Panjang Karakter Sandi:", 8, 32, 16)
        c1, c2 = st.columns(2)
        if c1.button("⚡ Buat Sandi Acak Kompleks", type="primary"):
            kar = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+"
            sandi = "".join(random.choice(kar) for _ in range(panjang))
            tambah_aktivitas("Keamanan", "Membuat sandi kompleks", 10)
            st.code(sandi, language="text")
        if c2.button("🧠 Buat Passphrase (Mudah Diingat)"):
            kata_bank = ["Naga", "Bintang", "Samudra", "Komet", "Orbit", "Cahaya", "Kristal", "Langit", "Badai", "Phoenix", "Gema", "Petir"]
            phrase = "-".join(random.sample(kata_bank, 3)) + f"-{random.randint(10,99)}"
            tambah_aktivitas("Keamanan", "Membuat passphrase aman", 10)
            st.code(phrase, language="text")

    with t2:
        pesan = st.text_input("Teks Pesan:", value="Rahasia proyek F-LABS v2")
        geser = st.number_input("Kunci Pergeseran (1-25):", 1, 25, 7)
        def sandi_geser(t, g):
            out = []
            for ch in t:
                if ch.isalpha():
                    b = ord('A') if ch.isupper() else ord('a')
                    out.append(chr((ord(ch) - b + g) % 26 + b))
                else:
                    out.append(ch)
            return "".join(out)
        b1, b2 = st.columns(2)
        if b1.button("🔒 Enkripsi Pesan", type="primary"): st.code(sandi_geser(pesan, geser), language="text")
        if b2.button("🔓 Dekripsi Pesan"): st.code(sandi_geser(pesan, -geser), language="text")
