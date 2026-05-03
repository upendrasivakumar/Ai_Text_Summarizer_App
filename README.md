# 📄 AI Text Summarizer

Ever had a 10-page article you needed to understand in 2 minutes? That's exactly what this app is for.
The AI Text Summarizer takes long, heavy content — whether it's a pasted article or an uploaded PDF —
and turns it into a clean, concise summary. You control how long the summary is, what format it comes
in, and even what language it's written in. It's like having a really fast, really smart reading assistant.

---

## 🛠️ What's it built with?

| Tool | Why we used it |
|---|---|
| **Python** | The backbone of the whole app |
| **Streamlit** | Turns our Python code into a beautiful web interface — no HTML needed |
| **Google Gemini API** | The AI brain that actually reads and summarizes the content |
| **PyMuPDF (fitz)** | Extracts text from uploaded PDF files |
| **python-dotenv** | Keeps your API key safe and out of your code |

---

## 🤔 What problem does it solve?

We live in a world drowning in information. Research papers, news articles, business reports, lecture
notes — there's always more to read than time allows. Most people either skip important content or
spend way too long reading things they only needed the key points from.

This app fixes that. Instead of spending 20 minutes reading a dense document, you paste it in (or
upload the PDF), hit Summarize, and get the core ideas in seconds. It's especially useful for:

- **Students** who need to quickly understand research papers or textbook chapters
- **Professionals** who receive long reports but only need the highlights
- **Researchers** who are scanning many documents to find relevant ones
- **Anyone** who just wants to read smarter, not harder

---

## 🚀 How to run it

Don't worry — you don't need to be a developer to get this running. Just follow these steps in order.

### 1. Make sure Python is installed

Open your terminal (Command Prompt on Windows) and type:

```bash
python --version
```

If you see something like `Python 3.10.x`, you're good. If not, download Python from
[https://python.org/downloads](https://python.org/downloads) and make sure to check
**"Add Python to PATH"** during installation.

### 2. Get your free Gemini API key

- Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
- Sign in with your Google account
- Click **Create API Key** and copy it — it starts with `AIza...`

### 3. Download or clone this project

If you downloaded a zip, extract it. If you're using git:

```bash
git clone https://github.com/your-username/text-summarizer.git
cd text-summarizer
```

Or just navigate to the project folder in your terminal:

```bash
cd "E:\Your\Path\To\text_summarizer_app"
```

### 4. Install the required libraries

Run this single command — it installs everything you need:

```bash
pip install streamlit google-generativeai pymupdf python-dotenv
```

### 5. Add your API key

Create a file called `.env` in the project folder and add this line:

```
GEMINI_API_KEY=your-api-key-here
```

Replace `your-api-key-here` with the key you copied in step 2.

### 6. Run the app 🎉

```bash
streamlit run app.py
```

Your browser will automatically open at `http://localhost:8501` and the app will be live!

---

## 📁 Project structure

```
text_summarizer_app/
├── app.py            ← the main application
├── .env              ← your API key (never share this file)
└── README.md         ← you're reading this right now
```

---

## ❓ Common issues

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Run `pip install streamlit google-generativeai pymupdf python-dotenv` |
| `API key not valid` | Double-check your `.env` file — the key should start with `AIza` |
| `PDF shows 0 characters` | The PDF is image-scanned and can't be read as text |
| Browser doesn't open | Manually go to `http://localhost:8501` |
| `GEMINI_API_KEY is None` | Make sure your `.env` file is in the same folder as `app.py` |

---

## ✨ Features at a glance

- 📝 Paste any text directly or upload a PDF
- 🎚️ Control summary length — Short, Medium, or Detailed
- 📋 Choose output format — Paragraph or Bullet Points
- 🌍 Get summaries in English, Hindi, Spanish, French, or German
- 📊 See word count stats and reduction percentage
- ⬇️ Download your summary as a `.txt` file

---

*Built with curiosity and way too many long articles that needed summarizing.*