import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AskHeal",
    page_icon="🩺",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------
st.markdown("""
<style>

.main {
    background-color:#F4F8FF;
}

.hero {
    background: linear-gradient(90deg,#2563EB,#1D4ED8);
    padding:45px;
    border-radius:18px;
    color:white;
    text-align:center;
    margin-bottom:30px;
}

.card{
    background:white;
    border-radius:15px;
    padding:25px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.08);
    text-align:center;
    height:250px;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Hero Section
# --------------------------------------------------

st.markdown("""
<div class="hero">

<h1>🩺 AskHeal</h1>

<h3>Your AI Healthcare Assistant</h3>

<p>
Understand prescriptions and health reports using Artificial Intelligence.
</p>

</div>
""", unsafe_allow_html=True)

st.button("🚀 Upload Your First Report", use_container_width=True)

st.write("")

# --------------------------------------------------
# Features
# --------------------------------------------------

st.header("✨ What AskHeal Can Do")

col1,col2,col3=st.columns(3)

with col1:
    st.markdown("""
<div class="card">
<h1>📄</h1>

<h4>Prescription Analysis</h4>

Explain medicines

Identify dosage

Show precautions

Highlight side effects

</div>
""",unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="card">
<h1>🩺</h1>

<h4>Lab Report Analysis</h4>

Explain abnormal values

Simple language

Health summaries

Charts

</div>
""",unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="card">
<h1>🤖</h1>

<h4>AI Health Assistant</h4>

Ask questions

Understand reports

Medicine guidance

Educational tips

</div>
""",unsafe_allow_html=True)

st.write("")
st.write("")

# --------------------------------------------------
# About
# --------------------------------------------------

st.header("💙 About AskHeal")

st.write("""
AskHeal is an AI-powered educational platform that helps users understand
their prescriptions and laboratory reports.

It is designed to simplify medical information using Artificial Intelligence.

⚠️ **Important:** AskHeal is for educational purposes only and does not replace advice from a qualified healthcare professional.
""")

st.divider()

st.markdown(
    "<div class='footer'>Made with ❤️ using Python & Streamlit</div>",
    unsafe_allow_html=True
)