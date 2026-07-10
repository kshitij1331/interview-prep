"""Run the Interview Prep app. Execute from this directory: python run.py"""
import sys
from pathlib import Path

# Add parent to path so 'interview_prep' package is found
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from interview_prep.app import app

if __name__ == '__main__':
    app.run(debug=True, port=5001)
