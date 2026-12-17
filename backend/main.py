
import json
import time
from pypdf import PdfReader
from config import create_gemini_client, MODEL_NAME

# Connect to Gemini
client = create_gemini_client()

# Store the extracted PDF text
pdf_text = ""


# Step 1: Upload and read PDF
def upload_pdf():
    print("\nPlease enter the path of your study PDF.")

    pdf_path = input("PDF file path: ").strip().strip('"')

    if not pdf_path.lower().endswith(".pdf"):
        print("Please provide a PDF file.")
        return None

    try:
        reader = PdfReader(pdf_path)
        extracted_text = ""

        for page in reader.pages:
            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

        if not extracted_text.strip():
            print("No readable text found in this PDF.")
            return None

        print("\nPDF uploaded successfully!")
        print("Characters extracted:", len(extracted_text))

        return extracted_text

    except Exception as e:
        print("Error reading PDF:", e)
        return None
    
# Step 2: Answer questions from PDF
def ask_from_pdf(question, pdf_text):

    prompt = f"""
    You are a helpful engineering study assistant.

    Answer the student's question using ONLY
    the information in the study material below.

    Explain in simple English suitable for a
    12th-standard student.

    If the answer is not available in the material,
    clearly say so.

    STUDY MATERIAL:
    {pdf_text}

    STUDENT QUESTION:
    {question}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text

# Step 3: Summarise PDF
def summarize_pdf(pdf_text):

    prompt = f"""
    You are a helpful engineering study assistant.

    Summarise the following study material in
    simple English suitable for a 12th-standard student.

    Include:
    1. Main topic
    2. Important definitions
    3. Key concepts
    4. Important points in bullet form
    5. Important formulas, if available

    STUDY MATERIAL:
    {pdf_text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text

# Step 4: Generate MCQ Quiz
def generate_pdf_quiz(pdf_text, number_of_questions=5):

    prompt = f"""
    You are an expert educational quiz generator.

    Create exactly {number_of_questions} multiple-choice
    questions using ONLY the study material below.

    Requirements:
    1. Each question must have four options.
    2. Label options A, B, C and D.
    3. Only one option must be correct.
    4. Provide the correct answer.
    5. Provide a short explanation.

    Return ONLY valid JSON in this format:

    {{
        "questions": [
            {{
                "question": "Question text",
                "options": {{
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                }},
                "answer": "A",
                "explanation": "Explanation"
            }}
        ]
    }}

    STUDY MATERIAL:
    {pdf_text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    quiz_text = response.text.strip()

    if quiz_text.startswith("```"):
        quiz_text = quiz_text.split("\n", 1)[1]
        quiz_text = quiz_text.rsplit("```", 1)[0]

    quiz_data = json.loads(quiz_text)

    if "questions" not in quiz_data:
        raise ValueError("Invalid quiz format.")

    return quiz_data

# Step 5: Take Quiz and Calculate Score
def take_quiz(quiz_data):

    score = 0

    questions = quiz_data["questions"]

    print("\n========== AI STUDY QUIZ ==========")

    for i, question_data in enumerate(questions, start=1):

        print(f"\nQuestion {i}:")
        print(question_data["question"])

        for option, text in question_data["options"].items():
            print(f"{option}) {text}")

        while True:
            answer = input("\nYour answer (A/B/C/D): ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Invalid choice. Please enter A, B, C or D.")

        correct_answer = question_data["answer"].upper()

        if answer == correct_answer:
            print("Correct answer!")
            score += 1
        else:
            print("Incorrect!")
            print("Correct answer:", correct_answer)

        print("Explanation:", question_data["explanation"])

    total = len(questions)

    print("\n========== QUIZ RESULT ==========")
    print("Your score:", score, "/", total)

    percentage = (score / total) * 100 if total else 0

    print(f"Percentage: {percentage:.2f}%")

# Step 6: Main Study Bot Application
def student_study_bot():

    global pdf_text

    print("\n================================")
    print("       AI STUDY ASSISTANT")
    print("================================")

    # Upload PDF
    pdf_text = upload_pdf()

    if not pdf_text:
        print("Unable to load PDF. Exiting application.")
        return

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Ask a question from PDF")
        print("2. Summarise PDF")
        print("3. Generate and take Quiz")
        print("4. Upload another PDF")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":

            question = input("\nEnter your question: ")

            answer = ask_from_pdf(question, pdf_text)

            print("\n========== STUDY BOT ANSWER ==========")
            print(answer)

        elif choice == "2":

            summary = summarize_pdf(pdf_text)

            print("\n========== PDF SUMMARY ==========")
            print(summary)

        elif choice == "3":

            try:
                quiz_data = generate_pdf_quiz(pdf_text, 5)
                take_quiz(quiz_data)

            except Exception as e:
                print("Unable to generate quiz:", e)
        elif choice == "4":

            new_pdf_text = upload_pdf()

            if new_pdf_text:
                pdf_text = new_pdf_text

        elif choice == "5":

            print("\nThank you for using AI Study Assistant!")
            break

        else:

            print("Invalid choice. Please select 1 to 5.")


# Start the application
if __name__ == "__main__":
    student_study_bot()




