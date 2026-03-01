<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-orange?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-1.31%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Groq-LLaMA_3.3_70B-00A67E?style=for-the-badge&logo=meta&logoColor=white" />
  <img src="https://img.shields.io/badge/Gemini-2.0_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/Agents-5_Specialized-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" />
</p>

<br/>

<h1 align="center">⬡ AnalytIQ — Multi-Agent Data Analyst</h1>

<p align="center">
  <strong>Upload any CSV or Excel file — five specialised AI agents clean, analyse,<br/>
  visualise, report, and quality-gate the findings. Fully automated.</strong>
</p>

<p align="center">
  <a href="#-system-architecture">Architecture</a> ·
  <a href="#-agent-pipeline">Agents</a> ·
  <a href="#-features">Features</a> ·
  <a href="#-quick-start">Quick Start</a> ·
  <a href="#-project-structure">Structure</a> ·
  <a href="#-demo-datasets">Demo Datasets</a>
</p>

---

## 🏗 System Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                   AnalytIQ  v9.0                                 │
│                  Streamlit Web Application                        │
└──────────────────────┬───────────────────────────────────────────┘
                       │
       ┌───────────────┼──────────────────────┐
       ▼               ▼                      ▼
┌─────────────┐  ┌───────────────────┐  ┌────────────────────┐
│ Data Layer  │  │   Agent Layer     │  │    Query Lab       │
│             │  │   (Groq LLM)      │  │   (Gemini 2.0)     │
│ DataProcess │  │                   │  │                    │
│ · load CSV/ │  │  [1] Data Eng.    │  │  SQL Optimizer     │
│   Excel     │  │       ↓           │  │  DAX Optimizer     │
│ · clean &   │  │  [2] Analyst      │  │  Auto-Generate     │
│   profile   │  │       ↓           │  │  from Schema       │
│ · stats     │  │  [3] Visualizer   │  └────────────────────┘
│             │  │       ↓           │
│ DataViz     │  │  [4] Reporter     │
│ · auto      │  │       ↓           │
│   charts    │  │  [5] Quality Gate │
│ · plotly    │  └───────────────────┘
└─────────────┘          │
                         ▼
            ┌────────────────────────┐
            │      Output Layer      │
            │  · Analysis insights   │
            │  · Executive report    │
            │  · QG verdict + score  │
            │  · Agent memory log    │
            │  · Viz code (Python)   │
            │  · JSON / TXT export   │
            └────────────────────────┘
```

### Data Flow

```
CSV / Excel  (or built-in demo)
    │
    ├──▶  utils/data_processor.py  ──▶  cleaned DataFrame + profile
    │
    ├──▶  agents/crew_agents.py    ──▶  AI pipeline  (Groq)
    │          Agent 1 → 2 → 3 → 4 → Quality Gate
    │          (memory block passed between each agent)
    │
    ├──▶  utils/visualizer.py      ──▶  Plotly figures
    │
    └──▶  app.py  (Streamlit)      ──▶  rendered UI + exports
