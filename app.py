"""
Interview Preparation Web App
Covers Python, AWS, Data Engineering interview questions with interactive code interpreter
Run from PROJECT dir: python -m interview_prep.app
"""
import sys
from pathlib import Path

# Ensure parent dir in path for package imports when run as script
_root = Path(__file__).resolve().parent
if str(_root.parent) not in sys.path:
    sys.path.insert(0, str(_root.parent))

from flask import Flask, render_template
from interview_prep.python_routes import python_bp

app = Flask(__name__, template_folder=str(_root / 'templates'), static_folder=str(_root / 'static'))
app.config['SECRET_KEY'] = 'interview-prep-secret-key-2026'
app.config['MAX_CONTENT_LENGTH'] = 64 * 1024  # 64KB max for code execution

app.register_blueprint(python_bp, url_prefix='/python')


@app.route('/')
def home():
    return render_template('home.html')


if __name__ == '__main__':
    app.run(debug=True, port=5001)
