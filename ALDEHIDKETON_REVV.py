import streamlit as st
import pandas as pd

st.set_page_config(page_title="Identifikasi Aldehid dan Keton", page_icon="🧪", layout="wide")

st.markdown("""
<style>
.stApp{
background: linear-gradient(135deg,#0ea5e9,#2563eb,#7c3aed);
}
section[data-testid="stSidebar"]{
background:#111827;
}
h1,h2,h3,p,li,label{
color:white !important;
}
.card{
background:rgba(255,255,255,0.15);
backdrop-filter:blur(10px);
padding:20px;
border-radius:20px;
margin-bottom:15px;
}
</style>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("📚 Menu",[
"🏠 Beranda",
"📖 Teori Dasar",
"⚗️ Pereaksi Identifikasi",
"🧪 Simulasi Praktikum",
"🧬 Hemiasetal & Asetal",
"📝 Kesimpulan"
])

if menu=="🏠 Beranda":
    st.title("🧪 IDENTIFIKASI ALDEHID DAN KETON")
    st.markdown("""
    <div class="card">
    Website pembelajaran untuk memahami aldehid dan keton,
    metode identifikasi, simulasi praktikum, serta konsep hemiasetal dan asetal.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>👥 Kelompok 6</h3>
    Arrobia<br>Rafi<br>Syaila<br>Syifa M<br>Yusela
    </div>
    """, unsafe_allow_html=True)

elif menu=="📖 Teori Dasar":
    st.title("📖 Teori Dasar Aldehid dan Keton")
    st.markdown("""
    ### Aldehid
    Aldehid memiliki gugus fungsi -CHO dan gugus karbonil berada di ujung rantai karbon.

    ### Keton
    Keton memiliki gugus fungsi R-CO-R' dan gugus karbonil berada di tengah rantai karbon.

    ### Sifat Aldehid
    - Mudah dioksidasi
    - Bersifat polar
    - Larut dalam air untuk rantai pendek
    - Bereaksi positif pada Tollens, Fehling, dan Schiff

    ### Sifat Keton
    - Lebih stabil terhadap oksidasi
    - Bersifat polar
    - Larut dalam air untuk rantai pendek
    - Umumnya negatif pada Tollens, Fehling, dan Schiff
    """)

elif menu=="⚗️ Pereaksi Identifikasi":
    st.title("⚗️ Pereaksi Identifikasi")

    st.subheader("Pereaksi Tollens")
    st.write("Mengandung ion Ag⁺. Aldehid mereduksi Ag⁺ menjadi Ag sehingga terbentuk cermin perak.")

    st.subheader("Pereaksi Fehling")
    st.write("Mengandung ion Cu²⁺. Aldehid mereduksi Cu²⁺ menjadi Cu₂O yang berwarna merah bata.")

    st.subheader("Pereaksi Schiff")
    st.write("Digunakan untuk mendeteksi gugus aldehid melalui perubahan warna menjadi magenta.")

elif menu=="🧪 Simulasi Praktikum":
    st.title("🧪 Simulasi Praktikum")

    sampel = st.selectbox("Pilih Sampel",["Formaldehid","Asetaldehid","Aseton","Butanon"])

    if st.button("🔬 Jalankan Pengujian"):
        if sampel in ["Formaldehid","Asetaldehid"]:
            st.success("Tollens: Positif")
            st.success("Fehling: Positif")
            st.success("Schiff: Positif")

            st.markdown("""
            ### Mengapa Bereaksi?
            **Tollens:** aldehid mudah dioksidasi sehingga mereduksi Ag⁺ menjadi Ag.
            
            **Fehling:** aldehid mereduksi Cu²⁺ menjadi Cu₂O merah bata.
            
            **Schiff:** aldehid bereaksi dengan pereaksi Schiff sehingga muncul warna magenta.
            
            **Kesimpulan:** sampel termasuk aldehid.
            """)
        else:
            st.error("Tollens: Negatif")
            st.error("Fehling: Negatif")
            st.error("Schiff: Negatif")

            st.markdown("""
            ### Mengapa Tidak Bereaksi?
            **Tollens:** keton tidak mampu mereduksi Ag⁺.
            
            **Fehling:** keton tidak mampu mereduksi Cu²⁺.
            
            **Schiff:** keton tidak memiliki gugus aldehid bebas.
            
            **Kesimpulan:** sampel termasuk keton.
            """)

elif menu=="🧬 Hemiasetal & Asetal":
    st.title("🧬 Hemiasetal dan Asetal")

    st.markdown("""
    ### Apa itu Hemiasetal?
    Hemiasetal terbentuk ketika aldehid atau keton bereaksi dengan satu molekul alkohol.

    ### Apa itu Asetal?
    Asetal terbentuk ketika hemiasetal bereaksi lagi dengan alkohol dalam suasana asam.

    ### Mengapa Penting?
    Pereaksi Tollens, Fehling, dan Schiff bekerja dengan mengenali gugus karbonil atau sifat khas aldehid.

    Jika aldehid berubah menjadi hemiasetal atau asetal:
    - Gugus karbonil menjadi tersamarkan.
    - Reaksi menjadi lebih lambat.
    - Hasil positif bisa melemah.
    - Dapat terjadi negatif palsu.

    Karena itu pemahaman hemiasetal dan asetal membantu praktikan menginterpretasikan hasil praktikum dengan benar.
    """)

elif menu=="📝 Kesimpulan":
    st.title("📝 Kesimpulan")

    st.markdown("""
    Aldehid dan keton sama-sama memiliki gugus karbonil, tetapi menunjukkan sifat kimia yang berbeda.

    Aldehid mudah dioksidasi sehingga memberikan hasil positif pada Tollens, Fehling, dan Schiff. Keton lebih stabil sehingga umumnya memberikan hasil negatif.

    Hemiasetal dan asetal dapat menyamarkan gugus karbonil sehingga memengaruhi hasil identifikasi. Oleh karena itu hasil praktikum harus dianalisis dengan memahami teori yang mendasarinya.
    """)
