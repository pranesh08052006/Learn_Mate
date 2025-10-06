# LearnMate - Smart Learning Management System

A Flask-based learning management system with AI-powered PDF analysis using Cohere.

## Features
- 📚 Semester-wise file organization
- 🤖 AI chatbot for PDF summarization
- 🎥 Video player integration
- 🔒 Secure file management
- 📱 Responsive design

## Quick Deploy to Render

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com)

1. Fork this repository
2. Go to [Render.com](https://render.com)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Add environment variable: `SECRET_KEY` (any random string)
7. Click "Create Web Service"

## Local Development

```bash
# Clone repository
git clone <your-repo-url>
cd samplev2

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Visit http://localhost:5000
```

## Security Key

- **Upload/Delete**: `vinisha`
- **Download**: No key required

## File Structure

```
samplev2/
├── app.py              # Main Flask application
├── pdf_processor.py    # PDF analysis with Cohere AI
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku configuration
├── render.yaml        # Render configuration
├── static/            # CSS, JS files
├── templates/         # HTML templates
└── uploads/           # Uploaded files (8 semesters)
```

## Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues and solutions.

## Deployment Options

- **Render** (Recommended) - See [DEPLOYMENT.md](DEPLOYMENT.md)
- **Heroku** - Free tier available
- **PythonAnywhere** - Good for beginners

## Technologies

- Flask 3.0
- Cohere AI
- Bootstrap 5
- Font Awesome
- PyPDF2

## License

MIT License
