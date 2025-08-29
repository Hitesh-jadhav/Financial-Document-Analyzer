## Importing libraries and files
from crewai import Task
from agents import financial_analyst

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Analyze the user's query: {query} using the provided financial document. Extract key financial insights, trends, and provide actionable investment recommendations. Use internet search if needed for context.",

    expected_output="""- Bullet points summarizing key financial findings
- Actionable investment recommendations
- Market risk assessment
- At least 3 relevant financial website URLs for further reading
- Use clear, concise financial language""",

    agent=financial_analyst,
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Review the financial data and provide buy/sell/hold recommendations. Focus on relevant financial ratios and explain their implications for investment decisions. Address the user's query: {query}.",

    expected_output="""- List of investment advice with rationale
- At least 5 investment products or strategies
- Explanation of relevant financial ratios
- Include reputable financial websites for reference""",

    agent=financial_analyst,
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Perform a risk analysis based on the financial document. Identify potential risks, their impact, and suggest mitigation strategies. Address the user's query: {query}.",

    expected_output="""- List of identified risks
- Risk mitigation strategies
- Explanation of risk models used
- Reference to financial risk management resources""",

    agent=financial_analyst,
    async_execution=False,
)

verification = Task(
    description="Verify if the uploaded document is a financial document. Provide reasoning and highlight any financial terms found.",

    expected_output="- State if the document is financial or not\n- List of financial terms found (if any)\n- Reasoning for the decision",

    agent=financial_analyst,
    async_execution=False
)