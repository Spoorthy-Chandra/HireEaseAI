from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import io
from PyPDF2 import PdfReader

app = Flask(__name__)
CORS(app)  # Allow frontend to interact with this backend

def process_resume(pdf_file):
    """ Extract text from the uploaded resume PDF """
    reader = PdfReader(pdf_file)
    text = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    return text if text else "No readable text found in the resume."

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    try:
        # Ensure both job_desc and resume file are provided
        job_desc = request.form.get("job_desc")
        resume_file = request.files.get("resume")  # Getting the uploaded file

        if not job_desc or not resume_file:
            return jsonify({"error": "Missing job description or resume file"}), 400

        # Process resume (extract text)
        resume_text = process_resume(resume_file)

        # Dummy AI response (replace with actual AI model logic)
        response = {
            "match_score": "85%",  # Example: Hardcoded, replace with actual AI calculation
            "missing_keywords": ["Python", "Machine Learning"],
            "analysis": f"Your resume matches well, but you may need to add {', '.join(['Python', 'Machine Learning'])}."
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
