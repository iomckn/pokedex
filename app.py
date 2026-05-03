from flask import Flask, render_template, request
from services.image_generator import ImageGenerator
from services.text_generator import TextGenerator

app = Flask(__name__)

img_gen = ImageGenerator()
txt_gen = TextGenerator()


@app.route("/")
def index():
    return render_template("index.html")

from flask import render_template

@app.route("/resultat")
def resultat():
    return render_template("resultat.html")


@app.route("/generate", methods=["POST"])
def generate():

    # 1. Générer image
    image_path = img_gen.generate()

    # 2. Générer texte à partir de l’image
    data = txt_gen.generate_pokemon_from_image(image_path)

    return render_template(
        "resultat.html",
        image=image_path,
        name=data.get("name", ""),
        description=data.get("description", ""),
        type=data.get("type", "UNKNOWN"),
        abilities=data.get("abilities", []),
        attacks=data.get("attacks", [])
    )


if __name__ == "__main__":
    app.run(debug=False)