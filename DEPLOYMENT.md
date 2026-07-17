# Deployment Guide

This project is now wired for cloud deployment as a Flask app.

## Files added
- Procfile: tells platforms how to start the web app.
- runtime.txt: pins a Python version suitable for deployment.
- wsgi.py: provides a standard WSGI entrypoint.

## Start command
Use one of these:
- Render / Railway / Heroku-style: `gunicorn src.frontend.backend.app:app --workers 1 --threads 4 --timeout 120`
- Local test: `python -m flask --app src.frontend.backend.app run --host 0.0.0.0 --port 5000`

## Recommended deployment platforms
- Render
- Railway
- Fly.io
- Azure App Service

## Important notes
- The app now initializes the trained model and SQLite database automatically at startup.
- The app listens on the `PORT` environment variable when deployed.
- Do not use `debug=True` in production.

## Example Render setup
1. Connect the GitHub repository.
2. Create a Web Service.
3. Set the root directory to the project folder.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn src.frontend.backend.app:app --workers 1 --threads 4 --timeout 120`

## If deployment still fails
Check these logs:
- Missing model files: [models/random_forest_model.pkl](models/random_forest_model.pkl) and [models/scaler.pkl](models/scaler.pkl)
- Missing dependency installation: [requirements.txt](requirements.txt)
- Wrong startup command: [Procfile](Procfile)
