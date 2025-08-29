# Financial Document Analyzer

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents. The system leverages CrewAI for agent orchestration and supports multiple analysis tasks, agents, and tools.  
**Supports both OpenAI and local Ollama models (e.g., deepseek-r1:latest) for offline/private LLM inference.**

---

## Bugs Found and How They Were Fixed

- **Imports and Function Signatures:** Fixed import errors and ensured correct context passing to CrewAI agents and tools.
- **LLM Initialization:** Added support for both OpenAI and Ollama (local/offline) models.
- **Agent and Tool Registration:** Registered tools as CrewAI-compatible classes/instances.
- **PDF Reading:** Uses PyMuPDF (`fitz`) for robust PDF extraction.
- **Prompt Inefficiencies:** Improved prompts for clarity and actionable outputs.
- **API Endpoint Issues:** Improved error handling and file cleanup.

---

## Setup Instructions

### 1. **Clone the Repository**
```sh
git clone <repo-url>
cd financial-document-analyzer-debug
```

### 2. **Install Required Libraries**
```sh
pip install -r requirements.txt
pip install pymupdf
```

### 3. **(Optional) Ollama Model Setup for Offline LLM**
- [Install Ollama](https://ollama.com/download) (Windows, Mac, Linux).
- Pull the model you want (e.g., deepseek-r1:latest):
  ```sh
  ollama pull deepseek-r1:latest
  ```
- Start the Ollama server:
  ```sh
  ollama serve
  ```
- The system will use the Ollama model if configured in `agents.py` (see below).

### 4. **Add a Sample Document**
- Download a financial PDF (e.g., Tesla Q2 2025 update) and save it as `data/sample.pdf`
- Or upload any financial PDF through the API endpoint

### 5. **Run the API**
```sh
uvicorn main:app --reload
```

---

## LLM Configuration

- **OpenAI (cloud):**  
  Uncomment and configure the OpenAI section in `agents.py` if you want to use OpenAI's GPT models.

- **Ollama (offline/local):**  
  By default, `agents.py` uses:
  ```python
  from langchain_community.chat_models import ChatOllama
  llm = ChatOllama(model="ollama/deepseek-r1:latest", temperature=0.2)
  ```
  Make sure the Ollama server is running and the model is pulled.

---

## API Documentation

### **Health Check**
- **Endpoint:** `GET /`
- **Response:** `{ "message": "Financial Document Analyzer API is running" }`

### **Analyze Financial Document**
- **Endpoint:** `POST /analyze`
- **Request:** `multipart/form-data`
  - `file`: PDF file to analyze
  - `query`: (optional) Analysis query string
- **Response:**
  - `status`: "success"
  - `query`: The query used
  - `analysis`: AI-generated analysis
  - `file_processed`: Name of the processed file

#### **Example Request**
```sh
curl -X POST "http://localhost:8000/analyze" -F "file=@data/sample.pdf" -F "query=What are the key investment risks in this report?"
```

---

## Tasks Supported

- **analyze_financial_document:**  
  Analyze the user's query using the provided financial document. Extract key financial insights, trends, and provide actionable investment recommendations.

- **investment_analysis:**  
  Review the financial data and provide buy/sell/hold recommendations. Focus on relevant financial ratios and explain their implications for investment decisions.

- **risk_assessment:**  
  Perform a risk analysis based on the financial document. Identify potential risks, their impact, and suggest mitigation strategies.

- **verification:**  
  Verify if the uploaded document is a financial document. Provide reasoning and highlight any financial terms found.

---

## Agents Available

- **financial_analyst:**  
  Senior Financial Analyst who provides market insights and investment advice.

- **verifier:**  
  Financial Document Verifier who checks if a document is financial in nature.

- **investment_advisor:**  
  Investment Guru and Fund Salesperson who recommends investment products and strategies.

- **risk_assessor:**  
  Extreme Risk Assessment Expert who provides risk analysis and mitigation strategies.

---

## Tools Available

- **read_financial_document:**  
  Reads a PDF financial document and returns its content as text.

- **SearchTool:**  
  Performs a web search using the Serper API (or returns a placeholder if no API key).

- **InvestmentTool.analyze_investment_tool:**  
  Placeholder for investment analysis logic.

- **RiskTool.create_risk_assessment_tool:**  
  Placeholder for risk assessment logic.

---

## How to Use All Tasks, Agents, and Tools

You can create new endpoints or scripts to trigger each task with different agents and tools.  
See `rough.py` for a script that tests all combinations.

---

## Example: Run All Combinations via Python Script

The following script (`rough.py`) demonstrates how to run every combination of agent, task, and tool.  
You can run this script to test all possible scenarios:

```python
from crewai import Crew, Process, Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import (
    analyze_financial_document,
    investment_analysis,
    risk_assessment,
    verification,
)
from tools import read_financial_document, InvestmentTool, RiskTool, search_tool

agents = [
    ("financial_analyst", financial_analyst),
    ("verifier", verifier),
    ("investment_advisor", investment_advisor),
    ("risk_assessor", risk_assessor),
]

tasks = [
    ("analyze_financial_document", analyze_financial_document),
    ("investment_analysis", investment_analysis),
    ("risk_assessment", risk_assessment),
    ("verification", verification),
]

tools = [
    ("read_financial_document", read_financial_document),
    ("InvestmentTool.analyze_investment_tool", InvestmentTool.analyze_investment_tool),
    ("RiskTool.create_risk_assessment_tool", RiskTool.create_risk_assessment_tool),
    ("search_tool", search_tool),
]

for agent_name, agent in agents:
    for task_name, task in tasks:
        for tool_name, tool in tools:
            print(f"\n=== Running: Agent={agent_name}, Task={task_name}, Tool={tool_name} ===")
            try:
                dynamic_task = Task(
                    description=task.description,
                    expected_output=task.expected_output,
                    agent=agent,
                    tools=[tool],
                    async_execution=False,
                )
                crew = Crew(
                    agents=[agent],
                    tasks=[dynamic_task],
                    process=Process.sequential,
                )
                result = crew.kickoff({'query': f'Demo query for {task_name}', 'file_path': 'data/sample.pdf'})
                print(result)
            except Exception as e:
                print(f"Error running combination: {e}")
```

**How to run all combinations:**
```sh
python rough.py
```

---

## Troubleshooting

- **PDF Reading Errors:**  
  Ensure you have `pymupdf` installed (`pip install pymupdf`).  
  If you see errors about missing `fitz`, check your Python environment.

- **Ollama Model Issues:**  
  Ensure the Ollama server is running and the model (e.g., `deepseek-r1:latest`) is pulled.

- **CrewAI Tool Compatibility:**  
  Tools must be static methods or classes compatible with CrewAI's requirements.

- **General Errors:**  
  If you encounter any other errors, please check the server logs for more details.

---

## Bonus Points

### **Queue Worker Model**
- To handle concurrent requests, integrate Celery and Redis.
- Move analysis logic to a Celery task and return a task ID for polling results.

### **Database Integration**
- Use SQLite, PostgreSQL, or MongoDB to store analysis results and user data.
- Save each analysis with metadata (timestamp, user, file name, query, result).

---

## Features

- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights
- Modular: Easily add new agents, tools, and tasks
- **Offline/Private LLM support via Ollama**

---

## License

MIT License
