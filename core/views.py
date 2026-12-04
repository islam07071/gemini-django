import os
from django.http import HttpResponse
from dotenv import load_dotenv
from google import genai

load_dotenv()

def index(request):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or "ВСТАВЬТЕ" in api_key:
        return HttpResponse("Добавьте свой GEMINI_API_KEY в файл .env и перезапустите сервер.")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Привет! Скажи одним предложением, что API работает."
    )
    return HttpResponse(f"Ответ Gemini: {response.text}")
