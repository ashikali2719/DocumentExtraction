from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import PyPDF2
from PIL import Image
import pytesseract
import io

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/extract', methods=['POST'])
def extract_text():
    if 'files' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    files = request.files.getlist('files')
    results = []

    for file in files:
        file_type = file.content_type
        text = ""

        # PDF extraction
        if "pdf" in file_type:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() or ""

        # Image extraction (OCR)
        elif "image" in file_type:
            image = Image.open(io.BytesIO(file.read()))
            text = pytesseract.image_to_string(image)

        results.append({
            "filename": file.filename,
            "text": text.strip()
        })

    return jsonify({"results": results})

if __name__ == '__main__':
    app.run(debug=True)
