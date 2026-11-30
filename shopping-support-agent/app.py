
import streamlit as st
from customer_agent import custom_support


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ShopAssist | Customer Support",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# LOAD CUSTOM CSS
# =====================================================

def load_css():
    with open("styles/style.css", "r") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================================
# EXTRACT AGENT RESPONSE
# =====================================================

def extract_text(response) -> str:
    """Convert agent responses into plain text."""

    if isinstance(response, str):
        return response

    content = getattr(response, "content", response)

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

        for block in content:
            if isinstance(block, str):
                parts.append(block)

            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))

        return "\n".join(p for p in parts if p)

    return str(content)


# =====================================================
# PROCESS CUSTOMER QUESTION
# =====================================================

def process_question(question: str):

    # Save customer message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Call existing backend
    with st.chat_message("assistant", avatar="🛍️"):

        with st.spinner("Checking that for you..."):

            try:
                response = custom_support(question)
                answer = extract_text(response)

            except Exception as e:
                answer = f"Sorry, something went wrong: {e}"

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
        <div class="sidebar-brand">
            <div class="brand-icon">S</div>
            <div>
                <h2>ShopAssist</h2>
                <p>AI CUSTOMER SUPPORT</p>
            </div>
        </div>

        <div class="sidebar-status">
            <span class="status-dot"></span>
            Customer support available
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🛒 Your Shopping Assistant")

    st.markdown("""
        <div class="sidebar-description">
            Your personal assistant for order tracking,
            cancellations and shopping support.
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Quick Navigation")

    if st.button("📦  Track an Order", use_container_width=True):
        process_question("I want to check my order status.")
        st.rerun()

    if st.button("↩️  Cancel an Order", use_container_width=True):
        process_question("I want to cancel my order.")
        st.rerun()

    if st.button("💬  General Support", use_container_width=True):
        process_question("I need help with my order.")
        st.rerun()

    st.markdown("---")

    if st.button("🗑️  Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
        <div class="sidebar-footer">
            <div class="footer-icon">✦</div>
            <p>SMART SHOPPING EXPERIENCE</p>
            <span>Powered by AI</span>
        </div>
    """, unsafe_allow_html=True)



# =====================================================
# MAIN HEADER
# =====================================================

# st.markdown(
#     textwrap.dedent("""
#     <div class="hero-section">

#         <div class="hero-tag">
#             <span class="status-dot"></span>
#             YOUR PERSONAL SHOPPING ASSISTANT
#         </div>

#         <h1>
#             Shopping made <span>simpler.</span>
#         </h1>

#         <p>
#             Need help with an order? We're here to help.
#             Track deliveries, manage cancellations and get answers.
#         </p>

#     </div>
#     """),
#     unsafe_allow_html=True
# )


# =====================================================
# QUICK ACTION CARDS
# =====================================================

if not st.session_state.messages:

    st.markdown("""
        <div class="section-heading">
            <h3>How can we help you today?</h3>
            <p>Choose an option to get started.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        st.markdown("""
            <div class="action-card track-card">
                <div class="action-icon">📦</div>
                <h3>Track Your Order</h3>
                <p>
                    Check your order status and
                    find out where your package is.
                </p>
                <span>ORDER TRACKING →</span>
            </div>
        """, unsafe_allow_html=True)

        track_clicked = st.button(
            "Track an Order",
            key="track_order",
            use_container_width=True
        )

    with col2:

        st.markdown("""
            <div class="action-card cancel-card">
                <div class="action-icon">↩️</div>
                <h3>Cancel an Order</h3>
                <p>
                    Need to cancel a purchase?
                    Let us help you with the process.
                </p>
                <span>ORDER CANCELLATION →</span>
            </div>
        """, unsafe_allow_html=True)

        cancel_clicked = st.button(
            "Cancel an Order",
            key="cancel_order",
            use_container_width=True
        )

    with col3:

        st.markdown("""
            <div class="action-card help-card">
                <div class="action-icon">💬</div>
                <h3>General Support</h3>
                <p>
                    Have a question? Talk to your
                    AI shopping assistant.
                </p>
                <span>GET ASSISTANCE →</span>
            </div>
        """, unsafe_allow_html=True)

        help_clicked = st.button(
            "Get Support",
            key="general_support",
            use_container_width=True
        )

    # Process selected quick action

    if track_clicked:
        process_question("I want to check my order status.")
        st.rerun()

    elif cancel_clicked:
        process_question("I want to cancel my order.")
        st.rerun()

    elif help_clicked:
        process_question("I need help with my order.")
        st.rerun()


# =====================================================
# CHAT HISTORY
# =====================================================

st.markdown('<div class="chat-section">', unsafe_allow_html=True)

for msg in st.session_state.messages:

    if msg["role"] == "user":
        avatar = "🧑"
    else:
        avatar = "🛍️"

    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

st.markdown("</div>", unsafe_allow_html=True)


# =====================================================
# CHAT INPUT
# =====================================================

question = st.chat_input(
    "Ask about your order or anything else..."
)

if question:
    process_question(question)
    st.rerun()


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
    <div class="main-footer">
        <span>✦</span>
        ShopAssist AI
        <div>YOUR SHOPPING EXPERIENCE, SIMPLIFIED.</div>
    </div>
""", unsafe_allow_html=True)
