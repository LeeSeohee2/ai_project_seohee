import streamlit as st


st.set_page_config(
    page_title="AI Pair Coding Practice",
    page_icon="AI",
    layout="wide",
)


if "todos" not in st.session_state:
    st.session_state.todos = [
        "Review the practice goal",
        "Write down the requirements",
        "Ask AI for the next implementation step",
    ]


st.title("First Streamlit App for AI Pair Coding Practice")
st.caption("A minimal starting point for Streamlit-based exercises")

left, right = st.columns([2, 1])

with left:
    st.subheader("Practice Overview")
    st.write(
        """
        This app is a simple starter screen for AI-assisted development practice.
        Add a feature idea or exercise topic below, then expand the app step by step.
        """
    )

    topic = st.text_input(
        "Today's practice topic",
        placeholder="Example: Build a simple internal tool with Streamlit",
    )

    if st.button("Generate practice plan", use_container_width=True):
        if topic.strip():
            st.success(f"Starting practice with: '{topic}'")
            st.markdown(
                f"""
                **Suggested flow**
                1. Pick one core user scenario for `{topic}`.
                2. Define the required inputs and expected outputs.
                3. Ask AI for the first implementation task.
                """
            )
        else:
            st.warning("Enter a practice topic first.")

with right:
    st.subheader("Checklist")
    for idx, item in enumerate(st.session_state.todos, start=1):
        st.checkbox(f"{idx}. {item}", key=f"todo_{idx}")


st.divider()
st.subheader("Next Step")
st.info(
    "Run `streamlit run app.py`, then add input forms and result panels one step at a time."
)
