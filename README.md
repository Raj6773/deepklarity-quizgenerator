DeepKlarity – AI Wiki Quiz Generator

This project is a full stack web application built as part of the DeepKlarity hiring assignment.
The application takes a Wikipedia article URL, extracts its content, and generates a quiz based only on the article information.

The generated quizzes are stored in a PostgreSQL database, and users can view previously generated quizzes through a history section.

--------------------------------------------------
Project Objective

The main goal of this project is to:
- Accept a Wikipedia URL from the user
- Scrape article content using HTML scraping
- Generate a quiz with 5 questions
- Store quiz data in a PostgreSQL database
- Display both current and past quizzes using a simple UI

--------------------------------------------------
Application Features

Generate Quiz
- User enters a Wikipedia article URL
- Backend scrapes the article using BeautifulSoup
- Quiz is generated with:
  - Question
  - Four options
  - Correct answer
  - Difficulty level
  - Short explanation
- Quiz is displayed in a card-style layout

Past Quizzes
- Shows all previously generated quizzes
- Duplicate titles are avoided in the UI
- Each quiz has a View Details option
- Clicking opens a modal showing the full quiz

--------------------------------------------------
Technology Stack

Backend:
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- BeautifulSoup
- Uvicorn

Frontend:
- React.js
- HTML
- CSS
- JavaScript (Fetch API)

Database:
- PostgreSQL

--------------------------------------------------
Project Folder Structure

deepklarity-assignment/
backend/
- main.py
- scraper.py
- database.py
- llm.py
- requirements.txt

frontend/
- src/
  - App.js
  - App.css
  - index.js

sample_data/
- urls.txt
- oceanic_steamship.json
- alan_turing.json

README.md

--------------------------------------------------
API Endpoints

POST /generate-quiz
Request Body:
{
  "url": "https://en.wikipedia.org/wiki/Alan_Turing"
}

GET /history
GET /quiz/{id}

--------------------------------------------------
Database Design

Table: quizzes
- id (Primary Key)
- url
- title
- quiz_json

--------------------------------------------------
How to Run the Project

Backend:
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

Backend URL:
http://127.0.0.1:8000

Frontend:
cd frontend
npm install
npm start

Frontend URL:
http://localhost:3000

--------------------------------------------------
Conclusion

This project demonstrates backend API development, web scraping,
database integration, and React-based frontend development.
It follows all DeepKlarity assignment requirements.

--------------------------------------------------
Author

Raj Kishore Behera
B.Tech – Computer Science Engineering
Batch: 2026
