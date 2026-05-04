import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db import get_all_evaluations

DRIFT_THRESHOLD = 0.10

def detect_drift() -> dict:
    evaluations = get_all_evaluations()

    if len(evaluations) < 2:
        return {
            "status": "SEM_DADOS",
            "message": "Registros insuficientes para detectar drift.",
            "total_registros": len(evaluations)
        }

    scores = [e["final_score"] for e in evaluations]
    media_geral = round(sum(scores) / len(scores), 4)

    ultimos = scores[:5]
    media_recente = round(sum(ultimos) / len(ultimos), 4)

    diferenca = round(media_geral - media_recente, 4)
    drift_detectado = diferenca > DRIFT_THRESHOLD

    por_categoria = {}
    for e in evaluations:
        cat = e["category"]
        if cat not in por_categoria:
            por_categoria[cat] = []
        por_categoria[cat].append(e["final_score"])

    resumo_categorias = {
        cat: round(sum(scores) / len(scores), 4)
        for cat, scores in por_categoria.items()
    }

    pior_categoria = min(resumo_categorias, key=resumo_categorias.get)

    return {
        "status": "DRIFT_DETECTADO" if drift_detectado else "NORMAL",
        "media_geral": media_geral,
        "media_ultimas_5": media_recente,
        "diferenca": diferenca,
        "drift_detectado": drift_detectado,
        "threshold": DRIFT_THRESHOLD,
        "total_registros": len(evaluations),
        "score_por_categoria": resumo_categorias,
        "pior_categoria": pior_categoria
    }

if __name__ == "__main__":
    resultado = detect_drift()
    print("\n=== RELATORIO DE DRIFT ===")
    print(f"Status:          {resultado['status']}")
    print(f"Media geral:     {resultado['media_geral']}")
    print(f"Media recente:   {resultado['media_ultimas_5']}")
    print(f"Diferenca:       {resultado['diferenca']}")
    print(f"Total registros: {resultado['total_registros']}")
    print(f"\nScore por categoria:")
    for cat, score in resultado["score_por_categoria"].items():
        print(f"  {cat}: {score}")
    print(f"\nPior categoria:  {resultado['pior_categoria']}")