from diffusers import StableDiffusionPipeline
import torch
import os


class ImageGenerator:
    def __init__(self):
        device = "cuda" if torch.cuda.is_available() else "cpu"

        dtype = torch.float16 if device == "cuda" else torch.float32

        self.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=dtype
        )
        self.pipe.safety_checker = None

        self.pipe.to(device)

        self.pipe.load_lora_weights("./pytorch_lora_weights.safetensors")

    def generate(self, filename="pokemon.png"):
        prompt = "a new pokemon creature"

        image = self.pipe(
            prompt,
            height=512,
            width=512
        ).images[0]

        os.makedirs("static/generated", exist_ok=True)
        path = f"static/generated/{filename}"
        image.save(path)

        return path