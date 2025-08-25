from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key = os.getenv("OPENAI_API_KEY")
)

texto_largo = """La inteligencia artificial (IA) es una rama de la informática que se centra en la creación de sistemas
capaces de realizar tareas que normalmente requieren inteligencia humana. Estas tareas incluyen el reconocimiento"""

respuesta = client.responses.create (
    model = "gpt-4o-mini",
    input = f"Resume el siguiente texto en 30 palabras del siguiente texto: {texto_largo}",
)

print(respuesta.output_text)