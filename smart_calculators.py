import streamlit as st
import math
import statistics

def render_utilitas_hitung(tambah_aktivitas):
    st.markdown("""
    <div class="glass-panel">
        <h2>🧮 Utilitas Hitung Cepat, Konverter & Patungan</h2>
        <p style="color:#94a3b8;">Alat bantu hitung praktis untuk kebutuhan harian: bagi tagihan patungan, konversi satuan, dan kalkulator cepat.</p>
    </div>
    """, unsafe_allow_html=True)

    t1, t2, t3 = st.tabs(["🍕 Patungan & Diskon", "🔄 Konverter Satuan & Data", "📐 Kalkulator & Statistik"])

    with t1:
        c1, c2, c3 = st.columns(3)
        tagihan = c1.number_input("Total Tagihan (Rp):", value=180000, step=10000)
        orang = c2.number_input("Jumlah Orang:", min_value=1, value=3)
        diskon = c3.number_input("Diskon (%):", value=10.0)
        if st.button("💸 Hitung Patungan Akhir", type="primary"):
            setelah_diskon = tagihan * (1 - diskon / 100)
            per_orang = setelah_diskon / orang
            tambah_aktivitas("Split Bill", f"Menghitung patungan {orang} orang", 10)
            st.markdown(f"""
            <div class="result-box">
                <div>Total Setelah Diskon: <b>Rp {setelah_diskon:,.0f}</b></div>
                <div class="result-value">Rp {per_orang:,.0f} / orang</div>
            </div>
            """, unsafe_allow_html=True)

    with t2:
        jenis = st.selectbox("Pilih Jenis Konversi:", ["🌡️ Suhu (Celcius ➔ Fahrenheit & Kelvin)", "💾 Data Digital (MB ➔ GB & TB)", "📏 Jarak (Km ➔ Meter & Mil)"])
        val = st.number_input("Nilai Awal:", value=100.0)
        if "Suhu" in jenis:
            a, b = st.columns(2)
            a.metric("Fahrenheit", f"{(val * 9/5) + 32:.2f} °F")
            b.metric("Kelvin", f"{val + 273.15:.2f} K")
        elif "Data" in jenis:
            a, b = st.columns(2)
            a.metric("Gigabyte (GB)", f"{val / 1024:.4f} GB")
            b.metric("Terabyte (TB)", f"{val / (1024**2):.6f} TB")
        else:
            a, b = st.columns(2)
            a.metric("Meter (m)", f"{val * 1000:,.0f} m")
            b.metric("Mil (mi)", f"{val * 0.621371:.4f} mi")

    with t3:
        data_str = st.text_input("Masukkan deretan angka (pisahkan koma):", value="75, 80, 85, 90, 95")
        if st.button("📊 Analisis Angka", type="primary"):
            try:
                nums = [float(x.strip()) for x in data_str.split(",") if x.strip()]
                if len(nums) >= 2:
                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("Total", f"{sum(nums):.2f}")
                    m2.metric("Rata-rata", f"{statistics.mean(nums):.2f}")
                    m3.metric("Nilai Tengah", f"{statistics.median(nums):.2f}")
                    m4.metric("Tertinggi", f"{max(nums):.2f}")
            except ValueError:
                st.error("Masukkan angka yang valid dipisahkan koma.")
