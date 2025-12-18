import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import time

# ================= INIT =================
def init_state():
    st.session_state.setdefault("graph", None)
    st.session_state.setdefault("pos", None)
    st.session_state.setdefault("steps", [])
    st.session_state.setdefault("step_index", 0)
    st.session_state.setdefault("playing", False)


# ================= GRAPH =================
def build_graph():
    G = nx.Graph()
    edges = [
        (1, 2), (1, 3),
        (2, 4), (2, 5),
        (3, 6)
    ]
    G.add_edges_from(edges)
    return G


def fixed_positions():
    return {
        1: (0, 3),
        2: (-1, 2),
        3: (1, 2),
        4: (-1.5, 1),
        5: (-0.5, 1),
        6: (1, 1),
    }


# ================= BFS =================
def bfs_steps(G, start):
    visited = set()
    queue = [start]
    steps = []

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            steps.append({
                "current": node,
                "visited": visited.copy(),
                "exp": (
                    "• BFS Step<br>"
                    f"• Visiting node: {node}<br>"
                    "• Reason: Level-wise traversal"
                )
            })
            for n in G.neighbors(node):
                if n not in visited and n not in queue:
                    queue.append(n)
    return steps


# ================= DFS =================
def dfs_steps(G, start):
    visited = set()
    stack = [start]
    steps = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            steps.append({
                "current": node,
                "visited": visited.copy(),
                "exp": (
                    "• DFS Step<br>"
                    f"• Visiting node: {node}<br>"
                    "• Reason: Depth-first traversal"
                )
            })
            for n in reversed(list(G.neighbors(node))):
                if n not in visited:
                    stack.append(n)
    return steps


# ================= DRAW =================
def draw_graph(G, pos, current, visited):
    fig, ax = plt.subplots(figsize=(4, 3))
    fig.patch.set_facecolor("black")
    ax.set_facecolor("black")

    colors = []
    for node in G.nodes():
        if node == current:
            colors.append("red")
        elif node in visited:
            colors.append("green")
        else:
            colors.append("#38bdf8")

    nx.draw(
        G, pos,
        with_labels=True,
        node_color=colors,
        node_size=700,
        font_color="white",
        edge_color="gray",
        ax=ax
    )
    return fig


# ================= UI =================
def graph_visualizer():

    init_state()

    st.markdown("#### 🔗 Graph Traversal (Auto Play)")

    algo = st.selectbox(
        "Traversal Algorithm",
        ["BFS", "DFS"],
        label_visibility="collapsed"
    )

    if st.button("▶ Start Traversal", use_container_width=True):
        st.session_state.graph = build_graph()
        st.session_state.pos = fixed_positions()

        if algo == "BFS":
            st.session_state.steps = bfs_steps(st.session_state.graph, 1)
        else:
            st.session_state.steps = dfs_steps(st.session_state.graph, 1)

        st.session_state.step_index = 0
        st.session_state.playing = True

    if not st.session_state.playing:
        st.caption("Click Start Traversal")
        return

    # ---------- SAFE STEP ----------
    if st.session_state.step_index >= len(st.session_state.steps):
        st.session_state.playing = False
        st.success("Traversal Completed ✅")
        return

    step = st.session_state.steps[st.session_state.step_index]

    left, right = st.columns([1.2, 1])

    with left:
        st.caption("Current Node")
        st.code(step["current"])

        st.caption("Visited Nodes")
        st.code(list(step["visited"]))

        st.caption("Explanation")
        st.markdown(step["exp"], unsafe_allow_html=True)

        st.caption(
            f"Step {st.session_state.step_index + 1} / {len(st.session_state.steps)}"
        )

    with right:
        st.pyplot(
            draw_graph(
                st.session_state.graph,
                st.session_state.pos,
                step["current"],
                step["visited"]
            )
        )

    # ---------- AUTO NEXT ----------
    time.sleep(2)
    st.session_state.step_index += 1
    st.rerun()
