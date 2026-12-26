# 🤖 Agentic AI – Intelligent Data Agent

An AI-powered multi-agent system built using **LangGraph** that automates database querying and ETL workflows through natural language instructions.

The system uses specialized agents to understand user requests, perform database operations, extract data from APIs, transform datasets, and generate meaningful results.

## 🎥 YouTube Tutorial

[Watch Project Tutorial](https://youtu.be/7yOmi4IX-Rs?si=_NGAHOomEPocRoqt)

## 🏗️ Architecture

The system consists of three main agents:

1. **Data Agent:** Understands user requests and routes tasks.
2. **SQL Analyst Agent:** Generates, validates, and executes SQL queries.
3. **ETL Analyst Agent:** Extracts, transforms, and stores datasets.

### Workflow

```text
             User Request
                  |
                  ▼
              Data Agent
                  |
           ┌──────┴──────┐
           ▼             ▼
       SQL Agent     ETL Agent
           |             |
      PostgreSQL     External APIs
           |             |
      Query Results   Data Processing
           |             |
           └──────┬──────┘
                  ▼
             Final Output
```

## ✨ Key Features

- **Multi-Agent Architecture:** Coordinates specialized agents using LangGraph.
- **Intelligent Routing:** Automatically classifies SQL and ETL requests.
- **Natural Language to SQL:** Converts user questions into SQL queries.
- **Database Integration:** Retrieves schema information and executes validated queries using PostgreSQL.
- **Automated ETL:** Extracts data from APIs and transforms datasets using Pandas.
- **Multiple Formats:** Supports CSV, JSON, and Parquet.
- **Adaptive LLM Selection:** Selects models based on task complexity.
- **Data Validation:** Uses Pydantic schemas and SQL validation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangChain | LLM integration |
| LangGraph | Agent orchestration |
| OpenAI / Anthropic | Language models |
| PostgreSQL | Database |
| Pandas | Data transformation |
| Pydantic | Data validation |

## 📦 Prerequisites

- Python 3.12+
- PostgreSQL
- OpenAI and/or Anthropic API key
- uv or pip

## 🚀 Installation

**1. Clone the repository**

```bash
git clone <repository-url>
cd Data_Agent
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -e .
```

Alternatively:

```bash
uv pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
ANTHROPIC_API_KEY=your_api_key
OPENAI_API_KEY=your_api_key

host=localhost
port=5432
user=postgres
password=your_password
database=data_agent_db
```

Replace the placeholder values with your credentials.

## 📁 Project Structure

```text
Data_Agent/
│
├── agents/
│   ├── data_agent.py
│   ├── sql_analyst.py
│   └── etl_analyst.py
│
├── Models/
│   └── schema.py
│
├── utils/
│   ├── database.py
│   ├── etl_tools.py
│   └── llm_pick.py
│
├── data/
│   ├── extract/
│   ├── transform/
│   └── sample_datasets/
│
├── main.py
├── feed_db.py
├── pyproject.toml
└── README.md
```

## 💻 Usage

Start the application:

```bash
python main.py
```

### Example 1: SQL Analysis

```text
Show the top 5 users who received
the highest ratings.
```

The SQL Analyst Agent generates and executes the required query.

### Example 2: API Data Extraction

```text
Fetch data from https://pokeapi.co/api/v2/pokemon
and save it as a CSV file.
```

The ETL Analyst Agent extracts and stores the data.

### Example 3: Data Transformation

```text
Filter rides.csv where rating > 4.5
and save the result as JSON.
```

The ETL Analyst Agent processes the dataset using Pandas.

## 🔐 Security

- Validates SQL queries before execution.
- Restricts destructive database operations.
- Uses environment variables for API keys and database credentials.
- Uses Pydantic for structured data validation.
- Executes generated Python code in a controlled environment.


---

**Version:** 0.1.0
