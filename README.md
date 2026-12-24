# 🎥 YouTube Video Analyzer AI Agent

An AI-powered YouTube Video Analyzer that extracts video transcripts and generates structured summaries, key takeaways, important topics, and explanations using Large Language Models (LLMs).

## 🚀 Features

- Accepts YouTube video URLs.
- Extracts video transcripts automatically.
- Uses an AI agent powered by Groq.
- Generates detailed video summaries.
- Identifies main topics and key takeaways.
- Explains important concepts discussed in videos.
- Provides a simple and interactive Streamlit interface.

## 🛠️ Tech Stack

- **Python** – Core programming language
- **Agno** – AI agent framework
- **Groq API** – LLM inference
- **Streamlit** – Frontend interface
- **YouTube Transcript API** – Transcript extraction
- **python-dotenv** – Environment variable management

## 📁 Project Structure

```text
YouTube_Video_Analyzer/
│
├── backend/
│   ├── __init__.py
│   └── youtube_analyzer.py
│
├── frontend/
│   └── app.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ShreehariKatkar/Youtube_Video_Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Youtube_Video_Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 7. Run the application

```bash
python -m streamlit run frontend/app.py
```

Open the local URL displayed in your terminal, usually:

`http://localhost:8501`

## 📊 How It Works

1. Enter a YouTube video URL.
2. The application extracts the available transcript.
3. The AI agent processes the transcript.
4. The LLM generates a structured analysis.
5. View the summary and key insights in the Streamlit interface.

## 📌 Analysis Output

The application generates:

- Video Overview
- Detailed Summary
- Main Topics Discussed
- Important Key Takeaways
- Important Concepts Explained
- Conclusion

## ⚠️ Limitations

- The application relies on available YouTube transcripts.
- Videos without accessible transcripts may not be analyzed.
- The current implementation analyzes transcript text, not video visuals.
- Very long transcripts may be truncated before processing.

## 🔮 Future Improvements

- Support for multiple languages.
- Download analysis reports as PDF.
- Generate chapter-wise summaries.
- Add question-answering functionality for videos.
- Improve handling of long video transcripts.

## 👨‍💻 Author

**Shreehari Katkar**

B.Tech Computer Engineering | 2027

[GitHub Profile](https://github.com/ShreehariKatkar)

---

⭐ If you find this project useful, consider giving it a star!
