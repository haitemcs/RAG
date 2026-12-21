# IZIRI x Bônedu Language Assistant

An independent website chatbot prototype for Bônedu, built by IZIRI.

## What it demonstrates

- A conversational website assistant.
- Answers about languages, courses, both Annaba centres, reception hours, online learning and contact details.
- Follow-up question chips after every assistant answer. Suggestions rotate so visitors can keep exploring.
- English and French practice placement quizzes.
- Estimated level and skill feedback.
- Course guidance and a registration enquiry form.
- FastAPI backend with optional OpenAI-powered answers.
- Local SQLite storage for demo enquiries.

## Run locally

Install Python 3.10 or newer, then run:

    python -m venv .venv
    pip install -r requirements.txt

Copy .env.example to .env. Add an OpenAI API key to enable natural AI responses. Without a key, built-in demo answers still work.

Start the app:

    uvicorn main:app --reload

Open http://127.0.0.1:8000

## Important

This is an independent concept demonstration, not an official Bônedu service and not connected to its systems. Confirm all public information with the institute before deployment.

The English/French assessment is a short illustrative practice quiz, not a validated CEFR assessment or certificate. It does not assess speaking, listening or writing comprehensively and must not replace the institute's placement assessment.

Prices, schedules and available seats can change, so the assistant directs visitors to reception rather than inventing current details. Enquiries are stored in a local SQLite file only; this is not production-ready personal-data handling.

WhatsApp and Instagram are not connected yet. The website is the first channel. Those channels require Meta app setup, permissions and webhook integration.
