
import streamlit as st
import hmac
import os

# PAGE SETTINGS
st.set_page_config(
    page_title="Merry Christmas! 🎄",
    page_icon="🎄",
    layout="centered"
)

# PRIVATE SETTINGS
ACCESS_CODE = st.secrets["ACCESS_CODE"]
GCASH_NUMBER = st.secrets["GCASH_NUMBER"]
GCASH_NAME = st.secrets.get("GCASH_NAME", "")

# CHRISTMAS DESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(145deg, #061f19, #103c2d, #071c17);
    color: #fff8df;
}

.main .block-container {
    max-width: 650px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #f5d887 !important;
    text-align: center;
}

p {
    color: #fff4dc;
    text-align: center;
}

.christmas-card {
    background: linear-gradient(145deg, #8c1724, #59101b);
    border: 2px solid #e6c36a;
    border-radius: 22px;
    padding: 28px 20px;
    text-align: center;
    box-shadow: 0 8px 30px #0006;
}

.gold {
    color: #ffdc82;
}

.small-text {
    color: #f8e8c5;
    font-size: 14px;
}

div.stButton > button {
    background: #d5ad52;
    color: #173023;
    border-radius: 12px;
    border: none;
    font-weight: bold;
    width: 100%;
    height: 45px;
}

div.stButton > button:hover {
    background: #f3d77e;
    color: #173023;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="christmas-card">
    <h1>🎄 Merry Christmas! 🎄</h1>
    <h3 class="gold">Season of Giving ✨</h3>
    <p>
        May your Christmas be filled with happiness,
        blessings, and wonderful memories!
    </p>
    <p>❄️ 🎁 ⭐ 🎅 ⭐ 🎁 ❄️</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ACCESS CODE
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:

    st.markdown("### 🔐 A Little Christmas Surprise")
    st.write("Enter the special code to open my Christmas page.")

    with st.form("christmas_login"):
        entered_code = st.text_input(
            "🎁 Enter your access code",
            type="password",
            placeholder="Type your secret code here..."
        )

        submitted = st.form_submit_button(
            "🎄 Open Christmas Surprise"
        )

    if submitted:
        if hmac.compare_digest(entered_code, ACCESS_CODE):
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Oops! Incorrect code. Please try again.")

# UNLOCKED PAGE
else:

    st.write("")

    st.markdown("""
    <div class="christmas-card">
        <h1>🎅 Ho Ho Ho!</h1>
        <h2 class="gold">Namamasko po! 🎁</h2>
        <p>
            If you're feeling generous this Christmas,
            here's my GCash information.
        </p>
        <p>
            Any amount is sincerely appreciated.
            No pressure, just spreading Christmas joy!
        </p>
        <h3>Maraming salamat po! ❤️</h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### 💚 My GCash Details")

    if os.path.exists("gcash_qr.png"):
        st.image(
            "gcash_qr.png",
            caption="Scan my GCash QR code to send your pamasko 🎄",
            width=300
        )
    else:
        st.warning("GCash QR image has not been added yet.")

    if GCASH_NAME:
        st.write("**Account Name:**")
        st.code(GCASH_NAME)

    st.write("**GCash Number:**")
    st.code(GCASH_NUMBER)

    st.success("Thank you for your kindness! Merry Christmas! 🎄")

    st.write("")
    st.markdown("""
    <p class="small-text">
        Made with ❤️ and Christmas spirit.
        <br>
        Wishing you a blessed holiday season!
        <br><br>
        ✨ Merry Christmas & Happy New Year! ✨
    </p>
    """, unsafe_allow_html=True)

    if st.button("🔒 Lock Page"):
        st.session_state.unlocked = False
        st.rerun()
