
import streamlit as st
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from backend.youtube_analyzer import build_youtube_agent    
# Page configuration
st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎥",
    layout="wide"
)

# Application title
st.title("🎥 AI YouTube Video Analyzer")

st.write(
    "Analyze YouTube videos using Artificial Intelligence. "
    "Get summaries, key takeaways and important insights."
)

st.divider()

# Build agent
@st.cache_resource
def get_agent():
    return build_youtube_agent()


# YouTube URL input
video_url = st.text_input(
    "Enter YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

# Analyze button
if st.button("🚀 Analyze Video", type="primary"):

    if not video_url.strip():
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("AI is analyzing your video..."):

                agent = get_agent()

                response = agent.run(
                    f"Analyze this YouTube video: {video_url}"
                )

            if response and response.content:
                st.success("Video analysis completed!")

                st.subheader("📊 Video Analysis Report")

                st.markdown(response.content)

            else:
                st.warning("No analysis was generated.")

        except Exception as e:
            st.error(f"Error: {str(e)}")


st.divider()

st.caption("Powered by Python | Agno | Groq | Streamlit")
