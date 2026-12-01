import streamlit as st
import random

def render_kuis_dan_game(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>🎮 Arena Kuis, Mini Game & Roda Keputusan</h2>
        <p style="color:#94a3b8;">Uji wawasanmu di kuis multi-topik, mainkan game singkat, atau acak keputusan pentingmu.</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🎯 Kuis Multi-Topik", "✊✌️✋ Batu-Gunting-Kertas & Tebak Angka", "🎡 Pengambil Keputusan & Undian"])

    with tab1:
        topik = st.selectbox("Pilih Kategori Kuis:", ["💻 Teknologi & Coding", "🌍 Pengetahuan Umum", "🧩 Logika & Teka-Teki"])
        bank = {
            "💻 Teknologi & Coding": [
                {"q": "Bahasa pemrograman utama di balik framework Streamlit adalah?", "a": "Python", "o": ["JavaScript", "Python", "Ruby", "Go"]},
                {"q": "Format pertukaran data ringan yang menggunakan pasangan key-value disebut?", "a": "JSON", "o": ["HTML", "CSS", "JSON", "SQL"]},
                {"q": "Perintah Git untuk mengunduh repositori dari GitHub ke komputer lokal adalah?", "a": "git clone", "o": ["git push", "git commit", "git clone", "git branch"]},
                {"q": "Efek desain antarmuka kaca buram transparan yang sedang populer disebut?", "a": "Glassmorphism", "o": ["Skeuomorphism", "Glassmorphism", "Brutalism", "Pixel Art"]}
            ],
            "🌍 Pengetahuan Umum": [
                {"q": "Planet terbesar di tata surya kita adalah?", "a": "Jupiter", "o": ["Saturnus", "Mars", "Jupiter", "Uranus"]},
                {"q": "Samudra terluas di bumi adalah?", "a": "Samudra Pasifik", "o": ["Samudra Hindia", "Samudra Atlantik", "Samudra Pasifik", "Samudra Arktik"]},
                {"q": "Unsur kimia dengan simbol 'Au' adalah?", "a": "Emas", "o": ["Perak", "Emas", "Aluminium", "Argon"]}
            ],
            "🧩 Logika & Teka-Teki": [
                {"q": "Jika kamu menyalip orang di posisi ke-2 dalam lomba lari, sekarang kamu di posisi ke berapa?", "a": "Posisi ke-2", "o": ["Posisi ke-1", "Posisi ke-2", "Posisi ke-3", "Terakhir"]},
                {"q": "Apa yang semakin basah saat semakin banyak mengeringkan?", "a": "Handuk", "o": ["Spons", "Handuk", "Matahari", "Kertas"]},
                {"q": "Lanjutkan deret huruf berikut: A, C, F, J, ...", "a": "O", "o": ["M", "N", "O", "P"]}
            ]
        }

        if st.session_state.soal_kuis is None or st.session_state.soal_kuis.get("topik") != topik:
            item = random.choice(bank[topik])
            opsi = list(item["o"])
            random.shuffle(opsi)
            st.session_state.soal_kuis = {"q": item["q"], "a": item["a"], "o": opsi, "topik": topik, "done": False}

        s = st.session_state.soal_kuis
        st.markdown(f"""
        <div class="hero-card" style="padding:1.5rem;">
            <div class="hero-badge">🔥 SKOR KUIS: {st.session_state.skor_kuis} • {topik}</div>
            <h3 style="margin-top:0.4rem;">{s['q']}</h3>
        </div>
        """, unsafe_allow_html=True)

        cols = st.columns(2)
        for i, op in enumerate(s["o"]):
            with cols[i % 2]:
                if st.button(f"{chr(65+i)}. {op}", key=f"q_v2_{i}"):
                    if not s["done"]:
                        s["done"] = True
                        if op == s["a"]:
                            st.session_state.skor_kuis += 1
                            tambah_aktivitas("Kuis", f"Menjawab benar di {topik}", 25)
                            st.balloons()
                            st.success(f"🎉 BENAR! Jawabannya adalah {op} (+25 Poin)")
                        else:
                            st.error(f"😅 Kurang tepat! Jawaban benar: {s['a']}")
        if st.button("⏭️ Soal Berikutnya", type="primary"):
            st.session_state.soal_kuis = None
            st.rerun()

    with tab2:
        g1, g2 = st.columns(2)
        with g1:
            st.markdown('<div class="glass-panel"><h4>✊✌️✋ Batu - Gunting - Kertas</h4>', unsafe_allow_html=True)
            b1, b2, b3 = st.columns(3)
            pilih = None
            if b1.button("✊ Batu"): pilih = "Batu"
            if b2.button("✌️ Gunting"): pilih = "Gunting"
            if b3.button("✋ Kertas"): pilih = "Kertas"
            if pilih:
                ai = random.choice(["Batu", "Gunting", "Kertas"])
                if pilih == ai: st.info(f"🤝 Seri! Sama-sama {ai}.")
                elif (pilih=="Batu" and ai=="Gunting") or (pilih=="Gunting" and ai=="Kertas") or (pilih=="Kertas" and ai=="Batu"):
                    tambah_aktivitas("Mini Game", "Menang Batu-Gunting-Kertas", 15)
                    st.success(f"🏆 Menang! {pilih} mengalahkan {ai} (+15 Poin)")
                else:
                    st.warning(f"🤖 AI memilih {ai}, coba lagi!")
            st.markdown('</div>', unsafe_allow_html=True)

        with g2:
            st.markdown('<div class="glass-panel"><h4>🎯 Tebak Angka Rahasia (1-50)</h4>', unsafe_allow_html=True)
            tebak = st.number_input("Tebakanmu:", 1, 50, 25)
            if st.button("🔍 Cek Tebakan", type="primary"):
                target = st.session_state.target_tebak
                if tebak == target:
                    st.balloons()
                    tambah_aktivitas("Tebak Angka", f"Menebak angka {target}", 30)
                    st.success(f"🎉 TEPAT! Angkanya adalah {target}! (+30 Poin)")
                    st.session_state.target_tebak = random.randint(1, 50)
                elif tebak < target: st.info("⬆️ Terlalu kecil!")
                else: st.info("⬇️ Terlalu besar!")
            st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        opsi_acak = st.text_input("Masukkan daftar pilihan / nama peserta undian (pisahkan koma):", value="Desain UI, Olah Teks, Kuis Logika, Istirahat Sejenak")
        c_u1, c_u2 = st.columns(2)
        if c_u1.button("🎲 Pilih 1 Secara Acak", type="primary"):
            items = [x.strip() for x in opsi_acak.split(",") if x.strip()]
            if items:
                st.markdown(f'<div class="result-box"><div>Terpilih:</div><div class="result-value">✨ {random.choice(items)} ✨</div></div>', unsafe_allow_html=True)
        if c_u2.button("🔀 Acak Urutan Daftar"):
            items = [x.strip() for x in opsi_acak.split(",") if x.strip()]
            if items:
                random.shuffle(items)
                st.info("Urutan baru: " + " ➔ ".join(items))
