from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

text = input("Paste the text to translate: ")
language = input("Translate into which language? ")

if text.strip() == "" or language.strip() == "":
    print("Please enter both the text and the language.")
    exit()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Translate this text in a " + language + "language: " + text + "Reply with only the translation"
)

print(response.text)