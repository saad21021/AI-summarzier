import streamlit as st
import tempfile
from transcribe import transcribe_audio
from preprocess import clean_text, chunk_text
from summarize import summarize_meeting

st.set_page_config(page_title="AI Meeting Summarizer")

st.title("AI Meeting Summarizer")

uploaded_file = st.file_uploader(
    "Upload meeting audio",
    type=["mp3", "wav", "mp4"]
)

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    st.info("Transcribing...")
    transcript = transcribe_audio(file_path)

    st.success("Transcription complete")

    cleaned = clean_text(transcript)
    summary = summarize_meeting(cleaned)

    st.subheader(" Summary:")
    st.write(summary)
