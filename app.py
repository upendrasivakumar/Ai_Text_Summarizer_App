import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import fitz


load_dotenv()
client = Groq(api_key=os.getenv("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"))


st.set_page_config(page_title="Text Summarizer", page_icon="📄", layout="centered")
st.title("📄 AI Text Summarizer")
st.markdown("Summarize long articles, documents, or PDFs instantly.")

st.sidebar.header("Summary Settings")

summary_length = st.sidebar.radio(
    "Summary Length",
    ["Short (3-5 sentences)", "Medium (1-2 paragraphs)", "Detailed (full breakdown)"]
)

output_format = st.sidebar.radio(
    "Output Format",
    ["Paragraph", "Bullet Points"]
)

language = st.sidebar.selectbox(
    "Output Language",
    ["English", "Hindi", "Spanish", "French", "German"]
)

tab1, tab2 = st.tabs(["📝 Paste Text", "📁 Upload PDF"])

input_text = ""

with tab1:
    input_text = st.text_area(
        "Paste your article or text here:",
        height=300,
        placeholder="Paste any long article, essay, or document here..."
    )

with tab2:
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if uploaded_file is not None:
        with st.spinner("Reading PDF..."):
            pdf_bytes = uploaded_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
            pdf_text = ""
            for page in doc:
                pdf_text += page.get_text()
            doc.close()

        if pdf_text.strip():
            st.success(f"PDF loaded! ({len(pdf_text)} characters extracted)")
            st.text_area("Extracted text preview:", pdf_text[:1000] + "...", height=150)
            input_text = pdf_text
        else:
            st.error("Could not extract text. The PDF may be scanned/image-based.")

def build_prompt(text, length, fmt, lang):
    length_map = {
        "Short (3-5 sentences)": "in 3 to 5 sentences",
        "Medium (1-2 paragraphs)": "in 1 to 2 paragraphs",
        "Detailed (full breakdown)": "in detail, covering all key points and sections"
    }
    format_instruction = (
        "Format the summary as clear bullet points."
        if fmt == "Bullet Points"
        else "Write the summary as flowing paragraphs."
    )
    return f"""You are an expert summarizer. Summarize the following text {length_map[length]}.
{format_instruction}
Respond in {lang}.
If the text is too short to summarize, just return it as-is.

Text to summarize:
\"\"\"
{text[:12000]}
\"\"\"
"""

st.markdown("---")
if st.button("✨ Summarize", use_container_width=True, type="primary"):
    if not input_text.strip():
        st.warning("Please paste some text or upload a PDF first.")
    elif len(input_text.strip()) < 100:
        st.warning("Text is too short to summarize. Please provide more content.")
    else:
        with st.spinner("Summarizing..."):
            prompt = build_prompt(input_text, summary_length, output_format, language)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a professional summarizer."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000
            )
            summary = response.choices[0].message.content

        st.markdown("### 📋 Summary")
        st.markdown(summary)

        col1, col2, col3 = st.columns(3)
        col1.metric("Original Length", f"{len(input_text.split())} words")
        col2.metric("Summary Length", f"{len(summary.split())} words")
        reduction = round((1 - len(summary.split()) / max(len(input_text.split()), 1)) * 100)
        col3.metric("Reduction", f"{reduction}%")

        st.download_button(
            label="⬇️ Download Summary",
            data=summary,
            file_name="summary.txt",
            mime="text/plain"
        )