```

---

## 🤖 Agent Pipeline

Five agents run in sequence, each receiving a memory block from all prior agents:

| # | Agent | Role |
|---|-------|------|
| 1 | **Data Engineer** | Validates, cleans, and profiles the dataset |
| 2 | **Data Analyst** | Statistical analysis — patterns, correlations, anomalies |
| 3 | **Visualizer** | Generates Python / Plotly chart code |
| 4 | **Report Writer** | Writes a domain-framed executive report |
| 5 | **Quality Gate** | Audits every claim against the data profile · issues verdict |

**Domain awareness** — Finance · HR · Marketing · Healthcare · General  
**Model** — LLaMA 3.3 70B Versatile via Groq (free tier, sub-second latency)

---

## ✨ Features

| Module | Details |
|--------|---------|
| **Upload** | CSV / Excel · auto-detect types · instant preview |
| **Profile** | Column stats · null analysis · type breakdown · distributions |
| **Analytics** | Correlation matrix · segmentation · distribution · summary stats |
| **Visualization** | 8 chart types · Chart Builder · Auto-Generate · Gallery |
| **AI Engine** | 5-agent Groq pipeline · domain selector · memory log · QA verdict |
| **Query Lab** | SQL optimiser · DAX optimiser · auto-generate queries (Gemini 2.0) |
| **Export** | `.txt` report · `.json` full export · audit `.md` · pipeline download |
| **Demo data** | HR Analytics · E-commerce Sales · Finance Report (built-in) |

---

## ⚡ Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/Yashaswini-V21/Multi-Agent-Analysts.git
cd Multi-Agent-Analysts
pip install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file in the project root:

```env
# Required for AI Engine (5-agent pipeline)
GROQ_API_KEY=gsk_...        # https://console.groq.com  (free)

# Required for Query Lab (SQL/DAX optimizer)
GEMINI_API_KEY=AIza...      # https://aistudio.google.com/app/apikey  (free)

# Optional — model override
GROQ_MODEL=llama-3.3-70b-versatile
```

> **No API keys?** Upload → Profile → Analytics → Visualization all work without any key.

### 3. Run

```bash
streamlit run app.py
# or
py -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
Multi-Agent-Analysts/
│
├── app.py                  # Main Streamlit app (~2700 lines)
│                           #   · CSS design system (Inter + JetBrains Mono)
│                           #   · All 7 page functions
│                           #   · Sidebar navigation
│                           #   · Gemini Query Lab helpers
│
├── agents/
│   ├── crew_agents.py      # 5 GroqAgent classes + DataAnalysisCrew
│   └── prompts.py          # System prompts & DOMAIN_CONTEXTS
│
├── utils/
│   ├── data_processor.py   # DataProcessor — load, clean, profile
│   └── visualizer.py       # DataVisualizer — auto chart generation
│
├── outputs/
│   ├── charts/             # Saved chart exports
│   ├── data/               # Processed data exports
│   └── reports/            # Generated report files
│
├── sample_data.csv         # Small sample dataset for testing
├── requirements.txt        # Python dependencies
└── .env                    # API keys  (gitignored)
```

---

## 🗂 Demo Datasets

| Dataset | Rows | Domain | Columns |
|---------|------|--------|---------|
| 👥 **HR Analytics** | 200 | HR | Dept, Level, Age, Salary, Performance, Attrition |
| 🛒 **E-commerce Sales** | 200 | Marketing | Category, Region, Revenue, Status, Rating |
| 📈 **Finance Report** | 96 | Finance | Month, Revenue, COGS, GrossProfit, EBITDA |

---

## 🧭 Navigation Flow

```
Overview → Upload → Profile → Analytics → Visualize → AI Engine → Query Lab
```

Every page has **← Back** and **Forward →** buttons at the bottom.  
The sidebar radio always reflects the current page and stays stable during widget interactions.

---

## 🔑 API Keys

| Key | Purpose | Get it free |
|-----|---------|-------------|
| `GROQ_API_KEY` | 5-agent analysis pipeline | [console.groq.com](https://console.groq.com) |
| `GEMINI_API_KEY` | SQL / DAX Query Lab | [aistudio.google.com](https://aistudio.google.com/app/apikey) |

---

## 📦 Requirements

```
streamlit · pandas · numpy · plotly · python-dotenv
groq · google-genai · openpyxl · scipy
```

Full pinned versions in [`requirements.txt`](requirements.txt).

---

## 📄 License

MIT — free to use, modify, and distribute.

---

## 👩‍💻 Author

**Yashaswini V** · [@Yashaswini-V21](https://github.com/Yashaswini-V21)

---

<p align="center">
  <strong>⭐ Star this repo if it helped you!</strong><br/>
  Built with five AI agents and too much coffee ☕
</p>
