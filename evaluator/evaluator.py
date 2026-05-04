import os
import json
import sys
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq
from rouge_score import rouge_scorer
from sentence_transformers import SentenceTransformer, util

load_dotenv()

model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_rouge(expected: str, actual: str) -> float:
    scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)
    scores = scorer.score(expected, actual)
    return round(scores['rougeL'].fmeasure, 4)

def calculate_similarity(expected: str, actual: str) -> float:
    emb1 = model.encode(expected, convert_to_tensor=True)
    emb2 = model.encode(actual, convert_to_tensor=True)
    score = util.cos_sim(emb1, emb2).item()
    return round(score, 4)

def llm_judge(question: str, expected: str, actual: str) -> dict:
    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)
    prompt = f"""Voce e um avaliador de qualidade de respostas de IA.

Pergunta do usuario: {question}
Resposta esperada: {expected}
Resposta do agente: {actual}

Avalie se a resposta do agente foi boa comparada com a esperada.
Responda APENAS com JSON valido, sem texto adicional:
{{"verdict": "BOA", "score": 0.9, "reason": "explicacao curta"}}

Valores possiveis para verdict: BOA, PARCIAL, RUIM
Score deve ser entre 0.0 e 1.0"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)

def evaluate_response(question: str, expected: str, actual: str) -> dict:
    rouge = calculate_rouge(expected, actual)
    similarity = calculate_similarity(expected, actual)
    judge = llm_judge(question, expected, actual)
    final_score = round((rouge + similarity + judge["score"]) / 3, 4)
    return {
        "question": question,
        "expected": expected,
        "actual": actual,
        "rouge_score": rouge,
        "similarity_score": similarity,
        "llm_verdict": judge["verdict"],
        "llm_score": judge["score"],
        "llm_reason": judge["reason"],
        "final_score": final_score,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from evaluator.agent_caller import ask_agent
    from database.db import init_db, save_evaluation, get_average_score

    init_db()

    with open("data/golden_dataset.json", "r", encoding="utf-8") as f:
        dataset = json.load(f)

    resultados = []
    for item in dataset:
        print(f"\nAvaliando: {item['question'][:50]}...")
        actual = ask_agent(item["question"])
        result = evaluate_response(item["question"], item["expected_answer"], actual)
        save_evaluation(result, item["category"])
        resultados.append(result)
        print(f"  Verdict: {result['llm_verdict']} | Score final: {result['final_score']}")

    media = round(sum(r["final_score"] for r in resultados) / len(resultados), 4)
    print(f"\nMedia geral de qualidade: {media}")
    print(f"Total salvo no banco: {len(resultados)} registros")