## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_core.tools import tool
import fitz  # PyMuPDF
from crewai.tools import tool
import requests

@tool
def read_financial_document(file_path: str = 'data/sample.pdf') -> str:
    """Reads a PDF financial document and returns its content as text."""
    doc = fitz.open(file_path)
    full_text = ""
    for page in doc:
        text = page.get_text()
        while "\n\n" in text:
            text = text.replace("\n\n", "\n")
        full_text += text + "\n"
    return full_text

class SearchTool:
    name = "Search Tool"
    description = "Performs a web search using the Serper API and returns the top results."
    args_schema = {"query": str}

    def _run(self, query: str):
        # Example: Use Serper API if API key is set, else fallback to a placeholder
        api_key = os.getenv("SERPER_API_KEY")
        if not api_key:
            return f"(No SERPER_API_KEY set. Would search for: {query})"
        url = "https://google.serper.dev/search"
        headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}
        payload = {"q": query}
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            results = data.get("organic", [])[:3]
            if not results:
                return "No search results found."
            return "\n".join(f"{i+1}. {r.get('title', '')} - {r.get('link', '')}" for i, r in enumerate(results))
        except Exception as e:
            return f"Search failed: {e}"

# Or just use a dummy function:
search_tool = SearchTool()


## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    def analyze_investment_tool(financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data
        # Clean up the data format
        processed_data = processed_data.replace("  ", " ")
        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    def create_risk_assessment_tool(financial_document_data):
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"