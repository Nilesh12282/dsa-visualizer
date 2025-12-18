import streamlit as st
import matplotlib.pyplot as plt
import random

# ================= STEP GENERATORS =================

def bubble_steps(arr):
    steps, a = [], arr.copy()
    n = len(a)

    for i in range(n):
        for j in range(n - i - 1):
            x, y = a[j], a[j + 1]
            cmp = (j, j + 1)

            if x > y:
                a[j], a[j + 1] = y, x
                exp = (
                    "• <b>What:</b> Compare adjacent elements<br>"
                    f"• <b>Compare:</b> {x} and {y}<br>"
                    "• <b>Why:</b> Larger value should move right<br>"
                    "• <b>Action:</b> Swap values"
                )
            else:
                exp = (
                    "• <b>What:</b> Compare adjacent elements<br>"
                    f"• <b>Compare:</b> {x} and {y}<br>"
                    "• <b>Why:</b> Order is already correct<br>"
                    "• <b>Action:</b> No swap needed"
                )

            steps.append({"array": a.copy(), "compare": cmp, "exp": exp})

    return steps


def selection_steps(arr):
    steps, a = [], arr.copy()
    n = len(a)

    for i in range(n - 1):
        min_idx = i

        for j in range(i + 1, n):
            cmp = (min_idx, j)

            if a[j] < a[min_idx]:
                min_idx = j
                exp = (
                    "• <b>What:</b> Search minimum element<br>"
                    f"• <b>Compare:</b> {a[min_idx]} and {a[j]}<br>"
                    "• <b>Why:</b> Selection Sort needs smallest value<br>"
                    "• <b>Action:</b> Update minimum index"
                )
            else:
                exp = (
                    "• <b>What:</b> Search minimum element<br>"
                    f"• <b>Compare:</b> {a[min_idx]} and {a[j]}<br>"
                    "• <b>Why:</b> We are finding the smallest value<br>"
                    "• <b>Action:</b> Minimum remains unchanged"
                )

            steps.append({"array": a.copy(), "compare": cmp, "exp": exp})

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]

        steps.append({
            "array": a.copy(),
            "compare": (i, min_idx),
            "exp": (
                "• <b>What:</b> Place minimum at front<br>"
                f"• <b>Position:</b> Index {i}<br>"
                "• <b>Why:</b> Front part becomes sorted<br>"
                "• <b>Action:</b> Swap minimum value"
            )
        })

    return steps


def insertion_steps(arr):
    steps, a = [], arr.copy()

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            cmp = (j, j + 1)
            a[j + 1] = a[j]
            steps.append({
                "array": a.copy(),
                "compare": cmp,
                "exp": (
                    "• <b>What:</b> Shift element right<br>"
                    f"• <b>Compare:</b> {a[j]} and {key}<br>"
                    "• <b>Why:</b> Make space for key<br>"
                    "• <b>Action:</b> Shift value"
                )
            })
            j -= 1

        a[j + 1] = key
        steps.append({
            "array": a.copy(),
            "compare": (j + 1, i),
            "exp": (
                "• <b>What:</b> Insert key element<br>"
                f"• <b>Key:</b> {key}<br>"
                "• <b>Why:</b> Left part remains sorted<br>"
                "• <b>Action:</b> Insert key"
            )
        })

    return steps


# ================= GRAPH =================

def draw_graph(arr, compare):
    fig, ax = plt.subplots(figsize=(3.0, 1.8))
    fig.patch.set_facecolor("black")
    ax.set_facecolor("black")

    colors = ["red" if i in compare else "#38bdf8" for i in range(len(arr))]
    bars = ax.bar(range(len(arr)), arr, color=colors, width=0.5)

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Current Step", color="white", fontsize=8)

    for i, b in enumerate(bars):
        ax.text(
            b.get_x() + b.get_width() / 2,
            b.get_height(),
            str(arr[i]),
            ha="center",
            va="bottom",
            color="white",
            fontsize=7
        )

    for s in ax.spines.values():
        s.set_visible(False)

    return fig


# ================= UI =================

def bubble_sort_visualizer():

    st.markdown("#### 🔁 Sorting Visualizer")

    algo = st.selectbox(
        "Algorithm",
        ["Bubble Sort", "Selection Sort", "Insertion Sort"],
        label_visibility="collapsed"
    )

    if st.button("🎲 Generate", use_container_width=True):
        arr = [random.randint(1, 40) for _ in range(6)]

        if algo == "Bubble Sort":
            steps = bubble_steps(arr)
        elif algo == "Selection Sort":
            steps = selection_steps(arr)
        else:
            steps = insertion_steps(arr)

        st.session_state.original = arr
        st.session_state.steps = steps
        st.session_state.step_index = 0

    if "original" not in st.session_state:
        st.caption("Click Generate to start")
        return

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Next ▶", use_container_width=True):
            if st.session_state.step_index < len(st.session_state.steps) - 1:
                st.session_state.step_index += 1
    with c2:
        if st.button("Reset 🔄", use_container_width=True):
            st.session_state.step_index = 0

    step = st.session_state.steps[st.session_state.step_index]

    left, right = st.columns([1.2, 1])

    with left:
        st.caption("Original")
        st.code(str(st.session_state.original), language="python")

        st.caption("Current")
        st.code(str(step["array"]), language="python")

        st.caption("Explanation (What / Why / Action)")
        st.markdown(step["exp"], unsafe_allow_html=True)

        st.caption(
            f"Step {st.session_state.step_index + 1}/{len(st.session_state.steps)}"
        )

    with right:
        st.pyplot(draw_graph(step["array"], step["compare"]))
