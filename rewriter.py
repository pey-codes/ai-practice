from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

text = input("Paste the text to rewrite: ")
style = input("What style? (e.g. formal, friendly, short): ")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Rewrite this text in a " + style + "style: " + text,
)

print(response.text)