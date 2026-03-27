import streamlit as st
import random
from datetime import datetime

st.set_page_config(
    page_title="InspirFakta Harian",
    page_icon="🌟",
    layout="centered"
)

# CSS Elegan
st.markdown("""
    <style>
    .main {background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);}
    .card {
        background: white;
        padding: 30px;
        border-radius: 24px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.08);
        margin: 20px 0;
        border: 2px solid #bae6fd;
    }
    .title {font-size: 2.4em; font-weight: 700; color: #1e40af; text-align: center;}
    .subtitle {text-align: center; color: #64748b; font-size: 1.1em;}
    .author {font-style: italic; color: #64748b; margin-top: 15px;}
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="title">🌟 InspirFakta Harian</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Fakta Pengetahuan + Inspirasi untuk harimu</p>', unsafe_allow_html=True)

# Database yang lebih kaya
if 'data' not in st.session_state:
    st.session_state.data = {
        "fakta": [
            {"kategori": "Sains", "teks": "Madu tidak pernah basi. Arkeolog menemukan madu di piramida Mesir yang masih bisa dimakan setelah 3000 tahun.", "author": "Fakta Sejarah"},
            {"kategori": "Hewan", "teks": "Octopus memiliki 3 jantung dan darahnya berwarna biru.", "author": "Biologi"},
            {"kategori": "Indonesia", "teks": "Indonesia memiliki lebih dari 17.000 pulau.", "author": "Geografi"},
            {"kategori": "Manusia", "teks": "Manusia menghabiskan rata-rata 6 bulan hidupnya hanya untuk menunggu lampu merah.", "author": "Fakta Kehidupan"},
            {"kategori": "Alam", "teks": "Pohon tertinggi di dunia mencapai tinggi 115,92 meter.", "author": "Rekor Dunia"},
        ],
        "inspirasi_id": [
            {"teks": "Bersakit-sakit dahulu, bersenang-senang kemudian.", "author": "Pepatah Indonesia"},
            {"teks": "Di mana ada kemauan, di situ ada jalan.", "author": "Pepatah"},
            {"teks": "Kegagalan adalah guru terbaik.", "author": "Motivasi"},
            {"teks": "Setiap hari adalah kesempatan baru untuk menjadi lebih baik.", "author": "Inspirasi Harian"},
            {"teks": "Jangan takut gagal, takutlah saat tidak mencoba.", "author": "Anonymous"},
        ],
        "inspirasi_en": [
            {"teks": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
            {"teks": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
            {"teks": "Success is not final, failure is not fatal.", "author": "Winston Churchill"},
        ]
    }

# JavaScript untuk TTS dan efek suara
st.components.v1.html("""
<script>
function speak(text, lang) {
    if ('speechSynthesis' in window) {
        speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance(text);
        u.lang = lang;
        u.rate = 0.94;
        u.pitch = 1.05;
        speechSynthesis.speak(u);
    }
}
function playClick() {
    new Audio('https://assets.mixkit.co/sfx/preview/270/270-preview.mp3').play();
}
</script>
""", height=0)

# Sidebar
with st.sidebar:
    st.header("🎛️ Pengaturan")
    tab = st.radio("Pilih Konten", ["Fakta Hari Ini", "Kata Inspirasi"])
    bahasa = st.selectbox("Bahasa", ["Indonesia", "English"])
    suara_gender = st.radio("Suara", ["Wanita", "Pria"], horizontal=True)
    
    lang_code = "id-ID" if bahasa == "Indonesia" else "en-US"

# ====================== TAMPILAN ======================
if tab == "Fakta Hari Ini":
    st.subheader("📅 Fakta Hari Ini")
    today = datetime.now().strftime("%Y%m%d")
    random.seed(today)
    item = random.choice(st.session_state.data["fakta"])
    
    st.markdown(f"""
    <div class="card">
        <h3>🌟 {item['kategori']}</h3>
        <p style="font-size: 1.2em; line-height: 1.7;">{item['teks']}</p>
        <p class="author">— {item['author']}</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔊 FaktaBot Bacakan Fakta Ini", type="primary"):
        st.components.v1.html(f'<script>playClick(); speak("{item["teks"]}", "{lang_code}");</script>', height=0)

elif tab == "Kata Inspirasi":
    st.subheader("💡 Kata Inspirasi Hari Ini")
    key = "inspirasi_id" if bahasa == "Indonesia" else "inspirasi_en"
    item = random.choice(st.session_state.data[key])
    
    st.markdown(f"""
    <div class="card">
        <p style="font-size: 1.3em; font-style: italic; line-height: 1.8;">“{item['teks']}”</p>
        <p class="author">— {item['author']}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔊 Bacakan Inspirasi", type="primary"):
            st.components.v1.html(f'<script>playClick(); speak("{item["teks"]}", "{lang_code}");</script>', height=0)
    with col2:
        if st.button("🎲 Inspirasi Lain"):
            st.rerun()

st.divider()
st.caption("🌟 InspirFakta Harian • Fakta & Inspirasi setiap hari | Dibuat dengan Streamlit")
