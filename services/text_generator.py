import os
import json
import base64
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class TextGenerator:
    def __init__(self):
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel("models/gemini-2.0-flash-lite")

    def generate_pokemon_from_image(self, image_path):
        
        # lire image
        with open(image_path, "rb") as f:
            image_bytes = f.read()

        prompt = """
        Analyse cette image comme une créature Pokémon.

        Détermine son TYPE PRINCIPAL en fonction de son apparence :

        - Bleu / eau → WATER
        - Rouge / feu / lave → FIRE
        - Vert / plante → GRASS
        - Noir / sombre → DARK
        - Roche / terre → ROCK
        - Glace / blanc → ICE
        - Énergie / éclairs → ELECTRIC
        - Fantomatique → GHOST
        - Dragon → DRAGON

        IMPORTANT :
        - Choisis UN SEUL type cohérent
        - Ne mets PAS toujours ELECTRIC

        Réponds STRICTEMENT en JSON :

        {
        "name": "",
        "description": "",
        "type": "",
        "abilities": [],
        "attacks": []
        }
        """

        response = self.model.generate_content([
            prompt,
            {"mime_type": "image/png", "data": image_bytes}
        ])

        text = response.text

        # nettoyer si Gemini ajoute ```json
        text = text.replace("```json", "").replace("```", "")

        try:
            return json.loads(text)
        except:
            return {
                "name": "ErrorMon",
                "description": text,
                "abilities": [],
                "attacks": []
            }