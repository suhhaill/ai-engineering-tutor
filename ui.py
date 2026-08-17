import streamlit as st

from rag import ask_tutor


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Engineering Tutor",
    page_icon="⚡",
    layout="wide"
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("⚡ AI Engineering Tutor")

    st.markdown("---")

    st.subheader("About")

    st.write(
        """
        A RAG-based electronics learning assistant
        that answers questions using engineering
        documents.
        """
    )

    st.markdown("---")

    st.subheader("Technology")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• ChromaDB")
    st.write("• Sentence Transformers")
    st.write("• OpenRouter")
    st.write("• RAG")

    st.markdown("---")

    st.caption(
        "Current version: Single PDF prototype"
    )


# ============================================================
# MAIN HEADER
# ============================================================

st.title("⚡ AI Engineering Tutor")

st.caption(
    "Ask electronics questions and learn from "
    "your engineering document."
)


# ============================================================
# CHAT HISTORY
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Show sources only for assistant messages
        if (
            message["role"] == "assistant"
            and message.get("sources")
        ):

            with st.expander("📚 View Retrieved Sources"):

                st.caption(
                    "These are the document sections "
                    "retrieved by the RAG system."
                )

                for i, source in enumerate(
                    message["sources"]
                ):

                    with st.expander(
                        f"Retrieved Chunk {i + 1}"
                    ):

                        st.write(source)


# ============================================================
# CHAT INPUT
# ============================================================

question = st.chat_input(
    "Ask your electronics question..."
)


# ============================================================
# PROCESS QUESTION
# ============================================================

if question:

    # --------------------------------------------------------
    # Display user message
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(question)


    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    # --------------------------------------------------------
    # Generate answer
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching engineering document..."
        ):

            answer, sources = ask_tutor(
                question
            )


        # Display answer
        st.markdown(answer)


        # ----------------------------------------------------
        # Source section
        # ----------------------------------------------------

        if sources:

            with st.expander(
                "📚 View Retrieved Sources"
            ):

                st.caption(
                    "These are the document sections "
                    "retrieved by the RAG system."
                )

                for i, source in enumerate(
                    sources
                ):

                    with st.expander(
                        f"Retrieved Chunk {i + 1}"
                    ):

                        st.write(source)


    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": sources
        }
    )