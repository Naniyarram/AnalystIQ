# 🤖 Multi-Agent AI Data Analyst System

An AI-powered **Multi-Agent Data Analysis System** that automatically analyzes datasets, generates insights, and produces visualizations using Large Language Models and collaborative AI agents.

This project demonstrates how **multiple specialized AI agents** can work together to perform complex analytical tasks such as data exploration, visualization, and insight generation.

---

## 📌 Project Overview

Traditional data analysis requires manual exploration, visualization, and interpretation. This project automates that workflow using **AI agents that collaborate to analyze datasets and generate insights automatically.**

The system allows users to upload datasets and receive:

- 📊 Automated data exploration
- 🧠 AI-generated insights
- 📈 Interactive visualizations
- 📋 Structured analytical summaries

---

## 🚀 Features

- ✅ Upload and analyze datasets easily
- ✅ Automated Exploratory Data Analysis (EDA)
- ✅ AI-generated analytical insights
- ✅ Interactive visualizations
- ✅ Multi-Agent collaboration for task execution
- ✅ Natural language query support
- ✅ Real-time dashboard using Streamlit

---

## 🧠 Multi-Agent Architecture

The system uses multiple specialized AI agents to divide the analysis workflow:

### 1️⃣ Data Analyst Agent
- Understands the dataset structure
- Performs initial exploration
- Identifies data types and quality issues

### 2️⃣ Visualization Agent
- Generates charts and graphs
- Creates interactive visualizations
- Optimizes visual representations

### 3️⃣ Insight Generation Agent
- Extracts patterns and trends
- Produces analytical summaries
- Identifies key findings

### 4️⃣ Coordinator Agent
- Orchestrates communication between agents
- Ensures structured workflow execution
- Manages task dependencies

**Benefits:** This multi-agent design improves reasoning, modularity, and scalability.

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| **Language** | Python |
| **LLM** | Groq API (Llama Models) |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly, Matplotlib |
| **Framework** | Streamlit |
| **Environment** | python-dotenv |

---

## 📊 Workflow

```
User uploads dataset
    ↓
Data Agent analyzes structure
    ↓
Visualization Agent creates charts
    ↓
Insight Agent generates summary
    ↓
Results displayed on Streamlit dashboard
```

---

## 📸 Demo

![Screenshot](https://github.com/user-attachments/assets/2a21a135-9162-4fc2-8616-9cffe19aa9b0)

---

## ⚙️ Installation

### Prerequisites
- Python 3.8+
- Groq API Key

### Steps

1. **Clone the repository:**
```bash
git clone https://github.com/Naniyarram/AnalystIQ.git
cd AnalystIQ
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Create a `.env` file** in the root directory:
```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

4. **Run the application:**
```bash
streamlit run app.py
```

5. **Open in browser:**
```
http://localhost:8501
```

---

## 📁 Project Structure

```
AnalystIQ/
│
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (create locally)
├── README.md                 # Project documentation
│
├── agents/                   # AI Agent modules
│   ├── analyst_agent.py      # Data analysis agent
│   ├── visualization_agent.py # Visualization agent
│   └── insight_agent.py      # Insight generation agent
│
├── utils/                    # Utility functions
│   ├── data_processing.py    # Data handling and preprocessing
│   └── visualization.py      # Visualization utilities
│
└── .gitignore               # Git ignore file
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-----------|---------|
| `GROQ_API_KEY` | Your Groq API key | `gsk_xxxxxxxxxxxx` |
| `GROQ_MODEL` | Model to use | `llama-3.3-70b-versatile` |


---

**Last Updated:** 2026-03-05
