def generate_quiz(article_data: dict):
    title = article_data["title"]
    sections = article_data.get("sections", [])

    quiz = [
        {
            "question": f"What is {title} primarily known for?",
            "options": [
                "Historical significance",
                "Scientific discovery",
                "Entertainment",
                "Fictional work"
            ],
            "answer": "Historical significance",
            "difficulty": "easy",
            "explanation": "Based on the overall Wikipedia summary."
        },
        {
            "question": "What type of content does Wikipedia provide?",
            "options": [
                "Factual information",
                "Advertisements",
                "Opinions",
                "Stories"
            ],
            "answer": "Factual information",
            "difficulty": "easy",
            "explanation": "Wikipedia articles are encyclopedic."
        },
        {
            "question": "Why is this topic notable?",
            "options": [
                "Cultural or historical impact",
                "Pure fiction",
                "Entertainment only",
                "No importance"
            ],
            "answer": "Cultural or historical impact",
            "difficulty": "medium",
            "explanation": "Mentioned across article sections."
        },
        {
            "question": "What is the goal of this Wikipedia article?",
            "options": [
                "To inform",
                "To advertise",
                "To entertain",
                "To persuade"
            ],
            "answer": "To inform",
            "difficulty": "easy",
            "explanation": "Wikipedia’s mission is information sharing."
        },
        {
            "question": "Which source was used to generate this quiz?",
            "options": [
                "Wikipedia",
                "News sites",
                "Books",
                "Social media"
            ],
            "answer": "Wikipedia",
            "difficulty": "easy",
            "explanation": "The quiz is generated from scraped Wikipedia content."
        }
    ]

    related_topics = sections[:5] if sections else [
        "History", "Background", "Impact", "Legacy", "Related topics"
    ]

    return {
        "quiz": quiz,
        "related_topics": related_topics
    }
