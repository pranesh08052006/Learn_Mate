# LearnMate Deployment Guide

## Deploy to Heroku

### Prerequisites
- Heroku account (free tier available)
- Git installed
- Heroku CLI installed

### Steps:

1. **Install Heroku CLI**
   ```bash
   # Download from: https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Initialize Git Repository**
   ```bash
   cd c:\Users\prane\Desktop\samplev2
   git init
   git add .
   git commit -m "Initial commit"
   ```

4. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

5. **Set Environment Variables**
   ```bash
   heroku config:set SECRET_KEY=your-random-secret-key-here
   ```

6. **Deploy to Heroku**
   ```bash
   git push heroku main
   ```

7. **Open Your App**
   ```bash
   heroku open
   ```

---

## Deploy to Render (Alternative)

### Steps:

1. **Create Render Account**
   - Go to https://render.com and sign up

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository

3. **Configure Service**
   - Name: learnmate
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

4. **Add Environment Variables**
   - SECRET_KEY: your-random-secret-key

5. **Deploy**
   - Click "Create Web Service"

---

## Deploy to PythonAnywhere

### Steps:

1. **Create Account**
   - Go to https://www.pythonanywhere.com

2. **Upload Files**
   - Use "Files" tab to upload your project

3. **Create Virtual Environment**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 myenv
   pip install -r requirements.txt
   ```

4. **Configure Web App**
   - Go to "Web" tab
   - Add new web app
   - Choose Flask
   - Set source code path
   - Set WSGI configuration file

5. **Reload Web App**

---

## Important Notes

- **Security Key**: The security key is "vinisha" for upload/delete operations
- **File Storage**: Uploaded files are stored in the `uploads/` folder
- **API Key**: Cohere API key is hardcoded in `pdf_processor.py` (consider using environment variables)
- **Max File Size**: Set to 500MB (adjust in app.py if needed)

## Post-Deployment

1. Test all features:
   - File upload
   - File download
   - File deletion
   - PDF chatbot
   - Video playback

2. Monitor logs:
   ```bash
   heroku logs --tail
   ```

3. Scale if needed:
   ```bash
   heroku ps:scale web=1
   ```
