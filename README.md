# 🔭 GenAI Observatory

> *"Qualquer pessoa sabe construir um chatbot. Poucos sabem garantir que ele continua funcionando bem depois de lançado."*

**Plataforma completa de avaliação, monitoramento e observabilidade para agentes de IA Generativa.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Groq](https://img.shields.io/badge/LLM-Groq%20%2F%20Llama%203.1-orange)](https://groq.com)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red)](https://streamlit.io)
[![MLflow](https://img.shields.io/badge/MLOps-MLflow-lightblue)](https://mlflow.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## O Problema

Você lançou um agente de IA. Ele responde bem no primeiro dia.

Mas com o tempo surgem as perguntas inevitáveis:

- *Será que ele ainda está respondendo bem?*
- *Qual categoria de perguntas ele responde pior?*
- *Houve degradação na qualidade das respostas essa semana?*

Sem um sistema de avaliação, você nunca vai saber — a não ser lendo milhares de conversas manualmente.

**O GenAI Observatory resolve exatamente isso.**

---

## O que é

Um sistema completo que **fiscaliza agentes de IA automaticamente**, medindo a qualidade das respostas com três metodologias diferentes, detectando degradação ao longo do tempo e exibindo tudo em um painel visual profissional.

É o tipo de sistema que empresas como Google, Meta e EY usam internamente para garantir que seus modelos de IA continuam funcionando bem em produção.

---

## Arquitetura

```
┌─────────────────────────────────────────────────────┐
│  AGENTE (Jhon)                                      │
│  Llama 3.1 via Groq · responde perguntas            │
└────────────────────┬────────────────────────────────┘
                     │ cada resposta capturada
                     ▼
┌─────────────────────────────────────────────────────┐
│  PIPELINE DE AVALIAÇÃO (Python)                     │
│  • ROUGE Score — compara palavras usadas            │
│  • Similaridade Semântica — compara o significado   │
│  • LLM-as-Judge — outro modelo avalia a resposta    │
│  • Score Final — média das 3 métricas               │
└────────────────────┬────────────────────────────────┘
                     │ resultados persistidos
                     ▼
┌─────────────────────────────────────────────────────┐
│  BANCO DE DADOS (SQLite)                            │
│  histórico completo de todas as avaliações          │
└────────────────────┬────────────────────────────────┘
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
┌─────────────────┐   ┌──────────────────────┐
│  DRIFT DETECTOR │   │  DASHBOARD Streamlit  │
│  detecta se o   │   │  gráficos · alertas   │
│  agente piorou  │   │  histórico · análise  │
└─────────────────┘   └──────────────────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  MLFLOW TRACKING    │
                    │  experimentos ·     │
                    │  métricas · params  │
                    └─────────────────────┘
```

---

## Funcionalidades

### ✅ Golden Dataset
10 perguntas de e-commerce em 5 categorias (troca, prazo, cancelamento, rastreamento, pagamento), cada uma com a resposta ideal de referência.

### ✅ Pipeline de Avaliação com 3 Métricas
- **ROUGE-L** — mede sobreposição de palavras entre resposta real e esperada
- **Similaridade Semântica** — usa `sentence-transformers` para medir se o *significado* é equivalente
- **LLM-as-Judge** — um segundo modelo de linguagem avalia a resposta como BOA, PARCIAL ou RUIM e dá uma nota

### ✅ Drift Detection
Compara a média de qualidade das últimas avaliações com o histórico geral. Se a diferença ultrapassar o threshold configurável, o sistema emite alerta de degradação por categoria.

### ✅ Dashboard Streamlit
Painel visual completo com:
- Métricas de resumo em tempo real
- Gráfico de barras de score por categoria (escala de cor verde→vermelho)
- Pizza de distribuição de verdicts
- Evolução do score ao longo do tempo com linha de média
- Histórico completo filtrável
- Detalhes de cada avaliação individual

### ✅ MLflow Tracking
Cada rodada de avaliação é registrada como um experimento com todas as métricas, permitindo comparar diferentes versões do agente, prompts ou modelos ao longo do tempo.

---

## Stack

| Camada | Tecnologia | Função |
|--------|-----------|--------|
| Linguagem | Python 3.11 | Base do projeto |
| LLM | Groq / Llama 3.1 | Agente + juiz avaliador |
| Avaliação | sentence-transformers, rouge-score | Métricas de qualidade |
| Banco | SQLite | Persistência do histórico |
| Dashboard | Streamlit + Plotly | Visualização |
| MLOps | MLflow | Tracking de experimentos |
| Deploy | Streamlit Cloud / Render | Produção gratuita |

**Custo de operação: R$ 0,00** — stack 100% gratuita.

---

## Início Rápido

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/genai-observatory.git
cd genai-observatory
```

### 2. Configure o ambiente

```bash
python -m venv venv
venv\Scripts\activate.bat       # Windows
# source venv/bin/activate      # Linux/Mac

pip install -r requirements.txt
```

### 3. Configure sua chave de API

```bash
cp .env.example .env
# Edite o .env e coloque sua GROQ_API_KEY (gratuita em console.groq.com)
```

### 4. Execute

```bash
# Rodar avaliação completa
python evaluator/evaluator.py

# Abrir dashboard
streamlit run dashboard/app.py

# Registrar métricas no MLflow
python evaluator/mlflow_tracker.py
mlflow ui
```

Ou simplesmente: **duplo clique em `iniciar.bat`** (Windows).

---

## Estrutura do Projeto

```
genai-observatory/
├── data/
│   └── golden_dataset.json       # 10 perguntas com respostas de referência
├── evaluator/
│   ├── agent_caller.py           # Interface com o agente Groq
│   ├── evaluator.py              # Pipeline de avaliação (3 métricas)
│   ├── drift_detector.py         # Detecção de degradação
│   └── mlflow_tracker.py         # Registro de experimentos
├── database/
│   └── db.py                     # Persistência SQLite
├── dashboard/
│   └── app.py                    # Painel visual Streamlit
├── iniciar.bat                   # Script de inicialização (Windows)
├── requirements.txt
├── .env.example
└── README.md
```

---

## Requisitos Cobertos

Este projeto foi construído para demonstrar competências em avaliação e observabilidade de sistemas GenAI:

| Competência | Implementação |
|-------------|--------------|
| Agentes conversacionais com LLMs | `agent_caller.py` com Llama 3.1 via Groq |
| Golden Dataset e avaliação de outputs | `golden_dataset.json` + pipeline completo |
| Métricas de qualidade e viés | ROUGE + Similaridade Semântica + LLM Judge |
| Drift Detection | `drift_detector.py` com threshold configurável |
| Monitoramento em produção | Dashboard Streamlit com alertas |
| MLOps / LLMOps | MLflow tracking de experimentos |
| Python e pipelines de ML | 100% Python, arquitetura modular |

---

## Roadmap

- [ ] Suporte a múltiplos modelos para comparação A/B
- [ ] Alertas via e-mail/Slack ao detectar drift
- [ ] API REST para integração com outros sistemas
- [ ] Deploy containerizado com Docker
- [ ] Expansão do golden dataset com 100+ perguntas

---

## Contribuindo

Pull requests são bem-vindos. Para mudanças maiores, abra uma issue primeiro para discutir o que você gostaria de mudar.

---

## Licença

[MIT](LICENSE)

---


## 👨‍💻 Autor

**João Roberto** — Desenvolvedor Web & AI Specialist

Construo agentes de IA, automações com WhatsApp e sites premium para pequenas empresas.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-João_Roberto-0077B5?style=flat&logo=linkedin)](https://linkedin.com/in/joaorobertoo)
[![Instagram](https://img.shields.io/badge/Instagram-@jrdev.ia-E4405F?style=flat&logo=instagram)](https://instagram.com/jrdev.ia)
[![Portfolio](https://img.shields.io/badge/Portfolio-portifolio--nu--ruddy--64.vercel.app-000?style=flat&logo=vercel)](https://portifolio-nu-ruddy-64.vercel.app)

---

*Construído com Python · Groq · Streamlit · MLflow · sentence-transformers*
