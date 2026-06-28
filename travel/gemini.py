import os
from dotenv import load_dotenv
from google import genai

# Membaca file .env
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GENAI_API_KEY")
)

while True:
    pesan = input("Kamu: ")

    if pesan.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=pesan
    )

    print("AI:", response.text)