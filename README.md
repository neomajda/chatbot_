# Mental Health Chatbot & API (NLP & Emotion Detection)

Ce projet présente l'architecture backend et le moteur de traitement du langage naturel (NLP) d'un assistant conversationnel dédié au bien-être mental. 

## Contexte du Projet
Réalisé dans le cadre d'un projet académique (USTHB) en collaboration avec un environnement start-up (2023-2024), l'objectif était de développer un chatbot intelligent capable de comprendre l'état émotionnel de l'utilisateur pour adapter ses réponses, et de l'intégrer à une application mobile tierce.

## Architecture et Fichiers

* 1.  chatbot.py : Gère la logique conversationnelle et intègre un modèle Deep Learning (Hugging Face Transformers) pour la détection  des émotions dans les textes utilisateurs.
* 2. api_mobile.py:L'Interface d'intégration Mobile, il s'agit d'unn serveur backend développé avec FastAPI, permet l'envoie et la reception de requête au format JSON.
* 3. index.html : Une interface graphique plus légère concue pour tester l'API et le comportement du chatbot directement depuis un navigateur.

## Stack Technique
* Backend & API : Python 3, FastAPI, Uvicorn
* NLP & Deep Learning : Transformers (Hugging Face), logique Rasa
* Frontend (Demo) : HTML5, CSS3, JavaScript (Fetch API)