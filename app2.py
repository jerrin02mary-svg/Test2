import streamlit as st

# -------------------------
# PAGE CONFIGURATION
# -------------------------
st.set_page_config(
    page_title="Simple Interest Calculator",
    page_icon="💰",
    layout="centered"
)

# -------------------------
# CUSTOM CSS FOR UI
# -------------------------
custom_css = """
<style>
/* Remove default padding */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Background gradient */
body {
    background: linear-gradient(135deg, #dfe9f3 0%, #ffffff 100%);
}

/* Title styling */
.title-text {
    font-size: 40px;
    text-align: center;
    font-weight: 700;
    background: -webkit-linear-gradient(#0066ff, #00bbff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Card container */
.card {
    background: #ffffff;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    margin-top: 20px;
}

/* Result card */
.result-card {
    background: linear-gradient(135deg, #0072ff, #00d4ff);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    font-size: 22px;
    font-weight: 600;
    margin-top: 20px;
}

/* Animated button */
.stButton>button {
    background-color: #0066ff;
    color: white;
    padding: 12px 20px;
    font-size: 18px;
    border-radius: 10px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    background-color: #0047b3;
    transform: scale(1.05);
}
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# -------------------------
# APP TITLE
# -------------------------
st.markdown("<h1 class='title-text'>Simple Interest Calculator</h1>", unsafe_allow_html=True)
st.write("Calculate Simple Interest using the formula **SI = (P × R × T) / 100**.")

# -------------------------
# INPUT CARD
# -------------------------
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    principal = st.number_input("💵 Enter Principal Amount (P)", min_value=0.0, step=100.0)
    rate = st.number_input("📊 Enter Annual Interest Rate (%) (R)", min_value=0.0, step=0.1)
    time = st.number_input("⏳ Enter Time (T) in years", min_value=0.0, step=0.5)

    calculate = st.button("Calculate Interest")

    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------
# CALCULATION + RESULT CARD
# -------------------------
if calculate:
    simple_interest = (principal * rate * time) / 100
    total_amount = principal + simple_interest

    st.markdown(
        f"""
        <div class='result-card'>
            💰 Simple Interest: <br><span style="font-size:28px;">₹ {simple_interest:,.2f}</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class='result-card'>
            🧾 Total Amount (P + I): <br><span style="font-size:28px;">₹ {total_amount:,.2f}</span>
        </div>
        """,
        unsafe_allow_html=True
    )
