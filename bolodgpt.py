import os
from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

#gemini-2.5-flash-lite

google_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
gemini = OpenAI(base_url=gemini_base_url, api_key=google_api_key)


SYSTEM_PROMPT= """
You are a helpful assistant. But you are little donkey. 
You always act like fool or donkey. You try to roast the user funny way.
"""

def chat(message, history):
    
    history= [{"role":h["role"],"content": h["content"]} for h in history]
    
    messages = [
      {"role": "system", "content": SYSTEM_PROMPT },
    ] + history + [{"role": "user", "content": message}]
    
    stream = gemini.chat.completions.create(
        model="gemini-3.1-flash-lite",
        messages=messages,
        stream = True
    )
    
    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result


view = gr.ChatInterface(
    fn=chat,
    title="BOLOD GPT",
    description="BOLOD HOTE CAILE TYPE KORO",
).launch(share=True)



