import io
import streamlit as st
from evaluation import evaluate
from rag import RAGChatbot, load_data

st.set_page_config(page_title="College FAQ Chatbot")
st.title("College FAQ Chatbot")
st.caption("Answers come only from the dataset.")


@st.cache_resource(show_spinner="Indexing dataset...")
def build(data, name):
    return RAGChatbot(load_data(io.BytesIO(data), name))


with st.sidebar:
    page = st.radio("Page", ["Chat", "Evaluation"])
    provider = st.selectbox("LLM provider", ["Groq", "Ollama"])
    upload = st.file_uploader("Use your own dataset", type=["csv", "json"])
    k = st.slider("Records to retrieve (top-k)", 1, 5, 3)
    threshold = st.slider("Similarity threshold", 0.0, 1.0, 0.35, 0.05)
    if st.button("Clear chat"):
        st.session_state.history = []

if upload:
    name, data = upload.name, upload.getvalue()
else:
    name = "college_faq.csv"
    with open("data/college_faq.csv", "rb") as f:
        data = f.read()

if st.session_state.get("dataset") != data:
    st.session_state.dataset, st.session_state.history = data, []

try:
    bot = build(data, name)
except Exception as e:
    st.error(f"Could not load the dataset: {e}")
    st.stop()

history = st.session_state.history

if page == "Evaluation":
    st.subheader("Retrieval accuracy and answer quality")
    if upload:
        st.info("The test questions apply to the sample dataset only. Remove the upload to run them.")
    elif st.button("Run evaluation"):
        try:
            with st.spinner("Running test questions..."):
                results, summary = evaluate(bot, k, threshold, provider)
            for column, (label, value) in zip(st.columns(len(summary)), summary.items()):
                column.metric(label, value)
            st.dataframe(results, hide_index=True)
        except Exception as e:
            st.error(f"Evaluation failed. Check the LLM settings. ({e})")
    st.stop()


def show(item):
    st.chat_message("user").write(item["q"])
    with st.chat_message("assistant"):
        st.write(item["a"])
        if item["sources"]:
            with st.expander("Sources"):
                for s in item["sources"]:
                    st.write(f"Row {s['row']} (score {s['score']:.2f}): {s['text']}")


for item in history:
    show(item)

if question := st.chat_input("Ask about the college"):
    try:
        with st.spinner("Searching..."):
            reply, sources = bot.answer(question, k, threshold, provider)
        history.append({"q": question, "a": reply, "sources": sources})
        show(history[-1])
    except Exception as e:
        st.error(f"Could not get an answer. Check your API key or that Ollama is running. ({e})")
