from transformers import pipeline

class EmotionChatbot:
    def __init__(self):
        print("Initialisation du moteur NLP et chargement du modèle d'émotions...")
        # Utilisation d'un modele de Hugging Face pour l'analyse d'emotions
        self.classifier = pipeline("text-classification", model="bhadresh-savani/distilbert-base-uncased-emotion", top_k=1)
        
        # Base de connaissances des réponses adaptées selon l'émotion détectée
        self.reponses_bien_etre = {
            "sadness": "Je perçois de la tristesse dans ce que vous dites. Prenez votre temps, je suis là pour vous écouter. Voulez-vous m'en parler ?",
            "anger": "Je comprends que cela puisse être très frustrant. Prenez une grande inspiration. Qu'est-ce qui vous met dans cet état ?",
            "fear": "Il est naturel de ressentir de l'anxiété ou de la peur face à certaines situations. Vous êtes en sécurité ici.",
            "joy": "C'est une excellente nouvelle ! Je suis ravi de voir que vous vous sentez bien aujourd'hui.",
            "surprise": "Oh, c'est inattendu ! Comment gérez-vous cette situation ?",
            "love": "C'est un très beau sentiment. Avoir du soutien positif est essentiel pour le bien-être.",
            "neutral": "Je vous écoute attentivement. Comment puis-je vous aider à vous sentir mieux aujourd'hui ?"
        }

    def analyser_et_repondre(self, texte_utilisateur):
       
        try:
            prediction = self.classifier(texte_utilisateur)
            emotion_detectee = prediction[0][0]['label']
            score_confiance = prediction[0][0]['score']

            reponse_bot = self.reponses_bien_etre.get(emotion_detectee, self.reponses_bien_etre["neutral"])

            return emotion_detectee, score_confiance, reponse_bot
            
        except Exception as e:
            print(f"Erreur lors de l'analyse NLP : {e}")
            return "erreur", 0.0, "Je rencontre une difficulté technique pour analyser votre message."

if __name__ == "__main__":
    bot = EmotionChatbot()
    print("Test local du moteur :")
    texte_test = "Je me sens vraiment seul et épuisé ces derniers temps."
    emo, score, rep = bot.analyser_et_repondre(texte_test)
    print(f"Texte : {texte_test}\nemotion : {emo} ({score:.2f})\nReponse : {rep}")