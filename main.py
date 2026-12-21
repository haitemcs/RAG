import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()
ROOT = Path(__file__).resolve().parent
DB = ROOT / "leads.db"
app = FastAPI(title="IZIRI x Bônedu Assistant")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

FACTS = """
Bônedu is a language institute in Annaba, Algeria. Languages: English, French,
German, Spanish and Italian. Programmes include courses for children, teenagers
and adults, conversation classes, exam preparation and online courses.
Exam preparation includes IELTS, TCF, DELF/DALF, BEM and BAC.
Centre 1: 36 Bouzerrad Hocine Street, second floor, opposite El Watan events hall,
Annaba. Phone +213 770 26 77 27.
Centre 2: 02 Che Guevara Street, second floor, No. 4, La Colonne, next to Ibn Badis
medical analysis laboratory, Annaba. Phone +213 657 63 06 20.
Email: Bonedu.contact@gmail.com.
Reception Centre 1: Saturday 08:00-18:00; Sunday-Friday 09:00-18:00.
Reception Centre 2: Saturday-Thursday 08:30-17:00; closed Friday.
Bônedu publishes adult courses, conversation classes for B1+ learners and online
courses. Course prices, current schedules and available places can change and
must be confirmed by the institute.
"""
PROMPT = """You are a helpful Bônedu information assistant inside an independent
IZIRI prototype. Reply in the language used by the visitor (English, French or
Arabic). Use only these facts: """ + FACTS + """
Never invent prices, current schedules, available places, registration rules or
certificates. For changing details, direct the visitor to reception. Explain that
the practice test is only an estimate, not an official CEFR certificate and not
a replacement for the institute's placement assessment. Be concise and helpful.
"""

class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=1500)

class LeadInput(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    phone: str = Field(min_length=6, max_length=40)
    language: str = Field(max_length=30)
    level: str = Field(default="Not tested", max_length=30)
    goal: str = Field(default="", max_length=300)
    consent: bool

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT,
        language TEXT, level TEXT, goal TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
init_db()

def demo_answer(q):
    q = q.lower()
    if any(x in q for x in ["where", "location", "address", "situé", "adresse", "وين", "العنوان"]):
        return "Bônedu has two centres in Annaba:\n\nCentre 1: 36 Bouzerrad Hocine Street, 2nd floor, opposite El Watan events hall.\nCentre 2: 02 Che Guevara Street, 2nd floor, No. 4, La Colonne, next to Ibn Badis laboratory.\n\nWould you like directions or reception hours?"
    if any(x in q for x in ["hour", "open", "horaire", "وقت", "opening"]):
        return "Reception hours:\nCentre 1: Saturday 08:00-18:00; Sunday-Friday 09:00-18:00.\nCentre 2: Saturday-Thursday 08:30-17:00; closed Friday. Class schedules vary by group."
    if any(x in q for x in ["price", "cost", "fee", "prix", "combien", "السعر"]):
        return "Prices depend on the programme and may change. Please confirm the current price with Bônedu: +213 770 26 77 27 or Bonedu.contact@gmail.com."
    if any(x in q for x in ["phone", "contact", "email", "call", "téléphone"]):
        return "Contact Bônedu: +213 770 26 77 27 (Centre 1), +213 657 63 06 20 (Centre 2), or Bonedu.contact@gmail.com."
    if any(x in q for x in ["online", "distance", "à distance"]):
        return "Bônedu publishes online course options. Contact reception to confirm current languages, groups and schedules."
    if any(x in q for x in ["child", "children", "teen", "enfant", "طفل"]):
        return "Bônedu offers programmes for children, teenagers and adults. Which language and age group are you asking about?"
    if any(x in q for x in ["ielts", "tcf", "delf", "dalf", "bem", "bac", "exam"]):
        return "Bônedu lists preparation for IELTS, TCF, DELF/DALF, BEM and BAC. The right class depends on your level and objective."
    if any(x in q for x in ["language", "langue", "teach", "offer", "which"]):
        return "Bônedu offers English, French, German, Spanish and Italian, with general courses, conversation, exam preparation and online options."
    if any(x in q for x in ["conversation", "speaking", "oral"]):
        return "Bônedu publishes conversation classes for B1+ learners in small groups. Ask reception to confirm current group availability."
    if any(x in q for x in ["register", "registration", "sign up", "inscription", "enroll"]):
        return "I can guide you. Which language do you want to learn, and are you interested in in-person or online classes? Reception confirms final registration details."
    return "I can help with languages, programmes, centres, reception hours, online learning, exam preparation and registration. What would you like to know?"

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "ai_enabled": bool(os.getenv("OPENAI_API_KEY"))}

@app.post("/api/chat")
def chat(data: ChatInput):
    message = data.message.strip()
    if not message:
        raise HTTPException(400, "Message cannot be empty")
    answer = None
    if os.getenv("OPENAI_API_KEY"):
        try:
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            result = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[{"role": "system", "content": PROMPT},
                          {"role": "user", "content": message}],
                temperature=0.2, max_tokens=350)
            answer = result.choices[0].message.content
        except Exception:
            answer = None
    if not answer:
        answer = demo_answer(message)
    return {"answer": answer, "mode": "ai" if os.getenv("OPENAI_API_KEY") else "demo"}

@app.post("/api/leads")
def save_lead(data: LeadInput):
    if not data.consent:
        raise HTTPException(400, "Consent is required")
    with sqlite3.connect(DB) as con:
        cur = con.execute(
            "INSERT INTO leads (name,phone,language,level,goal) VALUES (?,?,?,?,?)",
            (data.name, data.phone, data.language, data.level, data.goal))
        lead_id = cur.lastrowid
    return {"saved": True, "lead_id": lead_id, "message": "Your enquiry was saved in this local demo."}
