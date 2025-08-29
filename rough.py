from crewai import Crew, Process
from agents import investment_advisor
from task import investment_analysis
from tools import InvestmentTool

crew = Crew(
    agents=[investment_advisor],
    tasks=[investment_analysis],
    process=Process.sequential,
)
result = crew.kickoff({'query': 'Should I buy or sell this stock?', 'file_path': 'data/sample.pdf'})
print(result)

# from crewai import Crew, Process, Task
# from agents import financial_analyst, verifier, investment_advisor, risk_assessor
# from task import (
#     analyze_financial_document,
#     investment_analysis,
#     risk_assessment,
#     verification,
# )
# from tools import read_financial_document, InvestmentTool, RiskTool, search_tool

# agents = [
#     ("financial_analyst", financial_analyst),
#     ("verifier", verifier),
#     ("investment_advisor", investment_advisor),
#     ("risk_assessor", risk_assessor),
# ]

# tasks = [
#     ("analyze_financial_document", analyze_financial_document),
#     ("investment_analysis", investment_analysis),
#     ("risk_assessment", risk_assessment),
#     ("verification", verification),
# ]

# tools = [
#     ("read_financial_document", read_financial_document),
#     ("InvestmentTool.analyze_investment_tool", InvestmentTool.analyze_investment_tool),
#     ("RiskTool.create_risk_assessment_tool", RiskTool.create_risk_assessment_tool),
#     ("search_tool", search_tool),
# ]

# for agent_name, agent in agents:
#     for task_name, task in tasks:
#         for tool_name, tool in tools:
#             print(f"\n=== Running: Agent={agent_name}, Task={task_name}, Tool={tool_name} ===")
#             try:
#                 # Create a new Task instance for each combination
#                 dynamic_task = Task(
#                     description=task.description,
#                     expected_output=task.expected_output,
#                     agent=agent,
#                     tools=[tool],
#                     async_execution=False,
#                 )
#                 crew = Crew(
#                     agents=[agent],
#                     tasks=[dynamic_task],
#                     process=Process.sequential,
#                 )
#                 result = crew.kickoff({'query': f'Demo query for {task_name}', 'file_path': 'data/sample.pdf'})
#                 print(result)
#             except Exception as e:
#                 print(f"Error running combination: {e}")