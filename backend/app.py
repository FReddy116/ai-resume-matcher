from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import tempfile

from job_description_extractor import extract_job_description
from pdf_extractor import extract_text_from_pdf
from text_cleaner import clean_text
from resume_matcher import match_resumes

app = Flask(__name__)
CORS(app)  
@app.route('/match-resumes', methods=['POST'])
def match_resumes_api():
    try:

        jd_text = ""

        if 'job_description' in request.form:
            jd_text = request.form['job_description']

        elif 'jd_file' in request.files:
            jd_file = request.files['jd_file']
            jd_path = os.path.join(tempfile.gettempdir(), jd_file.filename)
            jd_file.save(jd_path)

            jd_text = extract_job_description(jd_path)

        else:
            return jsonify({"error": "No job description provided"}), 400

        jd_text = clean_text(jd_text)

        if 'resumes' not in request.files:
            return jsonify({"error": "No resumes uploaded"}), 400

        resume_files = request.files.getlist('resumes')

        resume_texts = []
        resume_names = []

        for file in resume_files:
            file_path = os.path.join(tempfile.gettempdir(), file.filename)
            file.save(file_path)

            text = extract_text_from_pdf(file_path)
            text = clean_text(text)

            resume_texts.append(text)
            resume_names.append(file.filename)


        results = match_resumes(jd_text, resume_texts, resume_names)
        clean_results = [] 
        for item in results[:10]: 
            clean_results.append({ 
                "resume": str(item["resume"]),
                "score": float(item["score"]) 
            })
        
        
        return jsonify({
            "status": "success",
            "results":clean_results  # top 10
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 Starting Flask server...")
    app.run(host='0.0.0.0', port=5000, debug=True)