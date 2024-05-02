from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from chatbot import EmotionChatbot

app = FastAPI(title="Mental Health API", description="Backend d'intégration du Chatbot via FastAPI")
bot = EmotionChatbot()

origines_autorisees = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1",
    "http://127.0.0.1:8000",
    "http://localhost:5500",  
    "http://127.0.0.1:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origines_autorisees,  
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


class MessageUtilisateur(BaseModel):
    texte: str
    id_utilisateur: str = "anonyme"

@app.get("/")
def route_racine():
    return {"statut": "serveur pret a recevoir des requetes"}

@app.post("/chat")
async def route_conversation(message: MessageUtilisateur):
    
    if not message.texte.strip():
        raise HTTPException(status_code=400, detail="Le message ne peut pas etre vide!!!")

    emotion, confiance, reponse = bot.analyser_et_repondre(message.texte)

    return {
        "statut": "succes",
        "donnees_entree": {
            "utilisateur": message.id_utilisateur,
            "message": message.texte
        },
        "analyse_ia": {
            "emotion_dominante": emotion,
            "score_confiance": round(confiance, 4)
        },
        "reponse_chatbot": reponse
    }