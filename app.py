# app.py
import streamlit as st
from utils import extract_audio, transcribe_audio, summarize_text
from docx import Document

st.set_page_config(page_title="Video to Text Translator", layout="wide")
st.title("🎥 Video to Text Translator")

# File uploader
uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "mov", "mkv"])

if uploaded_file:
    # Save uploaded video
    video_path = f"uploaded_{uploaded_file.name}"
    with open(video_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.success("Video uploaded successfully!")
    st.info("Extracting audio...")
    
    try:
        audio_path = extract_audio(video_path)
        st.success("Audio extracted successfully!")
        st.info("Transcribing audio...")
        
        transcription = transcribe_audio(audio_path)
        st.success("Transcription complete!")
        st.subheader("Transcribed Text")
        st.text_area("Transcription", transcription, height=300)
        
        st.info("Generating summary...")
        summary = summarize_text(transcription)
        st.success("Summary complete!")
        st.subheader("Summary")
        st.text_area("Summary", summary, height=200)
        
        # Create Word document
        doc = Document()
        doc.add_heading("Video Transcription & Summary", 0)
        doc.add_heading("Transcription:", level=1)
        doc.add_paragraph(transcription)
        doc.add_heading("Summary:", level=1)
        doc.add_paragraph(summary)
        doc_path = f"{uploaded_file.name}_summary.docx"
        doc.save(doc_path)
        
        st.success("Word document created!")
        st.download_button(
            label="📥 Download Word Document",
            data=open(doc_path, "rb").read(),
            file_name=doc_path,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
        
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
