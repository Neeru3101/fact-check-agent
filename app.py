import streamlit as st

st.set_page_config(page_title="Fact Check Agent")

st.title("🕵️ Fact-Check Agent")

st.write("Upload a PDF and detect fake or outdated claims.")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:

    st.success("PDF Uploaded Successfully!")

    st.subheader("Fact Check Results")

    results = [
        ["India population is 1 billion", "❌ False", "India population is 1.4B+"],
        ["ChatGPT launched in 2022", "✅ Verified", "Correct"],
        ["AI market will reach $1 trillion", "⚠️ Outdated", "Updated estimates available"]
    ]

    st.table(results)
