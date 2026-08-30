import streamlit as st
import requests

st.set_page_config(page_title="PDF Chatbot", page_icon="📄")
st.title("📄 PDF Chatbot (LangChain + Groq + FAISS)")

BACKEND_URL = "http://localhost:8000"

with st.sidebar:
    st.header("Upload your PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "session_id" not in st.session_state:
    st.session_state.session_id = None

# ---- Upload & process PDF via backend ----
if uploaded_file is not None and st.session_state.session_id is None:
    with st.spinner("Uploading and processing your PDF... ⏳"):
        try:
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            response = requests.post(f"{BACKEND_URL}/pdf/upload", files=files, timeout=60)

            if response.status_code == 200:
                result = response.json()
                st.session_state.session_id = result["session_id"]
                st.success("PDF processed! You can start asking questions now. ✅")
            else:
                st.error(f"Backend error: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error(
                "⚠️ Could not connect to the backend API. "
                "Make sure it's running: `uvicorn main:app --reload --port 8000`"
            )

# ---- Chat interface ----
if st.session_state.session_id is not None:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_query = st.chat_input("Ask something about your PDF...")

    if user_query:
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        with st.chat_message("assistant"):
            with st.spinner("Thinking... 🤔"):
                try:
                    payload = {
                        "session_id": st.session_state.session_id,
                        "question": user_query
                    }
                    response = requests.post(f"{BACKEND_URL}/pdf/ask", json=payload, timeout=30)

                    if response.status_code == 200:
                        result = response.json()
                        answer = result["answer"]
                        sources = result["sources"]

                        st.markdown(answer)

                        with st.expander("📚 Source chunks used"):
                            for i, src in enumerate(sources):
                                st.markdown(f"**Chunk {i+1} (Page {src['page']})**")
                                st.caption(src["content_preview"] + "...")
                    else:
                        answer = f"Backend error: {response.text}"
                        st.error(answer)

                except requests.exceptions.ConnectionError:
                    answer = "⚠️ Could not connect to the backend API."
                    st.error(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
else:
    st.info("👈 Upload a PDF from the sidebar to get started.")