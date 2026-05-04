import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import mlflow
from database.db import get_all_evaluations

def log_evaluation_run():
    evaluations = get_all_evaluations()
    if not evaluations:
        print("Nenhuma avaliacao encontrada no banco.")
        return

    mlflow.set_experiment("genai-observatory")

    with mlflow.start_run(run_name="avaliacao-agente-jhon"):
        scores = [e["final_score"] for e in evaluations]
        rouge_scores = [e["rouge_score"] for e in evaluations]
        sim_scores = [e["similarity_score"] for e in evaluations]
        llm_scores = [e["llm_score"] for e in evaluations]

        mlflow.log_metric("media_final_score", round(sum(scores) / len(scores), 4))
        mlflow.log_metric("media_rouge", round(sum(rouge_scores) / len(rouge_scores), 4))
        mlflow.log_metric("media_similaridade", round(sum(sim_scores) / len(sim_scores), 4))
        mlflow.log_metric("media_llm_score", round(sum(llm_scores) / len(llm_scores), 4))
        mlflow.log_metric("total_avaliacoes", len(evaluations))

        verdicts = [e["llm_verdict"] for e in evaluations]
        mlflow.log_metric("total_BOA", verdicts.count("BOA"))
        mlflow.log_metric("total_PARCIAL", verdicts.count("PARCIAL"))
        mlflow.log_metric("total_RUIM", verdicts.count("RUIM"))

        por_categoria = {}
        for e in evaluations:
            cat = e["category"]
            if cat not in por_categoria:
                por_categoria[cat] = []
            por_categoria[cat].append(e["final_score"])

        for cat, s in por_categoria.items():
            mlflow.log_metric(f"score_{cat}", round(sum(s) / len(s), 4))

        mlflow.log_param("modelo_agente", "llama-3.1-8b-instant")
        mlflow.log_param("modelo_juiz", "llama-3.1-8b-instant")
        mlflow.log_param("total_perguntas_dataset", len(evaluations))

        print("Experimento registrado no MLflow com sucesso!")
        print(f"Total de metricas logadas: {len(scores)} avaliacoes")

if __name__ == "__main__":
    log_evaluation_run()