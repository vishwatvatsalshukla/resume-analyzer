# AI Resume Analyzer

A web app that reads a PDF resume and gives AI-powered feedback on it: strengths, weaknesses, missing skills, improvement suggestions and an estimated ATS score out of 100.

Built with **Python, Flask, pdfplumber** and Google's **Gemini API**.

---

## Features

- Upload a resume as a PDF
- Extracts the resume text with `pdfplumber`
- Sends the text to Gemini with a structured prompt and shows:
  1. Strengths
  2. Weaknesses
  3. Missing skills
  4. Improvement suggestions
  5. ATS score out of 100
- Accepts PDF files only and sanitizes file names (`secure_filename`)
- Deletes each uploaded file right after its text is extracted, so no resumes are stored on the server
- Clear error messages for empty uploads, unreadable PDFs and API errors

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| PDF parsing | pdfplumber |
| AI | Google Gemini API (`google-genai` SDK) |
| Frontend | HTML, CSS, Jinja2 templates |
| Config | python-dotenv |

## How it works

```
PDF upload ──► Flask route (/) ──► pdfplumber extracts text
                                          │
                                          ▼
              HTML page  ◄──  Gemini analyzes the text with a structured prompt
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/vishwatvatsalshukla/resume-analyzer.git
cd resume-analyzer
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Add your Gemini API key

Get a free key from [Google AI Studio](https://aistudio.google.com/), then copy the example file and add your key:

```bash
cp .env.example .env
```

```
GEMINI_API_KEY=your-gemini-api-key-here
```

### 4. Run the app

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser and upload a PDF resume.

## Project structure

```
resume-analyzer/
├── app.py              # Flask app: upload handling, PDF parsing, Gemini call
├── templates/
│   └── index.html      # Upload form and results page
├── static/
│   └── style.css       # Styling
├── requirements.txt
├── .env.example        # Template for your API key
└── .gitignore
```

## Possible improvements

- Compare a resume against a specific job description
- Return the analysis as structured JSON and show the ATS score visually
- Support DOCX resumes
- Add unit tests for file validation and PDF parsing

## Author

**Vishwat Vatsal Shukla** · [GitHub](https://github.com/vishwatvatsalshukla) · [LeetCode](https://leetcode.com/u/VishwatVS/)
