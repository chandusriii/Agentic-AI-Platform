"""Streamlit frontend for the YouTube Video Analyzer."""

import streamlit as st

from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎥",
    layout="wide",
)

st.title("🎥 YouTube Video Analyzer")
st.caption("Turn a YouTube video into a structured, timestamp-aware learning report.")

@st.cache_resource
def get_agent():
    return build_youtube_agent()


video_url = st.text_input(
    "YouTube video URL",
    placeholder="https://www.youtube.com/watch?v=...",
)

analyze_clicked = st.button("Analyze video", type="primary")

if analyze_clicked:
    if not video_url.strip():
        st.warning("Please enter a YouTube video URL.")
    elif "youtube.com/" not in video_url and "youtu.be/" not in video_url:
        st.error("Enter a valid YouTube URL.")
    else:
        try:
            with st.spinner("Analyzing the video. This may take a moment..."):
                response = get_agent().run(f"Analyze this YouTube video: {video_url.strip()}")
            st.subheader("Analysis report")
            content = getattr(response, "content", None)
            st.markdown(content if content else str(response))
        except Exception as exc:
            st.error("The video could not be analyzed.")
            st.exception(exc)

st.divider()
st.caption("Analysis quality depends on video availability, transcript access, model access, and API limits.")
