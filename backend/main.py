import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from scraper import scrape_wikipedia
from llm import generate_quiz
from database import SessionLocal, Quiz, create_db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_db()

class QuizRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {"message": "DeepKlarity Wiki Quiz API running"}

# =========================
# GENERATE QUIZ
# =========================
@app.post("/generate-quiz")
def generate_quiz_api(req: QuizRequest):
    try:
        article_data = scrape_wikipedia(req.url)
        quiz_data = generate_quiz(article_data)

        db = SessionLocal()
        quiz_entry = Quiz(
            url=req.url,
            title=article_data["title"],
            quiz_json=json.dumps({
                **article_data,
                **quiz_data
            })
        )
        db.add(quiz_entry)
        db.commit()
        db.refresh(quiz_entry)
        db.close()

        return {
            "id": quiz_entry.id,
            "url": req.url,
            "title": article_data["title"],
            "summary": article_data["summary"],
            "sections": article_data["sections"],
            "key_entities": article_data["key_entities"],
            "quiz": quiz_data["quiz"],
            "related_topics": quiz_data["related_topics"]
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# =========================
# HISTORY
# =========================
@app.get("/history")
def get_history():
    db = SessionLocal()
    quizzes = db.query(Quiz).all()
    db.close()

    return [
        {
            "id": q.id,
            "url": q.url,
            "title": q.title
        }
        for q in quizzes
    ]

# =========================
# QUIZ DETAILS
# =========================
@app.get("/quiz/{quiz_id}")
def get_quiz_details(quiz_id: int):
    db = SessionLocal()
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    db.close()

    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    stored = json.loads(quiz.quiz_json)

    return {
        "id": quiz.id,
        "url": quiz.url,
        "title": quiz.title,
        "summary": stored.get("summary", ""),
        "sections": stored.get("sections", []),
        "key_entities": stored.get("key_entities", {}),
        "quiz": stored.get("quiz", []),
        "related_topics": stored.get("related_topics", [])
    }
