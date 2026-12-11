from flask import Flask, render_template, request, redirect
import os
import pdfplumber
from google import genai
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# 1. Load environment variables from the .env file
load_dotenv()

# -----------------------------
# Flask App Setup
# -----------------------------
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# -----------------------------
# Gemini API Configuration
# -----------------------------
# Fetch the key and pass it directly to avoid any environment detection issues
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "CRITICAL ERROR: GEMINI_API_KEY is missing! "
        "Please check that your '.env' file exists in the main directory "
        "and contains your key."
    )

# Explicitly pass the API key into the client initialization
client = genai.Client(api_key=api_key)


# Helper function to check file extension
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# -----------------------------
# Home Route
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    extracted_text = ""
    ai_feedback = ""

    if request.method == "POST":
        if "resume" not in request.files:
            return redirect(request.url)
            
        file = request.files["resume"]

        if file.filename == "":
            return render_template("index.html", text="", feedback="No file selected.")

        if file and allowed_file(file.filename):
            # Sanitize the file name safely
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(filepath)

            # Extract PDF Text
            try:
                with pdfplumber.open(filepath) as pdf:
                    for page in pdf.pages:
                        text = page.extract_text()
                        if text:
                            extracted_text += text + "\n"
            except Exception as e:
                return render_template("index.html", text="", feedback=f"Error parsing PDF: {str(e)}")
            finally:
                # Cleanup: Delete the raw uploaded file after extraction
                if os.path.exists(filepath):
                    os.remove(filepath)

            if not extracted_text.strip():
                return render_template("index.html", text="", feedback="Could not extract text from this PDF.")

            # AI Prompt & Generation
            prompt = f"""
            Analyze this resume and provide:
            1. Strengths
            2. Weaknesses
            3. Missing Skills
            4. Improvement Suggestions
            5. ATS Score out of 100

            Resume Content:
            {extracted_text}
            """

            try:
                response = client.models.generate_content(
                    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash"),
                    contents=prompt
                )
                ai_feedback = response.text
            except Exception as e:
                ai_feedback = f"Gemini API Error: {str(e)}"

    return render_template(
        "index.html",
        text=extracted_text,
        feedback=ai_feedback
    )

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
