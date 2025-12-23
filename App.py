import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Kuiz Tatabahasa SPM",
    page_icon="📝",
    layout="centered"
)

# --- CSS STYLING ---
st.markdown("""
    <style>
    .big-font { font-size:20px !important; font-weight: bold; }
    .success { color: green; }
    .error { color: red; }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🇲🇾 Latih Tubi Tatabahasa: Tingkatan 4")
st.caption("Fokus: Bentuk Kata & Golongan Kata | Format: SPM Kertas 2")
st.divider()

# --- SIDEBAR (USER INFO) ---
with st.sidebar:
    st.header("Maklumat Pelajar")
    nama = st.text_input("Nama Anda:")
    kelas = st.text_input("Kelas:")
    st.info("Sila jawab semua soalan. Tekan 'Semak Jawapan' untuk melihat markah.")

# --- DATA (THE QUIZ CONTENT) ---
# We store answers in lowercase for easy checking
quiz_data = {
    "q1_majmuk": ["tanggungjawab", "warganegara"],
    "q1_ganda": ["jiran-tetangga", "kura-kura"],
    "q2_awalan": ["berkembang", "menjadi", "terjamin"],
    "q2_apitan": ["memperkenalkan", "memajukan", "penambahbaikan"]
}

# --- SECTION A: BENTUK KATA ---
st.header("Bahagian A: Bentuk Kata")
st.write("""
**Petikan:**
*"Generasi muda kini semakin leka dengan gajet canggih sehingga mengabaikan **tanggungjawab** sosial mereka...
Kerjasama yang erat antara masyarakat majmuk mampu membentuk **warganegara** yang berintegriti.
Janganlah kita bersikap **kura-kura** dalam perahu..."*
""")

st.subheader("Latihan 1: Ekstraksi Kata")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**1. Kata Majmuk**")
    ans_majmuk_1 = st.text_input("Kata Majmuk 1", key="m1").lower().strip()
    ans_majmuk_2 = st.text_input("Kata Majmuk 2", key="m2").lower().strip()

with col2:
    st.markdown("**2. Kata Ganda**")
    ans_ganda_1 = st.text_input("Kata Ganda 1", key="g1").lower().strip()
    ans_ganda_2 = st.text_input("Kata Ganda 2", key="g2").lower().strip()

# --- SECTION B: GOLONGAN KATA ---
st.divider()
st.header("Bahagian B: Golongan Kata")

st.subheader("Latihan 2: Tukar Kata Nama kepada Kata Kerja")

q3_ans = st.selectbox("1. Pementasan (Tukar kepada Kata Kerja):", 
                      ["Sila Pilih", "Mementaskan", "Dipentaskan", "Pentas"])
q4_ans = st.selectbox("2. Tuntutan (Tukar kepada Kata Kerja):", 
                      ["Sila Pilih", "Menuntut", "Dituntut", "Penuntut"])

st.divider()

# --- SCORING LOGIC ---
if st.button("Hantar & Semak Jawapan"):
    score = 0
    total = 6 # Simple scoring for demo

    st.subheader("📊 Keputusan Analisis")

    # Check Kata Majmuk
    if ans_majmuk_1 in quiz_data["q1_majmuk"] or ans_majmuk_2 in quiz_data["q1_majmuk"]:
        score += 1
        st.success(f"✅ Kata Majmuk diterima.")
    else:
        st.error(f"❌ Kata Majmuk kurang tepat. Jawapan: {', '.join(quiz_data['q1_majmuk'])}")

    # Check Kata Ganda
    if ans_ganda_1 in quiz_data["q1_ganda"] or ans_ganda_2 in quiz_data["q1_ganda"]:
        score += 1
        st.success(f"✅ Kata Ganda diterima.")
    else:
        st.error(f"❌ Kata Ganda kurang tepat. Jawapan: {', '.join(quiz_data['q1_ganda'])}")

    # Check Kata Kerja (Simple check)
    if q3_ans == "Mementaskan":
        score += 1
        st.success("✅ 'Mementaskan' adalah betul.")
    else:
        st.error("❌ Salah. Jawapan: Mementaskan")
        
    if q4_ans == "Menuntut":
        score += 1
        st.success("✅ 'Menuntut' adalah betul.")
    else:
        st.error("❌ Salah. Jawapan: Menuntut")

    # Final Score Display
    st.balloons()
    st.metric(label="Markah Anda", value=f"{score}/4")
    
    if nama:
        st.write(f"Tahniah, {nama}! Teruskan usaha.")

