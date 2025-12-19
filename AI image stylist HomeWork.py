import requests
from PIL import Image,ImageEnhance, ImageFilter
from io import BytesIO
from config import API_key

def generate_image_from_text(prompt):
    API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
    headers = {"Authorization": f"Bearer {API_key}"}
    payload = {"inputs": prompt}
    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request Failed with status code: {response.status_code}, {response.text}")
    
def daylight_effect(image):
    image = ImageEnhance.Brightness(image).enhance(1.3)
    image = ImageEnhance.Contrast(image).enhance(1.1)
    image = image.filter(ImageFilter.GaussianBlur(radius=1))
    return image

def night_mood_effect(image):
    image = ImageEnhance.Brightness(image).enhance(0.9)
    image = ImageEnhance.Contrast(image).enhance(1.4)
    image = image.filter(ImageFilter.GaussianBlur(radius=0.5))
    return image

def main():
    print("Welcome to the AI Image Stylist!")
    prompt = input("Enter a text prompt to generate an image:\n").strip()

    try:
        print("Generating image...")
        image = generate_image_from_text(prompt)

        print("Applying daylight effect...")
        daylight_img = daylight_effect(image)
        daylight_img.show()
        print(f"Daylight Ediition saved.\n")

        print("Applying night effect...")
        night_img = night_mood_effect(image)
        night_img.show()
        print(f"Night Mood Edition saved.\n")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()