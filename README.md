# AI Study Assistant – Task 1

## Project Overview

The AI Study Assistant is an LLM-powered educational application developed using Python and Google's Gemini API.

It helps students understand their study materials by allowing them to upload PDF documents, ask questions, generate summaries, and practise through multiple-choice quizzes.

The application uses structured prompting to generate simple, student-friendly responses based on the uploaded study material.

## Features

1. **PDF Upload:** Extracts text from uploaded PDF study materials.
2. **Question Answering:** Answers students' questions using the uploaded PDF content.
3. **PDF Summarisation:** Generates summaries containing important definitions, concepts, points, and formulas.
4. **MCQ Quiz Generation:** Creates multiple-choice questions from the uploaded material.
5. **Quiz Evaluation:** Checks answers and calculates the student's score and percentage.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- PyPDF
- Python-dotenv
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Megsyra-Task-1-Gemini-API-connection/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   └── .env
│
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** The `.env` file contains the API key and must not be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Create a `.env` file inside the `backend` folder.

Add:

```env
GEMINI_API_KEY=your_actual_api_key
```

Replace the placeholder with your Gemini API key.

### 4. Run the application

From the project root directory, execute:

```bash
python backend/main.py
```

## How to Use

1. Run the application.
2. Enter the path of your study PDF.
3. Select an option from the main menu:
   - Ask a question from PDF
   - Summarise PDF
   - Generate and take a quiz
   - Upload another PDF
   - Exit
4. Follow the instructions displayed in the terminal.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and functions.
- Integrating an LLM through an API.
- Structured prompt design.
- PDF text extraction.
- Processing AI-generated JSON responses.
- Building an interactive command-line application.
- Using Git and GitHub for version control.

## Internship Task

**Task:** T1 – Build an LLM-powered application using Structured Prompting and API Integration.

**Domain:** AI/ML & Generative AI

**Organisation:** Megsyra Solutions

---

Developed as part of the AI/ML internship at Megsyra Solutions.