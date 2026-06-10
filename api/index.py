from vercel_wsgi import make_wsgi_app
from app import app

# Vercel serverless entrypoint for the Flask app.
app = make_wsgi_app(app)
