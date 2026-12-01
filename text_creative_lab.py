import streamlit as st
import random
import re
import urllib.parse

def render_studio_teks(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>✍️ Studio Olah Teks Super Lengkap (14 Perintah Instan)</h2>
        <p style="color:#94a3b8;">Ubah gaya huruf, bersihkan teks, ekstrak email/angka, ubah ke kode rahasia, atau buat lorem ipsum dalam satu klik.</p>
    </div>
    """, unsafe_allow_html=True)

    teks_in = st.text_area(
        "Masukkan atau tempel teks kamu di sini:",
        value="Halo F-LABS! Kontak tim@flabs.id atau nomor 08123456789 untuk kolaborasi proyek kreatif 2026.",
        height=130
    )

    jml_karakter = len(teks_in)
    jml_tanpa_spasi = len(teks_in.replace(" ", ""))
    jml_kata = len(teks_in.split())
    estimasi_baca = max(1, round((jml_kata / 200) * 60))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Jumlah Kata", f"{jml_kata} kata")
    m2.metric("Total Karakter", f"{jml_karakter}")
    m3.metric("Tanpa Spasi", f"{jml_tanpa_spasi}")
    m4.metric("Estimasi Waktu Baca", f"± {estimasi_baca} detik")

    st.write("**1. Perintah Format & Gaya Tulisan:**")
    r1 = st.columns(5)
    hasil = None
    if r1[0].button("🔠 HURUF BESAR"): hasil = teks_in.upper()
    if r1[1].button("🔡 huruf kecil"): hasil = teks_in.lower()
    if r1[2].button("✨ Title Case"): hasil = teks_in.title()
    if r1[3].button("🤪 aLtErNaTiNg"): hasil = "".join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(teks_in))
    if r1[4].button("🔄 Balik Teks"): hasil = teks_in[::-1]

    st.write("**2. Perintah Pembersihan & Pemrograman:**")
    r2 = st.columns(5)
    if r2[0].button("🧹 Rapikan Spasi"): hasil = " ".join(teks_in.split())
    if r2[1].button("🔗 Slug URL"): hasil = re.sub(r'[^a-z0-9]+', '-', teks_in.lower()).strip('-')
    if r2[2].button("🐍 snake_case"): hasil = re.sub(r'[^a-z0-9]+', '_', teks_in.lower()).strip('_')
    if r2[3].button("🗑️ Hapus Duplikat Baris"): hasil = "\n".join(list(dict.fromkeys(teks_in.splitlines())))
    if r2[4].button("🔢 Beri Nomor Baris"): hasil = "\n".join(f"{i+1}. {baris}" for i, baris in enumerate(teks_in.splitlines()))

    st.write("**3. Perintah Ekstraksi & Generator Otomatis:**")
    r3 = st.columns(4)
    if r3[0].button("📧 Ekstrak Email"):
        emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', teks_in)
        hasil = ", ".join(emails) if emails else "Tidak ditemukan alamat email."
    if r3[1].button("🔢 Ekstrak Semua Angka"):
        angka = re.findall(r'\d+', teks_in)
        hasil = ", ".join(angka) if angka else "Tidak ditemukan angka."
    if r3[2].button("📡 Terjemah ke Sandi Morse"):
        morse_dict = {
            'A':'.-', 'B':'-...', 'C':'-.-.', 'D':'-..', 'E':'.', 'F':'..-.', 'G':'--.', 'H':'....',
            'I':'..', 'J':'.---', 'K':'-.-', 'L':'.-..', 'M':'--', 'N':'-.', 'O':'---', 'P':'.--.',
            'Q':'--.-', 'R':'.-.', 'S':'...', 'T':'-', 'U':'..-', 'V':'...-', 'W':'.--', 'X':'-..-',
            'Y':'-.--', 'Z':'--..', '1':'.----', '2':'..---', '3':'...--', '4':'....-', '5':'.....',
            '6':'-....', '7':'--...', '8':'---..', '9':'----.', '0':'-----', ' ':'/'
        }
        hasil = " ".join(morse_dict.get(c.upper(), c) for c in teks_in)
    if r3[3].button("📄 Buat Teks Dummy (Lorem)"):
        hasil = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco."

    if hasil is not None:
        tambah_aktivitas("Studio Teks", "Menjalankan perintah transformasi teks", 5)
        st.markdown('<div class="result-box"><b>Hasil Perintah Teks (Klik ikon salin di kanan atas kotak):</b></div>', unsafe_allow_html=True)
        st.code(hasil, language="text")

def render_generator_konten(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>💡 Generator Ide, Bio, Hashtag & Caption Instan</h2>
        <p style="color:#94a3b8;">Butuh inspirasi cepat untuk nama proyek, bio profil media sosial, atau hashtag konten? Pilih perintahnya di bawah!</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🚀 Generator Nama Proyek & Brand", "✨ Pembuat Bio & Caption", "📲 Pembuat Link WhatsApp Instan"])

    with tab1:
        kata_kunci = st.text_input("Masukkan kata kunci utama (opsional):", value="Tech")
        gaya = st.selectbox("Pilih Nuansa Nama:", ["Futuristik & Modern", "Minimalis & Elegan", "Kreatif & Playful"])
        if st.button("⚡ Hasilkan 6 Ide Nama Sekarang", type="primary"):
            awalan = ["Neo", "Aero", "Vortex", "Nova", "Flux", "Zen", "Hyper", "Pulse", "Aura", "Core"]
            akhiran = ["Labs", "Studio", "Hub", "Sync", "Works", "Verse", "OS", "Craft", "Sphere", "Grid"]
            ide_list = []
            for _ in range(6):
                if gaya == "Futuristik & Modern":
                    ide_list.append(f"{random.choice(awalan)}-{kata_kunci.upper()} {random.choice(akhiran)}")
                elif gaya == "Minimalis & Elegan":
                    ide_list.append(f"{kata_kunci.capitalize()}.{random.choice(akhiran).lower()}")
                else:
                    ide_list.append(f"{random.choice(awalan)}{kata_kunci.capitalize()}!")
            tambah_aktivitas("Generator Ide", f"Membuat ide nama untuk {kata_kunci}", 10)
            for ide in ide_list:
                st.markdown(f'<div class="glass-panel" style="padding:0.8rem 1.2rem;">💎 <b>{ide}</b></div>', unsafe_allow_html=True)

    with tab2:
        kategori_bio = st.selectbox("Pilih Tema Profil / Konten:", ["💻 Developer & Kreator Digital", "📚 Pelajar & Produktivitas", "🎨 Desain & Seni", "🔥 Motivasi & Mindset"])
        if st.button("✨ Buat Bio & Hashtag Siap Pakai", type="primary"):
            bank_bio = {
                "💻 Developer & Kreator Digital": ("Building digital tools & exploring clean code ⚡ | Creator at F-LABS 🚀", "#CodingLife #WebDev #TechCreator #Python #BuildInPublic"),
                "📚 Pelajar & Produktivitas": ("Leveling up 1% every single day 📚✨ | Focus, Learn, Repeat.", "#StudyGram #Productivity #SelfGrowth #FocusMode #DailyProgress"),
                "🎨 Desain & Seni": ("Turning wild ideas into visual experiences 🎨✨ | Minimalist & Modern.", "#UIDesign #CreativeLab #DigitalArt #VisualCraft #DesignInspiration"),
                "🔥 Motivasi & Mindset": ("Dream big, start small, act now. ⚡ Consistency beats talent.", "#Mindset #KeepGoing #SuccessHabits #DailyMotivation #HustleSmart")
            }
            bio, tags = bank_bio[kategori_bio]
            st.markdown(f"""
            <div class="result-box">
                <div><b>Saran Bio Profil:</b></div>
                <div style="font-size:1.15rem; color:#f8fafc; margin:6px 0 12px 0;">"{bio}"</div>
                <div><b>Rekomendasi Hashtag:</b></div>
                <div style="color:#38bdf8; font-family:monospace;">{tags}</div>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        no_wa = st.text_input("Nomor WhatsApp Tujuan (awali dengan 62):", value="6281234567890")
        pesan_wa = st.text_input("Pesan Otomatis:", value="Halo! Saya tertarik berdiskusi mengenai proyek di F-LABS.")
        if st.button("🔗 Buat Tautan WhatsApp (wa.me)", type="primary"):
            nomor_bersih = re.sub(r'\D', '', no_wa)
            link_wa = f"https://wa.me/{nomor_bersih}?text={urllib.parse.quote(pesan_wa)}"
            tambah_aktivitas("Link WA", "Membuat tautan WhatsApp otomatis", 10)
            st.markdown('<div class="result-box"><b>Tautan WhatsApp Siap Bagikan:</b></div>', unsafe_allow_html=True)
            st.code(link_wa, language="text")
