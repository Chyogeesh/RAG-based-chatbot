import streamlit as st
from src.chatbot import RAGChatbot

st.set_page_config(page_title="College FAQ RAG Chatbot", page_icon="🎓")
st.title("🎓 College FAQ RAG Chatbot")
st.caption("Answers come only from the supplied dataset. "
           "If the answer is not there, the bot says so.")


@st.cache_resource(show_spinner="Loading models and building index...")
def get_bot():
    return RAGChatbot()


try:
    bot = get_bot()
except Exception as e:
    st.error(f"Failed to start chatbot: {e}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Options")
    show_sources = st.checkbox("Show retrieved sources", value=True)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()


def render_sources(sources):
    if sources:
        with st.expander("Retrieved sources"):
            for s in sources:
                st.markdown(f"**Row {s['id']}** (similarity {s['score']:.2f})  \n"
                            f"Q: {s['question']}  \nA: {s['answer']}")


for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if show_sources and m["role"] == "assistant":
            render_sources(m.get("sources"))

if q := st.chat_input("Ask a question about the college..."):
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            res = bot.ask(q)
        st.markdown(res["answer"])
        if res["error"]:
            st.error(res["error"])
        if show_sources:
            render_sources(res["sources"])
    st.session_state.messages.append(
        {"role": "assistant", "content": res["answer"], "sources": res["sources"]})
