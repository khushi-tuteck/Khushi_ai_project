import streamlit as st
import requests
from PIL import Image

# ================= PAGE CONFIG =================
st.set_page_config(page_title="AI Chat Engine", page_icon="🧠", layout="wide")

# ================= CUSTOM CSS =================
st.markdown("""
<style>
body {
    background-color: #0b1220;
    color: #e0e0e0;
    font-family: 'Segoe UI', Roboto, sans-serif;
}
section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #2d3748;
}
.sidebar-header {
    color: #00ffff;
    font-size: 1.3rem;
    font-weight: bold;
    padding: 15px;
}
.sidebar-item {
    padding: 8px 15px;
    border-radius: 6px;
    margin: 4px 0;
    cursor: pointer;
    color: #e2e8f0;
}
.sidebar-item:hover {
    background-color: #1f2937;
}
.sidebar-search input {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 8px !important;
}
.user-bubble {
    background-color: #3b82f6;
    color: white;
    border-radius: 15px 15px 0 15px;
    padding: 10px 15px;
    margin: 10px 0;
    width: fit-content;
    align-self: flex-end;
    max-width: 80%;
}
.bot-bubble {
    background-color: #1f2937;
    color: #f1f5f9;
    border-radius: 15px 15px 15px 0;
    padding: 10px 15px;
    margin: 10px 0;
    width: fit-content;
    align-self: flex-start;
    max-width: 80%;
}
.stChatInputContainer {
    background-color: #0f172a !important;
}
.main-title {
    text-align: center;
    color: #06b6d4;
    font-size: 2rem;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.markdown("<div class='sidebar-header'>👤 Khushi AI</div>", unsafe_allow_html=True)

# New chat button
if st.sidebar.button("➕ New Chat"):
    st.session_state.messages = []

# Search bar
search_query = st.sidebar.text_input(
    "🔍 Search chats",
    key="search_bar",
    placeholder="Search chat history...",
    label_visibility="collapsed"
)

# Dummy chat titles
st.sidebar.markdown("---")
chat_titles = ["Explainable AI Assistant", "Data Cleanup Bot", "SQL Helper", "Policy Engine"]
for chat in chat_titles:
    st.sidebar.markdown(f"<div class='sidebar-item'>{chat}</div>", unsafe_allow_html=True)
st.sidebar.markdown("<hr>", unsafe_allow_html=True)
st.sidebar.caption("💡 Custom Chat Interface © 2025")

# ================= HEADER =================
st.markdown("<div class='main-title'>💬 Explainable & Responsible AI Chat</div>", unsafe_allow_html=True)
st.write("---")

# ================= SESSION STATE =================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ================= FILE UPLOAD =================
uploaded_file = st.file_uploader(
    "📎 Upload image (optional)", 
    type=["png", "jpg", "jpeg"], 
    label_visibility="collapsed"
)

# ================= DISPLAY CHAT =================
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='user-bubble'>{msg['content']}</div>", unsafe_allow_html=True)
    elif msg["role"] == "assistant":
        st.markdown(f"<div class='bot-bubble'>{msg['content']}</div>", unsafe_allow_html=True)

# ================= INPUT AREA =================
col1, col2 = st.columns([8, 1])
with col1:
    query = st.text_input(
        "Type your question here...",
        key="user_input",
        placeholder="Ask something smart...",
        label_visibility="collapsed"
    )
with col2:
    send_clicked = st.button("➡️", key="send_button")

# ================= BACKEND CALL =================
def handle_query(query):
    payload = {"query": query}
    try:
        response = requests.post("http://127.0.0.1:8000/ask", json=payload, timeout=60)
        response.raise_for_status()
        return response.json().get("response", "⚠️ No response from backend.")
    except Exception as e:
        return f"❌ Error: {e}"

# ================= CHAT HANDLER =================
if send_clicked and query.strip():
    # Only append if last user message is different
    if not st.session_state.messages or st.session_state.messages[-1]["content"] != query:
        st.session_state.messages.append({"role": "user", "content": query})

        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)

        with st.spinner("🤔 Thinking..."):
            ai_reply = handle_query(query)

        # Append only if last assistant message is different
        if not st.session_state.messages or st.session_state.messages[-1]["content"] != ai_reply:
            st.session_state.messages.append({"role": "assistant", "content": ai_reply})

        # ✅ Instead of st.rerun(), use st.experimental_update()
        st.rerun()


# ================= SEARCH FILTER =================
if search_query.strip():
    st.markdown("---")
    st.markdown(f"### 🔍 Search results for **'{search_query}'**:")
    for msg in st.session_state.messages:
        if search_query.lower() in msg["content"].lower():
            color = "#3b82f6" if msg["role"] == "user" else "#1f2937"
            st.markdown(
                f"<div style='background:{color}; color:white; padding:8px; border-radius:8px; margin:5px 0;'>{msg['content']}</div>",
                unsafe_allow_html=True
            )
