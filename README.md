# Interview Preparation Web App

Flask-based web app for interview preparation covering **Python**, **AWS**, and **Data Engineering**.

## Features

- **Python Q&A**: Core Python, OOPs, decorators, GIL, MRO, real-time scenarios
- **Interactive Code Interpreter**: Run Python code with pre-loaded examples
- **Code Examples**: Inheritance, Encapsulation, Fibonacci, Factorial, Leap Year, Prime Number, Armstrong, Class basics, Polymorphism, Decorator

## Quick Start

```bash
# From PROJECT directory
cd interview_prep
pip install -r requirements.txt
python -m app
```

Or from PROJECT root:

```bash
pip install -r requirements.txt
python -m interview_prep.app
```

App runs at **http://127.0.0.1:5001**

## Structure

```
interview_prep/
├── app.py              # Main Flask app
├── requirements.txt
├── templates/
│   ├── home.html       # Landing page
│   └── python/
│       ├── index.html
│       ├── questions.html
│       └── interpreter.html
└── interview_prep/
    ├── python_routes.py
    └── python_content.py
```

## Reference JD

Based on roles requiring: AWS, Python (4-9 yrs), Cloud Architecture, Monitoring, Security & Compliance, Docker/Kubernetes, CloudWatch, scripting.
