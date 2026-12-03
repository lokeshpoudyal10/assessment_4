from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

chatbot_app = FastAPI(title="NLP Chatbot API")

FAQ_DATA = {
    "hello hi hey greetings": "Hello! How can I help you today?",
    "what is your name who are you": "I am a lightweight NLP chatbot powered by TF-IDF and FastAPI.",
    "how do you work nlp algorithm": "I convert text into TF-IDF vectors and find the closest response using cosine similarity.",
    "classroom evaluation rubric marks": "The evaluation checks NLP logic, FastAPI endpoint design, Streamlit UI, and live cloud deployment.",
    "bye goodbye exit see you": "Goodbye! Good luck with your classroom evaluation.",
}

questions = list(FAQ_DATA.keys())
answers = list(FAQ_DATA.values())

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

class ChatRequest(BaseModel):
    message: str

@chatbot_app.post("/chat")
def chat(req: ChatRequest):
    user_vec = vectorizer.transform([req.message.lower()])
    similarities = cosine_similarity(user_vec, question_vectors).flatten()
    best_idx = similarities.argmax()

    if similarities[best_idx] < 0.2:
        reply = "I am not sure about that yet. Try asking about NLP, FastAPI, or the evaluation."
    else:
        reply = answers[best_idx]

    return {"reply": reply, "confidence": round(float(similarities[best_idx]), 2)}