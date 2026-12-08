import streamlit as st
from datetime import datetime
from caesar_cipher import encrypt, decrypt

st.set_page_config(
    page_title="Caesar Cipher | Cryptography Lab",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #08111f 0%, #101b31 55%, #101329 100%);
    color: #edf4ff;
}
section[data-testid="stSidebar"] {
    background: #0b1424;
    border-right: 1px solid #263752;
}
.block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px;}
.hero {
    padding: 1.7rem 1.9rem; border-radius: 18px;
    background: linear-gradient(110deg, rgba(26,55,94,.95), rgba(54,35,91,.88));
    border: 1px solid #3c5782; margin-bottom: 1.2rem;
}
.hero h1 { color: #ffffff; margin-bottom: .35rem; }
.hero p { color: #d3e3ff; font-size: 1.05rem; margin-bottom: 0; }
.metric-card {
    background: rgba(19,34,57,.9); border: 1px solid #2b4264;
    padding: 1rem 1.2rem; border-radius: 14px; min-height: 105px;
}
.metric-label { color: #9fb5d5; font-size: .9rem; }
.metric-value { color: #ffffff; font-size: 1.5rem; font-weight: 700; }
.result-card {
    background: #0d1d30; border: 1px solid #2e6992;
    border-radius: 14px; padding: 1rem 1.2rem; margin-top: .8rem;
}
.small-note { color: #a9bad2; font-size: .88rem; }
h1, h2, h3 { color: #f4f7ff; }
div.stButton > button {
    border-radius: 10px; font-weight: 650; min-height: 2.7rem;
}
</style>
""", unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

def add_history(operation, message, shift, result):
    st.session_state.history.insert(0, {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Operation": operation,
        "Input": message,
        "Shift": shift,
        "Result": result,
    })
    st.session_state.history = st.session_state.history[:20]

with st.sidebar:
    st.markdown("## 🔐 CryptoLab")
    st.caption("CLASSICAL CRYPTOGRAPHY")
    page = st.radio(
        "NAVIGATION",
        ["Home", "Encrypt", "Decrypt", "History", "How It Works", "About"],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("**Project**")
    st.caption("Caesar Cipher Encryption & Decryption")
    st.caption("Built with Python + Streamlit")

if page == "Home":
    st.markdown("""
    <div class="hero">
      <h1>Caesar Cipher Security Tool</h1>
      <p>Explore classical cryptography with an interactive encryption and decryption laboratory.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Welcome to the Cryptography Lab")
    st.write(
        "Use this educational tool to transform a message by shifting each "
        "letter through the alphabet. Choose a shift value, encrypt a message, "
        "or reverse the process to decrypt it."
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-card"><div class="metric-label">CORE METHOD</div><div class="metric-value">Substitution</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><div class="metric-label">ALPHABET SIZE</div><div class="metric-value">26 letters</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><div class="metric-label">TOOL TYPE</div><div class="metric-value">Educational</div></div>', unsafe_allow_html=True)

    st.markdown("### Get started")
    left, right = st.columns(2)
    with left:
        st.info("**Encrypt a message**\n\nShift letters forward using a number you choose.")
        if st.button("Open Encryption", use_container_width=True):
            st.session_state["navigation_hint"] = "Encrypt"
            st.rerun()
    with right:
        st.info("**Decrypt a message**\n\nShift letters backward to recover the original text.")
        if st.button("Open Decryption", use_container_width=True):
            st.session_state["navigation_hint"] = "Decrypt"
            st.rerun()
    st.caption("Tip: HELLO encrypted with a shift of 3 becomes KHOOR.")

elif page in ("Encrypt", "Decrypt"):
    is_encrypt = page == "Encrypt"
    st.markdown(f"## {'🛡️ Message Encryption' if is_encrypt else '🔓 Message Decryption'}")
    st.write(
        "Enter your message and a shift value. Letters are transformed; "
        "spaces, digits, punctuation, and other characters remain unchanged."
    )
    with st.form("cipher_form", clear_on_submit=False):
        message = st.text_area(
            "Enter your message",
            placeholder="Example: Hello World",
            height=150,
            key=f"{page.lower()}_message",
        )
        shift = st.number_input(
            "Shift value",
            min_value=-1000000,
            max_value=1000000,
            value=3,
            step=1,
            help="Positive values shift forward. Negative values shift backward.",
        )
        submitted = st.form_submit_button(
            "Encrypt Message" if is_encrypt else "Decrypt Message",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not message:
            st.warning("Please enter a message before continuing.")
        else:
            result = encrypt(message, int(shift)) if is_encrypt else decrypt(message, int(shift))
            operation = "Encrypt" if is_encrypt else "Decrypt"
            add_history(operation, message, int(shift), result)
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            st.success("Encryption completed!" if is_encrypt else "Decryption completed!")
            st.markdown("**Encrypted message**" if is_encrypt else "**Decrypted message**")
            st.code(result, language=None)
            st.caption("Use the copy icon on the code block to copy the result.")
            st.markdown("</div>", unsafe_allow_html=True)

elif page == "History":
    st.markdown("## 🧾 Session History")
    st.write("Recent operations are kept in this browser session only and are not saved to a database.")
    if st.session_state.history:
        st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
        if st.button("Clear History", type="secondary"):
            st.session_state.history = []
            st.success("Session history cleared.")
            st.rerun()
    else:
        st.info("No operations yet. Encrypt or decrypt a message to see it here.")

elif page == "How It Works":
    st.markdown("## ⚙️ How Caesar Cipher Works")
    st.write(
        "Caesar Cipher is a classical substitution cipher. Each alphabetic "
        "character is replaced by another character a fixed number of places away."
    )
    st.latex(r"E(x) = (x + k) \bmod 26")
    st.write("**Encryption:** shift each letter forward by `k` positions.")
    st.latex(r"D(x) = (x - k) \bmod 26")
    st.write("**Decryption:** shift each letter backward by the same `k` positions.")
    st.markdown("### Example: shift = 3")
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    shifted = alphabet[3:] + alphabet[:3]
    col1, col2 = st.columns(2)
    with col1:
        st.code("Plain : " + alphabet)
    with col2:
        st.code("Cipher: " + shifted)
    st.info("Example: A → D, B → E, C → F. The alphabet wraps around, so X → A, Y → B, Z → C.")

elif page == "About":
    st.markdown("## ℹ️ About This Project")
    st.write(
        "This project demonstrates the fundamentals of classical cryptography "
        "using Python. It separates the cipher logic from the Streamlit interface "
        "so the algorithm can also be tested independently."
    )
    st.markdown("### Technologies")
    st.markdown("- **Python 3:** core encryption and decryption logic\n- **Streamlit:** interactive web dashboard\n- **unittest:** automated tests")
    st.markdown("### Learning outcomes")
    st.markdown("- Substitution ciphers and modular arithmetic\n- Character encoding with `ord()` and `chr()`\n- Python functions, loops, and validation\n- Building and testing a small interactive application")
    st.warning(
        "Security limitation: Caesar Cipher is not secure for real-world or "
        "sensitive information. It has only 26 possible shifts and can be "
        "broken easily. Use modern, vetted cryptographic tools for actual security."
    )

st.divider()
st.markdown(
    '<p class="small-note">Caesar Cipher Cryptography Lab · Educational project · '
    'Messages in history remain only for the current session.</p>',
    unsafe_allow_html=True,
)
