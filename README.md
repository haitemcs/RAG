# IZIRI x Bônedu Language Assistant

An independent website chatbot prototype for Bônedu, built by IZIRI.

## Open the demo and take a test inside the assistant

**[OPEN THE INTERACTIVE DEMO (demo.html)](demo.html)**

The English and French tests now run directly inside the **Assistant chat**. There is no separate assessment tab.

1. Open the demo and stay in **Assistant**.
2. Click **Take the English test** or **Take the French test** in the suggested prompts, or type “English test” / “French test”.
3. Answer each question in the chat. Select an option, then click **Check answer** to see feedback and an explanation.
4. Continue through all 20 questions to receive your score and indicative level.

There are **20 English questions + 20 French questions** (40 total).

> If GitHub shows the HTML source instead of the working interface, download the file: open [demo.html](demo.html), click **Raw**, then press **Ctrl+S** and save it as `demo.html`. Open the saved file in Chrome or Firefox.

## What the demo demonstrates

- Conversational website assistant with guided course discovery.
- Answers about languages, courses, both Annaba centres, reception hours, online learning and contact details.
- English and French practice assessments with four choices, answer feedback, explanations, progress, final score and an indicative level.
- Course enquiry summary and free-consultation request preview.
- Centre information and contact details.
- Responsive layout and lightweight animations.

## Run the full FastAPI version locally

Install Python 3.10 or newer, then run:

    python -m venv .venv
    pip install -r requirements.txt

Copy `.env.example` to `.env`. Add an OpenAI API key to enable natural AI responses. Without a key, built-in demo answers still work.

Start the app:

    uvicorn main:app --reload

Open http://127.0.0.1:8000

## Important limitations

This is an independent concept demonstration, not an official Bônedu service and not connected to its systems. Confirm all public information with the institute before deployment.

The English/French assessments are illustrative practice quizzes, not validated CEFR assessments or certificates. They do not comprehensively assess speaking, listening or writing and must not replace the institute's placement assessment.

Prices, schedules and available seats can change, so the assistant directs visitors to reception rather than inventing current details. The standalone `demo.html` forms only prepare local summaries; they do not send or store enquiries. The FastAPI version stores enquiries in a local SQLite file and is not production-ready personal-data handling.

WhatsApp and Instagram are not connected yet. Those channels require Meta app setup, permissions and webhook integration.
