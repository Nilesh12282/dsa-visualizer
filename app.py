import streamlit as st
from sorting import bubble_sort_visualizer
from graph_algo import graph_visualizer

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="DSA Visualizer",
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
.card {
    background: #020617;
    border-radius: 16px;
    padding: 25px;
    border: 1px solid #1e293b;
    box-shadow: 0 0 18px rgba(56,189,248,0.25);
    height: 220px;
}
.card-title {
    font-size: 22px;
    font-weight: 700;
    color: #f8fafc;
}
.card-desc {
    font-size: 14px;
    color: #94a3b8;
    margin-top: 10px;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("## 📊 DSA Visualizer")
st.caption("Learn Data Structures & Algorithms visually")

# ================= HOME PAGE =================
if st.session_state.page == "home":

    col1, col2 = st.columns(2)

    # -------- SORTING CARD --------
    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">🔁 Sorting Algorithms</div>
            <div class="card-desc">
                Bubble, Selection & Insertion Sort<br>
                Step-by-step visualization
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Sorting Module", use_container_width=True):
            go_to("sorting")

    # -------- GRAPH CARD --------
    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">🔗 Graph Traversal</div>
            <div class="card-desc">
                BFS & DFS traversal<br>
                Auto-play visualization
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Graph Module", use_container_width=True):
            go_to("graph")

# ================= SORTING PAGE =================
elif st.session_state.page == "sorting":
    if st.button("⬅ Back"):
        go_to("home")
    bubble_sort_visualizer()

# ================= GRAPH PAGE =================
elif st.session_state.page == "graph":
    if st.button("⬅ Back"):
        go_to("home")
    graph_visualizer()
