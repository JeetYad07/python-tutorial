from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-flash-latest",
    input="Explain How AI works"
)

print(interaction.output_text)