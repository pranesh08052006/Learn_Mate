from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash, session, jsonify
from werkzeug.utils import secure_filename
import os
from pdf_processor import summarize_pdf, answer_question

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here')  # Required for flash messages
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max file size

# Fix for deployment platforms
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# Constants
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx', 'ppt', 'pptx', 'xlsx', 'csv', 'mp4', 'avi', 'mov', 'wmv'}
SECURITY_KEY = 'vinisha'  # Security key for all operations

# Configure upload folder
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    """Check if the file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def check_security_key(key):
    """Check if the provided security key matches teacher's key"""
    return key == SECURITY_KEY

@app.route('/')
def index():
    """Home/dashboard page"""
    # Get list of semesters and their file counts
    semesters = []
    semester_files = {}
    if os.path.exists(UPLOAD_FOLDER):
        semesters = [d for d in os.listdir(UPLOAD_FOLDER) 
                    if os.path.isdir(os.path.join(UPLOAD_FOLDER, d))]
        # Count files in each semester
        for semester in semesters:
            path = os.path.join(UPLOAD_FOLDER, semester)
            files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
            semester_files[semester] = len(files)
    return render_template('index.html', semesters=semesters, semester_files=semester_files)

@app.route('/semester/<semester>')
def semester(semester):
    """Display files in a specific semester"""
    path = os.path.join(UPLOAD_FOLDER, semester)
    files = []
    if os.path.exists(path):
        files = os.listdir(path)
    return render_template('semester.html', semester=semester, files=files)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Handle file uploads for teachers"""
    if request.method == 'POST':
        # Check security key
        if not check_security_key(request.form.get('security_key', '')):
            flash('Invalid security key. Access denied.', 'error')
            return redirect(url_for('upload'))

        # Check if a file was uploaded
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        semester = request.form.get('semester', '')
        
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            semester_path = os.path.join(UPLOAD_FOLDER, semester)
            
            # Create semester directory if it doesn't exist
            if not os.path.exists(semester_path):
                os.makedirs(semester_path)
            
            # Save the file
            file.save(os.path.join(semester_path, filename))
            flash('File uploaded successfully!', 'success')
            return redirect(url_for('semester', semester=semester))
        else:
            flash('Invalid file type', 'error')
            return redirect(request.url)

    return render_template('upload.html')

@app.route('/download/<semester>/<filename>')
def download(semester, filename):
    """Handle file downloads"""
    return send_from_directory(os.path.join(UPLOAD_FOLDER, semester), filename)



@app.route('/analyze-pdf', methods=['POST'])
def analyze_pdf():
    """Process PDF file and return summary"""
    try:
        data = request.json
        if not data:
            return jsonify({'success': False, 'error': 'No JSON data provided'}), 400
            
        semester = data.get('semester')
        filename = data.get('filename')
        question = data.get('question')
        
        if question:
            # If a question is provided, answer it using the currently loaded PDF
            result = answer_question(question)
            return jsonify(result)
            
        if not semester or not filename:
            return jsonify({'success': False, 'error': 'Missing semester or filename'}), 400
            
        file_path = os.path.join(UPLOAD_FOLDER, semester, filename)
        
        if not os.path.exists(file_path):
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        if not filename.lower().endswith('.pdf'):
            return jsonify({'success': False, 'error': 'Not a PDF file'}), 400
            
        app.logger.info(f"Processing PDF: {file_path}")
        
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
            
        result = summarize_pdf(file_path)
        
        if result['success']:
            return jsonify({
                'success': True,
                'summary': result['summary']
            })
        else:
            return jsonify({
                'success': False,
                'error': result['error']
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/delete/<semester>/<filename>', methods=['POST'])
def delete(semester, filename):
    """Handle file deletion (requires security key)"""
    try:
        if not check_security_key(request.form.get('security_key', '')):
            flash('Invalid security key. Access denied.', 'error')
            return redirect(url_for('semester', semester=semester))

        file_path = os.path.join(UPLOAD_FOLDER, semester, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
            flash('File deleted successfully!', 'success')
        else:
            flash('File not found', 'error')
        
        return redirect(url_for('semester', semester=semester))
    except Exception as e:
        app.logger.error(f"Error deleting file: {str(e)}")
        flash('Error deleting file', 'error')
        return redirect(url_for('semester', semester=semester))

# Create uploads directory and semester folders if they don't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Create default semester folders
default_semesters = ['Semester 1', 'Semester 2', 'Semester 3', 'Semester 4', 
                    'Semester 5', 'Semester 6', 'Semester 7', 'Semester 8']
for semester in default_semesters:
    semester_path = os.path.join(UPLOAD_FOLDER, semester)
    if not os.path.exists(semester_path):
        os.makedirs(semester_path)

if __name__ == '__main__':
    app.run(debug=True)