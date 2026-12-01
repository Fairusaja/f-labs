import streamlit as st
from fx import pasang_tema_glassmorphism, pasang_efek_suara_dan_scroll
from text_creative_lab import render_studio_teks, render_generator_konten
from developer_tools import render_dev_tools, render_qr_warna
from productivity_security import render_produktivitas, render_keamanan
from interactive_games import render_kuis_dan_game
from smart_calculators import render_utilitas_hitung

st.set_page_config(
    page_title="F-LABS | Digital Creative & Utility Lab",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inisialisasi State Sesi Ringan (Tanpa Database)
if "halaman" not in st.session_state:
    st.session_state.halaman = "beranda"
if "poin" not in st.session_state:
    st.session_state.poin = 0
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []
if "musik_aktif" not in st.session_state:
    st.session_state.musik_aktif = True
if "soal_kuis" not in st.session_state:
    st.session_state.soal_kuis = None
if "skor_kuis" not in st.session_state:
    st.session_state.skor_kuis = 0
if "catatan_list" not in st.session_state:
    st.session_state.catatan_list = ["Selamat datang di F-LABS v2.0! Pilih modul kreatif atau utilitas apa pun dari beranda."]
if "daftar_tugas" not in st.session_state:
    st.session_state.daftar_tugas = [
        {"tugas": "Coba 14 perintah olah teks di Studio Teks", "selesai": False},
        {"tugas": "Buat QR Code kustom & palet warna baru", "selesai": False}
    ]
if "target_tebak" not in st.session_state:
    st.session_state.target_tebak = 27

# Pasang Desain Glassmorphism & Mesin Audio
pasang_tema_glassmorphism()
pasang_efek_suara_dan_scroll(st.session_state.musik_aktif)

def tambah_aktivitas(modul: str, ket: str, poin: int = 10):
    st.session_state.poin += poin
    st.session_state.riwayat.insert(0, f"**{modul}**: {ket} *(+{poin} Poin)*")
    if len(st.session_state.riwayat) > 15:
        st.session_state.riwayat.pop()

def pindah(hal: str):
    st.session_state.halaman = hal
    st.rerun()

# Bilah Navigasi Atas
c1, c2, c3 = st.columns([2.2, 1.1, 1.1])
with c1:
    st.markdown(f"""
    <div class="stat-pill">
        <span>⚡ <b>F-LABS</b> <span style="color:#64748b; font-size:0.85rem;">v2.0 Modular</span></span>
        <span style="color:#facc15; font-weight:800;">🏆 {st.session_state.poin} Poin</span>
    </div>
    """, unsafe_allow_html=True)

with c2:
    lbl = "🔊 Audio: AKTIF" if st.session_state.musik_aktif else "🔇 Audio: MATI"
    if st.button(lbl, key="nav_audio"):
        st.session_state.musik_aktif = not st.session_state.musik_aktif
        st.rerun()

with c3:
    if st.session_state.halaman != "beranda":
        if st.button("🏠 Beranda Utama", key="nav_home", type="primary"):
            pindah("beranda")
    else:
        if st.button("📜 Log Aktivitas", key="nav_log"):
            pindah("riwayat")

# Routing Halaman Modular
hal = st.session_state.halaman

if hal == "beranda":
    st.markdown("""
    <div class="hero-card">
        <div class="hero-orb-1"></div>
        <div class="hero-orb-2"></div>
        <div class="hero-badge">⚡ GLASSMORPHISM DIGITAL WORKSPACE • MODULAR ARCHITECTURE</div>
        <h1 class="hero-title">F-LABS</h1>
        <p class="hero-sub">
            Ruang eksperimen digital serbaguna dengan puluhan opsi perintah instan: mulai dari 
            <span class="hero-highlight">Studio Olah Teks 14 Perintah, Generator Ide & Link WA, Developer Tools, 
            QR & Palet Warna, Brankas Sandi, Timer Pomodoro, hingga Arena Kuis & Mini Game</span>.
        </p>
        <div style="font-size: 0.9rem; color: #7dd3fc;">
            👇 Pilih kategori atau buka langsung modul yang ingin kamu gunakan
        </div>
    </div>
    """, unsafe_allow_html=True)

    filter_kat = st.radio(
        "Filter Kategori Modul:",
        ["🌟 Semua Modul (8 Hub)", "✍️ Kreatif & Konten", "💻 Developer & Desain", "🔐 Produktivitas & Keamanan", "🎮 Hiburan & Utilitas"],
        horizontal=True
    )

    modul_list = [
        {
            "id": "teks", "kat": "✍️ Kreatif & Konten", "tag": "14 PERINTAH TEKS", "warna": "#38bdf8",
            "judul": "✍️ Studio Olah Teks",
            "desk": "Ubah format huruf, snake_case, slug URL, hapus duplikat, ekstrak email/angka, hingga sandi Morse.",
            "btn": "Buka Studio Teks →", "pri": True
        },
        {
            "id": "konten", "kat": "✍️ Kreatif & Konten", "tag": "IDE & SOSMED", "warna": "#f472b6",
            "judul": "💡 Generator Konten & Link WA",
            "desk": "Buat ide nama brand/proyek, saran bio profil, hashtag, serta generator tautan WhatsApp otomatis.",
            "btn": "Buka Generator Konten →", "pri": False
        },
        {
            "id": "dev", "kat": "💻 Developer & Desain", "tag": "WEB & DATA", "warna": "#a78bfa",
            "judul": "💻 Lab Developer & Regex",
            "desk": "Rapikan/padatkan JSON, Encode/Decode Base64 & URL, serta uji pola Regular Expression secara instan.",
            "btn": "Buka Lab Developer →", "pri": True
        },
        {
            "id": "qr", "kat": "💻 Developer & Desain", "tag": "VISUAL & QR", "warna": "#2dd4bf",
            "judul": "📱 QR Code & Palet Warna",
            "desk": "Ubah tautan atau teks menjadi gambar QR Code kustom dan racik kombinasi palet warna desain.",
            "btn": "Buat QR & Warna →", "pri": False
        },
        {
            "id": "prod", "kat": "🔐 Produktivitas & Keamanan", "tag": "FOKUS & TUGAS", "warna": "#34d399",
            "judul": "📝 Tugas, Catatan & Pomodoro",
            "desk": "Kelola daftar tugas (To-Do), tempel catatan cepat, dan jalankan timer fokus Pomodoro interaktif.",
            "btn": "Buka Produktivitas →", "pri": False
        },
        {
            "id": "sec", "kat": "🔐 Produktivitas & Keamanan", "tag": "ENKRIPSI & SANDI", "warna": "#fb923c",
            "judul": "🔐 Brankas Sandi & Enkripsi",
            "desk": "Hasilkan kata sandi kompleks, passphrase mudah diingat, serta kunci/buka pesan rahasia.",
            "btn": "Buka Keamanan →", "pri": False
        },
        {
            "id": "game", "kat": "🎮 Hiburan & Utilitas", "tag": "KUIS & GAME", "warna": "#facc15",
            "judul": "🎮 Arena Kuis & Mini Game",
            "desk": "Mainkan kuis Coding/Logika, Batu-Gunting-Kertas lawan AI, Tebak Angka, & Pengacak Keputusan.",
            "btn": "Masuk Arena Seru →", "pri": True
        },
        {
            "id": "hitung", "kat": "🎮 Hiburan & Utilitas", "tag": "PRAKTIS HARIAN", "warna": "#60a5fa",
            "judul": "🧮 Patungan, Konverter & Hitung",
            "desk": "Hitung patungan tagihan (split bill) & diskon, konversi suhu/data GB-TB, dan statistik cepat.",
            "btn": "Buka Utilitas Hitung →", "pri": False
        }
    ]

    tampil = modul_list if "Semua" in filter_kat else [m for m in modul_list if m["kat"] == filter_kat]

    for i in range(0, len(tampil), 4):
        cols = st.columns(4)
        for j in range(4):
            if i + j < len(tampil):
                m = tampil[i + j]
                with cols[j]:
                    st.markdown(f"""
                    <div class="glass-panel" style="min-height: 185px;">
                        <span class="cat-tag" style="background: rgba(255,255,255,0.08); color: {m['warna']}; border: 1px solid {m['warna']}44;">{m['tag']}</span>
                        <h4 style="margin: 0.2rem 0 0.5rem 0; font-size: 1.15rem;">{m['judul']}</h4>
                        <p style="color:#94a3b8; font-size:0.84rem; line-height:1.5; margin:0;">{m['desk']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button(m["btn"], key=f"go_{m['id']}", type="primary" if m["pri"] else "secondary"):
                        pindah(m["id"])
        st.write("")

elif hal == "teks":
    render_studio_teks(tambah_aktivitas)
elif hal == "konten":
    render_generator_konten(tambah_aktivitas)
elif hal == "dev":
    render_dev_tools(tambah_aktivitas)
elif hal == "qr":
    render_qr_warna(tambah_aktivitas)
elif hal == "prod":
    render_produktivitas(tambah_aktivitas)
elif hal == "sec":
    render_keamanan(tambah_aktivitas)
elif hal == "game":
    render_kuis_dan_game(tambah_aktivitas)
elif hal == "hitung":
    render_utilitas_hitung(tambah_aktivitas)
elif hal == "riwayat":
    st.markdown("""
    <div class="glass-panel">
        <h2>📜 Log Aktivitas Sesi F-LABS</h2>
        <p style="color:#94a3b8;">Catatan perintah dan permainan yang kamu jalankan selama sesi ini berlangsung.</p>
    </div>
    """, unsafe_allow_html=True)
    if not st.session_state.riwayat:
        st.info("Belum ada perintah dijalankan. Coba jelajahi salah satu modul di beranda!")
    else:
        for r in st.session_state.riwayat:
            st.markdown(f'<div class="glass-panel" style="padding:0.9rem;">✅ {r}</div>', unsafe_allow_html=True)
