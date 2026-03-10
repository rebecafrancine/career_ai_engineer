import os
from groq import Groq
import re

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def clean_response(text: str):

    # remove blocos <think>...</think>
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)

    return text.strip()
def ask_llm(prompt, model):

    completion = client.chat.completions.create(
        model=model,
        temperature=0.3,
        messages=[
            {
                "role": "system",
                "content": """
                    Você é especialista em engenharia de dados e carreira.

                    Responda de forma direta e estruturada.
                    NÃO mostre raciocínio interno.
                    NÃO use <think>.
                    Retorne apenas a resposta final.
                    """
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = completion.choices[0].message.content
    return clean_response(content)