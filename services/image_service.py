import os
import requests
import base64
from pathlib import Path

HF_API_URL = "https://api-inference.huggingface.co/models/hakurei/waifu-diffusion"
HF_API_TOKEN = os.getenv("HF_API_TOKEN")  

def generate_anime_image(prompt: str, output_dir="generated_images"):
    if not HF_API_TOKEN:
        print("Error: Hugging Face API token not set.")
        return None

    headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
    payload = {
        "inputs": prompt,
        "options": {"wait_for_model": True},
        "parameters": {"return_type": "b64_json"}  
    }

    Path(output_dir).mkdir(parents=True, exist_ok=True)
    response = requests.post(HF_API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        print(f"Error generating image: {response.status_code} - {response.text}")
        return None

    try:
        data = response.json()
        image_b64 = data[0]["b64_json"]  
        image_bytes = base64.b64decode(image_b64)

        file_path = Path(output_dir) / "anime_image.png"
        with open(file_path, "wb") as f:
            f.write(image_bytes)

        print(f"🖼️ Image generated! Check it here: {file_path}")
        return str(file_path)

    except Exception as e:
        print("Error decoding image:", e)
        return None
