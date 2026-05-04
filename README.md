# 🧠🎮 AI Pokédex Generator

Ce projet est une application web permettant de générer automatiquement de nouveaux Pokémon à l’aide de l’intelligence artificielle.

L’application combine :
- 🎨 un modèle de génération d’images (Stable Diffusion + LoRA)
- 🤖 un modèle LLM (Gemini) pour générer les informations textuelles
- 🌐 une interface web inspirée d’un Pokédex

---

## 🚀 Fonctionnalités

- Génération d’un Pokémon unique
- Création automatique :
  - Nom
  - Description
  - Type
  - Capacités
  - Attaques
- Interface interactive avec animation de chargement
- Utilisation du GPU pour accélérer la génération d’image

---

## 🧱 Technologies utilisées

- Python
- Flask
- Stable Diffusion (diffusers)
- PyTorch (GPU)
- Gemini API (LLM)
- HTML / CSS / JS

---

## 🧠 Fonctionnement

1. L’utilisateur clique sur **START / NEW POKEMON**
2. Une image est générée avec Stable Diffusion
3. L’image est envoyée au LLM
4. Le LLM génère une fiche Pokémon en JSON
5. Les données sont affichées dans l’interface web

---
## 📁 Structure du projet
.
├── app.py
├── services/
│ ├── image_generator.py
│ └── text_generator.py
├── templates/
│ ├── index.html
│ └── resultat.html
├── static/
│ ├── css/
│ └── generated/
├── pytorch_lora_weights.safetensors
├── entrainement.ipynb
└── requirements.txt


---

## 📊 Entraînement du modèle

Le fichier `entrainement.ipynb` correspond au notebook d’exploration et d’expérimentation.

Il a permis :
- d’explorer les données
- de tester différents paramètres
- d’entraîner le modèle LoRA utilisé pour la génération d’images

---

## ⚙️ Installation

### 1. Cloner le projet

bash
git clone https://github.com/ton-repo/pokedex-ai.git
cd pokedex-ai

### 2. Créer un environnement
conda create -n pokemon python=3.10
conda activate pokemon



3. Installer PyTorch (GPU recommandé)
conda install pytorch torchvision torchaudio pytorch-cuda=12.1 -c pytorch -c nvidia
4. Installer les dépendances
pip install -r requirements.txt
5. Créer le fichier .env

Crée un fichier .env à la racine du projet avec :

GEMINI_API_KEY=ta_cle_api_ici

👉 Tu peux obtenir une clé ici :
https://aistudio.google.com/app/apikey

6. Lancer l’application
python app.py

Puis ouvre ton navigateur :

http://127.0.0.1:5000
⚠️ Remarques importantes
Le modèle LoRA (pytorch_lora_weights.safetensors) doit être présent dans le projet
Une carte graphique (GPU) est fortement recommandée
L’API Gemini possède un quota limité en version gratuite
🔮 Améliorations possibles
Ajout de statistiques Pokémon (HP, attaque…)
Support du double type
Sauvegarde des Pokémon générés
Interface dynamique sans rechargement
Utilisation d’un modèle 100% local
