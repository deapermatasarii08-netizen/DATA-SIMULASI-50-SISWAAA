import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# Konfigurasi halaman
# --------------------------------------------------
st.set_page_config(
    page_title="Dashboard Analisis Hasil Tes Siswa",
    layout="wide"
)

st.title("📊 Dashboard Analisis Hasil Tes Siswa")

# --------------------------------------------------
# Upload File
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "Unggah file Excel (.xlsx)",
    type=["xlsx"]
)

if uploaded_file is not None:
    # --------------------------------------------------
    # Load data
    # --------------------------------------------------
    df = pd.read_excel(uploaded_file)

    st.subheader("📄 Data Mentah")
    st.dataframe(df)

    # --------------------------------------------------
    # Identifikasi kolom soal (numerik)
    # --------------------------------------------------
    kolom_numerik = df.select_dtypes(include=["int64", "float64"]).columns

    st.info(f"Jumlah siswa: {len(df)}")
    st.info(f"Jumlah soal: {len(kolom_numerik)}")

    # --------------------------------------------------
    # Statistik Deskriptif
    # --------------------------------------------------
    st.subheader("📈 Statistik Deskriptif")
    st.write(df[kolom_numerik].describe())

    # --------------------------------------------------
    # Rata-rata nilai per soal
    # --------------------------------------------------
    st.subheader("📊 Rata-rata Nilai per Soal")

    rata_soal = df[kolom_numerik].mean()

    fig1, ax1 = plt.subplots(figsize=(10, 4))
    rata_soal.plot(kind="bar", ax=ax1)
    ax1.set_xlabel("Soal")
    ax1.set_ylabel("Rata-rata Nilai")
    ax1.set_title("Rata-rata Nilai Tiap Soal")
    st.pyplot(fig1)

    # --------------------------------------------------
    # Total nilai per siswa
    # --------------------------------------------------
    st.subheader("👤 Distribusi Total Nilai Siswa")

    df["Total_Nilai"] = df[kolom_numerik].sum(axis=1)

    fig2, ax2 = plt.subplots()
    ax2.hist(df["Total_Nilai"], bins=10)
    ax2.set_xlabel("Total Nilai")
    ax2.set_ylabel("Jumlah Siswa")
    ax2.set_title("Distribusi Total Nilai Siswa")
    st.pyplot(fig2)

    # --------------------------------------------------
    # Filter siswa berdasarkan rentang nilai
    # --------------------------------------------------
    st.subheader("🎯 Filter Berdasarkan Total Nilai")

    min_nilai = int(df["Total_Nilai"].min())
    max_nilai = int(df["Total_Nilai"].max())

    rentang = st.slider(
        "Pilih rentang nilai",
        min_nilai,
        max_nilai,
        (min_nilai, max_nilai)
    )

    df_filter = df[
        (df["Total_Nilai"] >= rentang[0]) &
        (df["Total_Nilai"] <= rentang[1])
    ]

    st.dataframe(df_filter)

    # --------------------------------------------------
    # Download hasil analisis
    # --------------------------------------------------
    st.subheader("⬇️ Unduh Data Hasil Analisis")

    csv = df_filter.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download CSV",
        data=csv,
        file_name="hasil_analisis_siswa.csv",
        mime="text/csv"
    )

else:
    st.warning("Silakan unggah file Excel untuk memulai analisis.")