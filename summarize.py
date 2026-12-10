from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

text = input("Paste the text to summarize: ")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Summarize this in 1 sentence for a busy CEO: " + text,
) 

print(response.text)