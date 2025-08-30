import os
import json
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from resume_processor import ResumeProcessor
import tempfile
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            filename = f"{uuid.uuid4()}_{secure_filename(file.filename)}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Process the resume to extract content
            processor = ResumeProcessor()
            resume_content = processor.extract_text_from_pdf(filepath)
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'resume_content': resume_content,
                'message': 'Resume uploaded and processed successfully'
            })
        else:
            return jsonify({'error': 'Invalid file type. Please upload a PDF file.'}), 400
            
    except Exception as e:
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500

@app.route('/update-resume', methods=['POST'])
def update_resume():
    try:
        data = request.get_json()
        resume_content = data.get('resume_content')
        job_description = data.get('job_description')
        
        if not resume_content or not job_description:
            return jsonify({'error': 'Missing resume content or job description'}), 400
        
        # Process and update the resume
        processor = ResumeProcessor()
        updated_resume_content = processor.update_resume_for_job(resume_content, job_description)
        
        # Generate PDF
        pdf_path = processor.generate_pdf(updated_resume_content)
        
        return jsonify({
            'success': True,
            'updated_content': updated_resume_content,
            'pdf_path': pdf_path,
            'message': 'Resume updated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': f'Error updating resume: {str(e)}'}), 500

@app.route('/download/<filename>')
def download_pdf(filename):
    try:
        file_path = os.path.join('generated_resumes', filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error downloading file: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
