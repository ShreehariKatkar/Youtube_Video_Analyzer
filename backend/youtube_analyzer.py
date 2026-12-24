
import re
from urllib.parse import urlparse, parse_qs

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from youtube_transcript_api import YouTubeTranscriptApi

# Load environment variables
load_dotenv()


# --------------------------------------------------
# 1. Extract YouTube Video ID
# --------------------------------------------------

def get_video_id(video_url: str) -> str:
    """
    Extract video ID from different YouTube URL formats.
    """

    parsed_url = urlparse(video_url.strip())

    hostname = parsed_url.hostname or ""

    if hostname in ["youtu.be", "www.youtu.be"]:
        video_id = parsed_url.path.strip("/")

    elif hostname in [
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
        "music.youtube.com"
    ]:

        if parsed_url.path == "/watch":
            video_id = parse_qs(
                parsed_url.query
            ).get("v", [None])[0]

        else:
            match = re.match(
                r"/(?:shorts|embed|live)/([^/?]+)",
                parsed_url.path
            )

            video_id = match.group(1) if match else None

    else:
        video_id = None

    if not video_id:
        raise ValueError("Invalid YouTube URL. Please enter a valid link.")

    return video_id


# --------------------------------------------------
# 2. Extract YouTube Transcript
# --------------------------------------------------

def get_youtube_transcript(video_url: str) -> str:
    """
    Fetch transcript from a YouTube video.
    """

    video_id = get_video_id(video_url)

    try:
        api = YouTubeTranscriptApi()

        transcript = api.fetch(video_id)

        transcript_text = " ".join(
            snippet.text for snippet in transcript
        )

        if not transcript_text.strip():
            raise ValueError("The transcript is empty.")

        # Limit transcript size to control token usage
        return transcript_text[:30000]

    except Exception as error:
        raise RuntimeError(
            f"Unable to fetch video transcript: {error}"
        ) from error


# --------------------------------------------------
# 3. Build YouTube Analyzer Agent
# --------------------------------------------------

def build_youtube_agent():

    youtube_agent = Agent(

        name="YouTube Video Analyzer",

        model=Groq(
        id="openai/gpt-oss-120b"
    ),
        tools=[
            get_youtube_transcript
        ],

        markdown=True,

        instructions=[
            "You are an expert YouTube Video Analyzer AI Agent.",

            "Your job is to analyze YouTube videos using their transcripts.",

            "Always call get_youtube_transcript first to retrieve the transcript.",

            "Never invent information that is not present in the transcript.",

            "After retrieving the transcript, generate a structured report.",

            "Your report must contain the following sections:",

            "1. Video Overview",
            "2. Detailed Summary",
            "3. Main Topics Discussed",
            "4. Important Key Takeaways",
            "5. Important Concepts Explained",
            "6. Conclusion",

            "Use simple and understandable language.",

            "Use headings and bullet points.",

            "If a transcript is unavailable, clearly explain the reason.",

            "Do not pretend to have watched the video if only the transcript was available."
        ]
    )

    return youtube_agent


# --------------------------------------------------
# 4. Test Backend Independently
# --------------------------------------------------

if __name__ == "__main__":

    agent = build_youtube_agent()

    test_url = input("Enter YouTube video URL: ")

    response = agent.run(
        f"Analyze this YouTube video: {test_url}"
    )

    print("\n========== VIDEO ANALYSIS ==========\n")

    print(response.content)
