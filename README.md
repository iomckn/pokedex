# 🧠🎮 AI Pokédex Generator

Ce projet est une application web permettant de générer automatiquement de nouveaux Pokémon à l’aide de l’intelligence artificielle.

## 🚀 Fonctionnalités
- Génération d’un Pokémon unique
- Nom, type, description, capacités et attaques générés automatiquement
- Interface Pokédex interactive avec animation de chargement
- Utilisation du GPU pour accélérer la génération

## 🧱 Technologies utilisées
- Python / Flask
- Stable Diffusion (diffusers)
- PyTorch (GPU)
- Gemini API (LLM)
- HTML / CSS / JavaScript

## 🧠 Fonctionnement
1. L’utilisateur clique sur START
2. Une image est générée
3. L’image est analysée par un LLM
4. Une fiche Pokémon est générée
5. Résultat affiché dans l’interface

## 📁 Structure
- app.py
- services/
- templates/
- static/
- pytorch_lora_weights.safetensors
- entrainement.ipynb

## 📊 Entraînement
Le fichier `entrainement.ipynb` est le notebook d’exploration qui a permis d’entraîner le modèle LoRA.

## ⚙️ Installation

```bash
git clone https://github.com/ton-repo/pokedex-ai.git
cd pokedex-ai
```

```bash
conda create -n pokemon python=3.10
conda activate pokemon
```

```bash
conda install pytorch torchvision torchaudio pytorch-cuda=12.1 -c pytorch -c nvidia
```

```bash
pip install -r requirements.txt
```

Créer un fichier `.env` :

```
GEMINI_API_KEY=ta_cle_api_ici
```

Lancer :

```bash
python app.py
```

Ouvrir :
http://127.0.0.1:5000

## ⚠️ Notes
- GPU recommandé
- Clé API Gemini obligatoire
- Quota API limité

## 🔮 Améliorations possibles
- Statistiques Pokémon
- Double type
- Sauvegarde
- Interface dynamique sans reload
