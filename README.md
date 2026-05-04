# 🔭 GenAI Observatory

### *Quando construir um agente de IA não é suficiente — você precisa garantir que ele continue funcionando bem.*

<br>

> **"Qualquer dev faz um chatbot. Poucos sabem dizer se ele ainda está funcionando corretamente amanhã."**

<br>

🔗 **[Demo ao vivo →](#)** | 📊 **[Dashboard →](#)** | 🧪 **[MLflow →](#)**

---

## ⚡ O Problema

Você lança um agente de IA. Ele responde bem no primeiro dia.

Mas e na semana que vem? No mês que vem?

Como você sabe se ele ainda está respondendo corretamente? Se ele está piorando em alguma categoria específica? Se a qualidade das respostas caiu de forma silenciosa?

**A resposta honesta: sem um sistema de avaliação, você não sabe.**

O GenAI Observatory resolve exatamente isso.

---

## 🧠 O que é isso?

Uma **plataforma completa de avaliação, monitoramento e observabilidade** para agentes de IA Generativa — construída do zero em Python puro.

O sistema fiscaliza automaticamente um agente conversacional, mede a qualidade das respostas com 3 métricas diferentes, detecta degradação ao longo do tempo e exibe tudo em um painel visual profissional.

```
┌─────────────────────────────────────────────────┐
│  AGENTE JHON (Llama 3.1 via Groq)               │
│  Recebe perguntas → Gera respostas              │
└────────────────────┬────────────────────────────┘
                     │ cada resposta é capturada
                     ▼
┌─────────────────────────────────────────────────┐
│  PIPELINE DE AVALIAÇÃO                          │
│  • ROUGE Score     — compara palavras           │
│  • Similaridade Semântica — compara significado │
│  • LLM-as-Judge    — outro modelo avalia        │
│  • Score Final     — média das 3 métricas       │
└────────────────────┬────────────────────────────┘
                     │ salva no banco SQLite
                     ▼
┌─────────────────────────────────────────────────┐
│  DRIFT DETECTOR                                 │
│  Compara médias antigas vs recentes             │
│  Dispara alerta se qualidade cair               │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│  DASHBOARD STREAMLIT + MLFLOW                   │
│  Gráficos, alertas, histórico, experimentos     │
└─────────────────────────────────────────────────┘
```

---

## 🎯 Funcionalidades

### 📋 Golden Dataset
10 perguntas de atendimento ao cliente com respostas esperadas definidas — a base de verdade do sistema de avaliação.

### 📐 Pipeline de Avaliação com 3 Métricas
- **ROUGE-L** — mede sobreposição de palavras entre resposta esperada e real
- **Similaridade Semântica** — usa `sentence-transformers` para medir se o *significado* está correto, mesmo com palavras diferentes
- **LLM-as-Judge** — um segundo modelo de linguagem lê as duas respostas e emite um veredito: `BOA`, `PARCIAL` ou `RUIM`

### 📉 Drift Detection
Compara a média de qualidade das últimas avaliações com o histórico completo. Se a diferença ultrapassar o threshold definido, o status muda para `DRIFT_DETECTADO`.

### 📊 Dashboard Visual
Painel interativo com Streamlit mostrando:
- Score geral e por categoria
- Distribuição de verdicts
- Evolução do score ao longo do tempo
- Histórico completo de avaliações
- Detalhes de cada resposta individual

### 🧪 MLflow Tracking
Cada rodada de avaliação gera um experimento rastreável no MLflow com todas as métricas, parâmetros e configurações do modelo.

---

## 🛠️ Stack Técnica

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.11 |
| LLM (Agente) | Groq API + Llama 3.1 8B Instant |
| LLM (Judge) | Groq API + Llama 3.1 8B Instant |
| Avaliação | sentence-transformers + rouge-score |
| Banco de dados | SQLite |
| Dashboard | Streamlit + Plotly |
| MLOps | MLflow |
| Deploy | Vercel / Railway (em breve) |

---

## 📁 Estrutura do Projeto

```
genai-observatory/
│
├── data/
│   └── golden_dataset.json      # 10 perguntas com respostas esperadas
│
├── evaluator/
│   ├── agent_caller.py          # Comunicação com o agente via Groq
│   ├── evaluator.py             # Pipeline de avaliação com 3 métricas
│   ├── drift_detector.py        # Detecção de degradação de qualidade
│   └── mlflow_tracker.py        # Registro de experimentos no MLflow
│
├── database/
│   └── db.py                    # Persistência em SQLite
│
├── dashboard/
│   └── app.py                   # Interface visual com Streamlit
│
├── .env.example                 # Template de variáveis de ambiente
├── requirements.txt             # Dependências Python
└── README.md
```

---

## 🚀 Como rodar localmente

### Pré-requisitos
- Python 3.11+
- Conta na [Groq Console](https://console.groq.com) com API Key

### Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/joao-robertoo/genai-observatory.git
cd genai-observatory

# 2. Crie o ambiente virtual
python -m venv venv
venv\Scripts\activate.bat  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env e adicione sua GROQ_API_KEY
```

### Execução

```bash
# Rodar avaliação completa
python evaluator/evaluator.py

# Abrir dashboard
streamlit run dashboard/app.py

# Ver drift
python evaluator/drift_detector.py

# Abrir MLflow
mlflow ui
```

---

## 📊 Resultados do Sistema

Rodada de avaliação com o agente Jhon (Llama 3.1 8B):

| Categoria | Score |
|---|---|
| Cancelamento | 59.57% |
| Pagamento | 56.45% |
| Troca | 57.56% |
| Rastreamento | 53.59% |
| Prazo de Entrega | 52.45% |
| **Média Geral** | **55.92%** |

> O sistema identificou automaticamente que "Prazo de Entrega" é a categoria com pior desempenho — informação impossível de obter sem um sistema de avaliação automatizado.

---

## 🎯 Conceitos demonstrados

- ✅ Agente conversacional com LLM real em produção
- ✅ Golden Dataset para avaliação de qualidade
- ✅ Múltiplas métricas de avaliação (ROUGE, Semântica, LLM-Judge)
- ✅ Drift Detection — monitoramento de degradação
- ✅ Pipeline de dados completo com SQLite
- ✅ Dashboard de observabilidade com Streamlit
- ✅ MLOps com MLflow tracking
- ✅ Boas práticas de segurança (API keys protegidas)

---

## 🔮 Roadmap

- [ ] Deploy em nuvem (Railway / Render)
- [ ] Alertas por email quando drift for detectado
- [ ] Suporte a múltiplos agentes simultâneos
- [ ] Comparação automática entre modelos diferentes
- [ ] API REST para integração externa
- [ ] Relatório PDF automático

---

## 👨‍💻 Autor

**João Roberto** — Desenvolvedor Web & AI Specialist

Construo agentes de IA, automações e sistemas de observabilidade para aplicações de inteligência artificial.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-João_Roberto-0077B5?style=flat&logo=linkedin)](https://linkedin.com/in/joaorobertoo)
[![Instagram](https://img.shields.io/badge/Instagram-@jrdev.ia-E4405F?style=flat&logo=instagram)](https://instagram.com/jrdev.ia)
[![GitHub](https://img.shields.io/badge/GitHub-joao--robertoo-181717?style=flat&logo=github)](https://github.com/joao-robertoo)

---

<p align="center">
  Construído com 🐍 Python · 🤖 Groq · 📊 Streamlit · 🧪 MLflow · ☕ e muita determinação
</p>
