# Shrunify AI - Campus FAQ Chatbot Assistant

## Overview

Shrunify AI is a full-stack web application that answers common student questions about campus services. It is built with Python, Flask, SQLite and a responsive HTML, CSS and JavaScript interface. Students can ask about admissions, fees, examinations, timetable, placements, hostel, attendance and library services.

Note: this is a rule-based FAQ chatbot that uses keyword matching against a local SQLite knowledge base. It is not a generative AI model. It needs no API key, paid service or internet connection after the dependencies are installed.

## Key Features

- Responsive student chatbot interface (HTML5, CSS3, JavaScript)
- FAQ knowledge base stored in a SQLite database using Flask-SQLAlchemy ORM
- Keyword matching with a fallback response for unknown questions
- Suggested question chips and topic shortcuts
- Admin page to add and delete FAQ entries
- Recent chat history view stored in the database
- REST API endpoints: POST /api/chat and GET /api/faqs
- Input validation and automated tests with pytest

## Tech Stack

- Language: Python 3.10+
- Backend: Flask, REST API, JSON
- Database: SQLite, Flask-SQLAlchemy (ORM)
- Frontend: HTML5, CSS3, JavaScript
- Testing: pytest
- Tools: Git, GitHub, VS Code

## Installation

1. Download or extract the project folder and open it in VS Code.

2. Create and activate a virtual environment.

   Windows PowerShell:

       py -m venv .venv
       .venv\Scripts\Activate.ps1

   Windows CMD:

       py -m venv .venv
       .venv\Scripts\activate

   macOS or Linux:

       python3 -m venv .venv
       source .venv/bin/activate

3. Install the dependencies.

       python -m pip install --upgrade pip
       pip install -r requirements.txt

## Usage

Start the application:

    python app.py

- Student chatbot: http://127.0.0.1:5000
- Admin page: http://127.0.0.1:5000/admin

The SQLite database is created automatically on first run and seeded with sample FAQs.

## Running Tests

    pytest -q

## API Reference

Send a chat message:

    POST /api/chat
    Content-Type: application/json

    {"message": "How do I apply for admission?"}

Example response:

    {"reply": "Visit the college admissions office ..."}

List all FAQs:

    GET /api/faqs

## Project Structure

    ShrunifyAI/
        app.py              Flask application, routes, models and matching logic
        requirements.txt    Python dependencies
        README.md           Project documentation
        .gitignore          Files excluded from Git
        templates/
            base.html       Base layout
            index.html      Student chatbot page
            admin.html      Admin page for FAQ management
        static/
            style.css       Styles
            app.js          Frontend chat logic
        tests/
            test_app.py     Automated tests

## How It Works

1. The browser sends the student's message to the POST /api/chat endpoint.
2. Flask validates the message.
3. The application compares the words in the message with each FAQ category, question and answer.
4. The FAQ with the highest word overlap is returned as the reply.
5. The question and answer are saved to the chat history table.

## Limitations

- Matching is based on word overlap, not semantic search. If two FAQs share similar words, the best answer may not always be returned.
- The admin page has no login protection. Do not expose it publicly until authentication and authorization are added.
- Sample FAQ content must be replaced with verified information from your college.

## Customization

- Replace the sample FAQ text with verified college information.
- Add your institution name and logo in templates/base.html.
- Add categories such as transport, scholarships, departments and events.
- Do not publish private student records or unverified phone numbers.

## Future Improvements

- Admin login with role-based access control
- FAQ edit form and category management
- Text normalization and synonym mapping
- Department-specific FAQ collections
- Semantic search or LLM integration
- Deployment with environment-based configuration

## Publishing to GitHub

Create an empty repository named shrunify-ai-campus-assistant, then run these commands from the project folder:

    git init
    git add .
    git commit -m "Build Shrunify AI campus assistant mini project"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/shrunify-ai-campus-assistant.git
    git push -u origin main

Replace YOUR-USERNAME with your GitHub username. Do not upload the .venv folder, database files, secrets or personal data.

## Resume Bullet Points

- Developed a full-stack campus FAQ chatbot using Python, Flask, SQLite and Flask-SQLAlchemy with a responsive HTML, CSS and JavaScript interface.
- Designed REST API endpoints (POST /api/chat, GET /api/faqs) with JSON request validation and a fallback response for unmatched queries.
- Built an admin dashboard for creating and deleting FAQ entries and a chat history view backed by a relational database.
- Wrote automated tests with pytest and managed the project with Git and GitHub.

## Academic Integrity

Use this project as a starting point. Understand each route, model and matching function, customize the FAQs and interface, and add your own tests and commit history. Credit any external assets or code you reuse.
