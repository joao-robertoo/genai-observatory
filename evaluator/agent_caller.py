"""
Agent caller module for genai-observatory.
Handles communication with Groq API for AI responses.
"""

import os
from dotenv import load_dotenv
from groq import Groq


# Load environment variables from .env file
load_dotenv()


def ask_agent(question: str) -> str:
    """
    Send a question to the Groq API and get a response.
    
    Args:
        question: The customer service question to ask
        
    Returns:
        The AI-generated response from the agent
    """
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in .env file.")
    
    client = Groq(api_key=api_key)
    
    system_prompt = "Você é Jhon, um assistente de atendimento ao cliente de e-commerce. Responda de forma clara e objetiva."
    
    message = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )
    
    return message.choices[0].message.content


if __name__ == "__main__":
    test_question = "Quero trocar meu produto, como faço?"
    print(f"📝 Pergunta: {test_question}\n")
    print("⏳ Aguardando resposta do agente...\n")
    
    try:
        response = ask_agent(test_question)
        print(f"✅ Resposta:\n{response}")
    except Exception as e:
        print(f"❌ Erro ao chamar o agente: {e}")
