"""
Python Interview Preparation - Routes, Q&A, and Code Interpreter
"""
import subprocess
import sys
from flask import Blueprint, render_template, request, jsonify
from interview_prep.python_content import (
    PYTHON_QA,
    OOPS_QA,
    REAL_TIME_SCENARIOS,
    CODE_EXAMPLES,
)

python_bp = Blueprint('python', __name__)


def run_python_code(code: str, timeout: int = 5) -> tuple[str, str]:
    """Execute Python code safely with timeout. Returns (stdout, stderr)."""
    try:
        result = subprocess.run(
            [sys.executable, '-c', code],
            capture_output=True,
            text=True,
            timeout=timeout,
            env={**__import__('os').environ, 'PYTHONIOENCODING': 'utf-8'},
        )
        return (result.stdout or '', result.stderr or '')
    except subprocess.TimeoutExpired:
        return ('', 'Execution timed out (max 5 seconds)')
    except Exception as e:
        return ('', str(e))


@python_bp.route('/')
def index():
    """Python section home."""
    return render_template('python/index.html')


@python_bp.route('/questions')
def questions():
    """Python interview questions and answers."""
    return render_template(
        'python/questions.html',
        python_qa=PYTHON_QA,
        oops_qa=OOPS_QA,
        scenarios=REAL_TIME_SCENARIOS,
    )


@python_bp.route('/interpreter')
def interpreter():
    """Interactive code interpreter with pre-loaded examples."""
    return render_template(
        'python/interpreter.html',
        examples=CODE_EXAMPLES,
    )


@python_bp.route('/run', methods=['POST'])
def run_code():
    """Execute Python code and return output."""
    data = request.get_json() or {}
    code = data.get('code', '')
    if not code or len(code) > 10000:
        return jsonify({'stdout': '', 'stderr': 'Invalid or too long code'})
    blocked = ['import os', 'import subprocess', '__import__', 'eval(', 'exec(', 'open(', 'file(', 'compile(']
    code_lower = code.lower()
    for b in blocked:
        if b in code_lower:
            return jsonify({'stdout': '', 'stderr': f'Blocked: {b} not allowed for security'})
    stdout, stderr = run_python_code(code)
    return jsonify({'stdout': stdout, 'stderr': stderr})
