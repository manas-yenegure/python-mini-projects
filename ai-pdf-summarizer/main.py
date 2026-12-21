import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

load_dotenv()


# Logic
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"
    return text.strip()


def summarize(text, style):
    client = genai.Client()
    # only the first 30,000 characters are sent
    prompt = f"Summarize this document {style}:\n\n{text[:30000]}"

    for model in ["gemini-3.5-flash", "gemini-3.8-flash"]:
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            return response.text
        except Exception as error:
            print(f"{model} failed: {error}")

    raise RuntimeError("The AI service is unavailable. Please try again.")


# Screen 
st.markdown(
    """
    <div style="background:#4f46e5; padding:20px; border-radius:10px;
                text-align:center; margin-bottom:20px;">
        <h2 style="color:white; margin:0;">📄 AI PDF Summarizer</h2>
        <p style="color:white; margin:0;">Upload a PDF and get a summary.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.caption("New version")

pdf_file = st.file_uploader("Upload a PDF", type="pdf")
style = st.selectbox("Summary style", ["in 5 sentences", "in bullet points", "in detail"])

if st.button("Summarize", type="primary"):
    if pdf_file is None:
        st.warning("Please upload a PDF first.")
    else:
        try:
            text = extract_text(pdf_file)
            if not text:
                st.warning("No text found. Is this a scanned PDF?")
            else:
                with st.spinner("Summarizing..."):
                    summary = summarize(text, style)
                st.success("Summary ready!")
                st.write(summary)
                st.download_button("Download summary", summary, "summary.txt")
        except Exception as error:
            st.error(f"Something went wrong: {error}")