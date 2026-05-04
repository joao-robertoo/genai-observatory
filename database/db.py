import sqlite3
import json
import os
from datetime import datetime

DB_PATH = "data/observatory.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            question TEXT,
            expected TEXT,
            actual TEXT,
            rouge_score REAL,
            similarity_score REAL,
            llm_verdict TEXT,
            llm_score REAL,
            llm_reason TEXT,
            final_score REAL,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_evaluation(result: dict, category: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO evaluations (
            timestamp, question, expected, actual,
            rouge_score, similarity_score, llm_verdict,
            llm_score, llm_reason, final_score, category
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        result["timestamp"],
        result["question"],
        result["expected"],
        result["actual"],
        result["rouge_score"],
        result["similarity_score"],
        result["llm_verdict"],
        result["llm_score"],
        result["llm_reason"],
        result["final_score"],
        category
    ))
    conn.commit()
    conn.close()

def get_all_evaluations():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM evaluations ORDER BY timestamp DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_average_score():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT AVG(final_score) FROM evaluations")
    result = cursor.fetchone()[0]
    conn.close()
    return round(result, 4) if result else 0.0

if __name__ == "__main__":
    init_db()
    print("Banco de dados inicializado com sucesso!")
    evals = get_all_evaluations()
    print(f"Registros na tabela: {len(evals)}")