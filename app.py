import asyncio
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from utils import detect_department, get_department_response

# ==========================================================
# Load Environment Variables
# ==========================================================

load_dotenv()

MODEL_NAME = os.getenv("OPENAI_MODEL", "Not Configured")

# ==========================================================
# Streamlit Configuration
# ==========================================================

st.set_page_config(
    page_title="Multi-Agent Customer Support",
    page_icon="🤖",
    layout="wide",
)

# ==========================================================
# Load External CSS
# ==========================================================

css_path = Path(__file__).parent / "styles.css"

if css_path.exists():

    with open(css_path, "r", encoding="utf-8") as css:

        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True,
        )

# ==========================================================
# Header
# ==========================================================

st.markdown(
    """
<div class="dashboard-header">

<div class="dashboard-title">
🤖 Multi-Agent Customer Support
</div>

<div class="dashboard-subtitle">
Powered by Microsoft AutoGen • OpenAI GPT • Streamlit
</div>

<div class="dashboard-description">

Welcome to the AI Customer Support Portal.

Ask questions related to IT, HR, Admin,
Accounts or Compliance.

The Routing Agent will automatically detect
the correct department and assign the request
to the appropriate AI Manager.

</div>

</div>
""",
    unsafe_allow_html=True,
)

# ==========================================================
# Session State
# ==========================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ==========================================================
# Dashboard Layout
# ==========================================================

left_col, right_col = st.columns([1, 3])

# ==========================================================
# LEFT PANEL
# ==========================================================

with left_col:

    # -----------------------------------------------
    # Latest Chat (Fixes NameError)
    # -----------------------------------------------

    latest_chat = (
        st.session_state.chat_history[-1]
        if st.session_state.chat_history
        else None
    )

    # -----------------------------------------------
    # AI Assistant Card
    # -----------------------------------------------

    st.markdown(
        """
        <div class="dashboard-card">

        <h3>🤖 AI Assistant</h3>

        <div class="status-online">
            🟢 System Online
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------------------
    # Model
    # -----------------------------------------------

    st.markdown("### 🧠 AI Model")

    st.markdown(
        f"""
        <div class="info-box">
            {MODEL_NAME}
        </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------------------
    # Active Department
    # -----------------------------------------------

    st.markdown("### 📂 Active Department")

    if latest_chat:

        st.markdown(
            f"""
            <div class="info-box">
                {latest_chat["department"]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <div class="info-box">
                Waiting...
            </div>
            """,
            unsafe_allow_html=True
        )

    # -----------------------------------------------
    # Active Agent
    # -----------------------------------------------

    st.markdown("### 🤖 Active Agent")

    if latest_chat:

        st.markdown(
            f"""
            <div class="info-box">
                {latest_chat["agent"]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <div class="info-box">
                Waiting...
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    # -----------------------------------------------
    # Supported Departments
    # -----------------------------------------------

    st.markdown("### 📋 Supported Departments")

    departments = [
        "💻 IT",
        "🏢 Admin",
        "👨‍💼 HR",
        "💰 Accounts",
        "🛡️ Compliance",
    ]

    for dept in departments:

        st.markdown(
            f"""
            <div class="info-box">
                {dept}
            </div>
            """,
            unsafe_allow_html=True
        )

# ==========================================================
# RIGHT PANEL
# ==========================================================

with right_col:

    st.subheader("💬 Ask Your Question")

    question = st.text_input(
        "Enter your question",
        placeholder="Example: How do I reset my password?",
        label_visibility="collapsed"
    )

    button_col1, button_col2 = st.columns(2)

    with button_col1:

        submit = st.button(
            "📨 Send",
            use_container_width=True
        )

    with button_col2:

        clear = st.button(
            "🗑️ Clear Chat",
            use_container_width=True
        )

    # ------------------------------------------------------
    # Clear Chat
    # ------------------------------------------------------

    if clear:

        st.session_state.chat_history = []

        st.rerun()

    # ------------------------------------------------------
    # Process User Question
    # ------------------------------------------------------

    if submit and question.strip():

        with st.spinner(
            "🤖 Routing your request to the appropriate department..."
        ):

            department = asyncio.run(
                detect_department(question)
            )

            agent_name, answer = asyncio.run(
                get_department_response(
                    department,
                    question
                )
            )

            st.session_state.chat_history.append(
                {
                    "question": question,
                    "department": department,
                    "agent": agent_name,
                    "answer": answer,
                }
            )

            # Refresh immediately so the left dashboard
            # shows the latest Department and Agent.
            st.rerun()

    # ======================================================
    # Conversation
    # ======================================================

    st.markdown("---")
    st.subheader("💬 Conversation")

    if not st.session_state.chat_history:

        st.info(
            "👋 Welcome! Ask your first question to start the conversation."
        )

    else:

        for chat in reversed(st.session_state.chat_history):

            with st.container(border=True):

                st.markdown("### 👤 User")
                st.write(chat["question"])

                col1, col2 = st.columns(2)

                with col1:
                    st.success(
                        f"📂 Department : {chat['department']}"
                    )

                with col2:
                    st.info(
                        f"🤖 Agent : {chat['agent']}"
                    )

                st.markdown("### 💬 Response")

                st.write(chat["answer"])

                st.markdown("")

# ==========================================================
# Footer
# ==========================================================

st.markdown("---")

footer_col1, footer_col2, footer_col3 = st.columns([2, 3, 2])

with footer_col2:

    st.markdown(
        """
        <div style="text-align:center;color:gray;font-size:14px;padding:10px;">

        🤖 <b>Multi-Agent Customer Support</b><br>

        Powered by Microsoft AutoGen | Streamlit | OpenAI GPT

        </div>
        """,
        unsafe_allow_html=True,
    )