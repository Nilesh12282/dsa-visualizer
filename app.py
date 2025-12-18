import os
os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
os.environ["STREAMLIT_SERVER_ENABLE_CORS"] = "false"
import streamlit as st
from sorting import bubble_sort_visualizer

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="DSA Mastery Showcase",
    page_icon="📊",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

def go_to(page):
    st.session_state.page = page

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main-title {
    font-size:42px;
    font-weight:800;
    color:#38bdf8;
}
.sub-title {
    font-size:18px;
    color:#cbd5e1;
    margin-bottom:30px;
}
.card {
    background:#020617;
    padding:30px;
    border-radius:20px;
    border:1px solid #1e293b;
    box-shadow:0 0 20px rgba(56,189,248,.18);
    height:160px;
    position:relative;
}
.card:hover {
    box-shadow:0 0 35px rgba(56,189,248,.35);
    transform: scale(1.02);
    transition:0.2s;
}
.card-title {
    font-size:24px;
    font-weight:700;
    color:#f8fafc;
}
.card-desc {
    color:#94a3b8;
    margin-top:10px;
    font-size:16px;
}
.invisible-btn button {
    position:absolute;
    top:0;
    left:0;
    width:100%;
    height:100%;
    opacity:0;
    cursor:pointer;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='main-title'>📊 DSA Mastery Showcase</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Visualize Data Structures & Algorithms in Python</div>", unsafe_allow_html=True)

# ================= HOME PAGE =================
if st.session_state.page == "home":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">🔁 Sorting Visualizer</div>
            <div class="card-desc">Bubble, Selection & Insertion Sort</div>
        </div>
        """, unsafe_allow_html=True)
        with st.container():
            st.markdown('<div class="invisible-btn">', unsafe_allow_html=True)
            st.button("", key="sorting", on_click=go_to, args=("sorting",))
            st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">🌳 Binary Search Tree</div>
            <div class="card-desc">BST Creation & Traversals</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <div class="card-title">🔗 Graph Traversal</div>
            <div class="card-desc">BFS & DFS Visualization</div>
        </div>
        """, unsafe_allow_html=True)

# ================= SORTING PAGE =================
elif st.session_state.page == "sorting":
    st.button("⬅ Back", on_click=go_to, args=("home",))
    bubble_sort_visualizer()

# ================= PLACEHOLDERS =================
elif st.session_state.page == "bst":
    st.button("⬅ Back", on_click=go_to, args=("home",))
    st.header("🌳 Binary Search Tree")
    st.info("BST implementation coming next.")

elif st.session_state.page == "graph":
    st.button("⬅ Back", on_click=go_to, args=("home",))
    st.header("🔗 Graph Traversal")
    st.info("Graph traversal implementation coming next.")
