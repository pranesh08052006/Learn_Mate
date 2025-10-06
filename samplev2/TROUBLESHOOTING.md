# Troubleshooting 404 Errors

## Common Issues and Solutions

### 1. Render Deployment 404 Error

**Problem**: App shows 404 after deployment

**Solutions**:
- Ensure `render.yaml` is in root directory
- Check build logs for errors
- Verify start command: `gunicorn app:app`
- Make sure all dependencies are in `requirements.txt`

**Steps**:
```bash
# In Render Dashboard:
1. Go to your service
2. Check "Logs" tab for errors
3. Verify "Start Command" is: gunicorn app:app
4. Check "Environment" tab - add SECRET_KEY if missing
5. Manual Deploy → Clear build cache → Deploy
```

### 2. Vercel Deployment 404 Error

**Problem**: Routes not working on Vercel

**Solution**: Vercel has limitations with Flask file uploads
- Use Render or Heroku instead for this app
- Vercel is better for static/serverless apps

### 3. Heroku Deployment 404 Error

**Problem**: App not accessible after deployment

**Solutions**:
```bash
# Check logs
heroku logs --tail

# Ensure Procfile exists with:
web: gunicorn app:app

# Check if app is running
heroku ps

# Restart app
heroku restart

# Check buildpack
heroku buildpacks
# Should show: heroku/python
```

### 4. PythonAnywhere 404 Error

**Problem**: App shows 404 or errors

**Solutions**:
1. Check WSGI configuration file points to correct app
2. Reload web app after changes
3. Check error logs in "Log files" section
4. Verify virtual environment is activated
5. Ensure all paths are absolute

**WSGI Configuration**:
```python
import sys
path = '/home/yourusername/samplev2'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

### 5. Static Files Not Loading

**Problem**: CSS/JS files return 404

**Solutions**:
- Check static folder structure
- Verify Flask is serving static files
- Clear browser cache
- Check deployment platform static file settings

### 6. Upload Folder Issues

**Problem**: File uploads fail or 404 on download

**Solutions**:
```python
# Ensure uploads folder is created
# Add to app.py (already included):
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
```

## Recommended Deployment Platform

**For this app, use Render.com:**

1. Push code to GitHub
2. Go to https://render.com
3. New → Web Service
4. Connect GitHub repo
5. Settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Environment: Python 3
6. Add Environment Variable: `SECRET_KEY` = any random string
7. Deploy

## Quick Test Locally

```bash
cd c:\Users\prane\Desktop\samplev2
pip install -r requirements.txt
python app.py
# Visit: http://localhost:5000
```

## Still Having Issues?

Check these:
- [ ] All files committed to GitHub
- [ ] requirements.txt has all dependencies
- [ ] Procfile or render.yaml exists
- [ ] Environment variables set
- [ ] Build logs show no errors
- [ ] Start command is correct
- [ ] Python version compatible (3.10 or 3.11)
