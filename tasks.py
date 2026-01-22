from crewai import Task
from agents import financial_analyst, verifier, risk_assessor, investment_advisor   
from tools import FinancialDocumentTool,InvestmentTool,RiskTool,VerificationTool         

verification_task = Task(
    description=(
        "Review the file at given path {path} to determine whether it qualifies as a financial document. "
        "Check for indicators such as financial statements, accounting data, financial terminology, "
        "or business-related disclosures. "
        "If the document is financial in nature, briefly explain why it qualifies. "
        "If it is not, clearly state that it does not meet the criteria and explain the reason. "
        "Base your conclusion strictly on observable content without assumptions."
    ),
    expected_output=(
        "Provide a clear verification result including:\n"
        "- Confirmation of whether the document is financial or not\n"
        "- Justification based on observable financial indicators\n"
        "- Any limitations encountered during verification\n"
    ),
    agent=verifier,
    tools=[VerificationTool()],
    async_execution=False,
)

analyze_financial_document = Task(
    description=(
        "Analyze the financial document at path {path} in relation to the user's query: {query}. "
        "Carefully interpret financial statements, trends and disclosures found in the document. "
        "Base your analysis on verifiable information and established financial principles. "
        "Identify key performance indicators, strengths, weaknesses and notable trends. "
        "Clearly explain assumptions and highlight any data limitations. "
        "Avoid speculation or fabricated information."
    ),
    expected_output=(
        "Provide a structured financial analysis including:\n"
        "- Summary of the document and its purpose\n"
        "- Key financial metrics and trends\n"
        "- Explanation of financial performance\n"
        "- Insights relevant to the user's query\n"
        "- Assumptions and data limitations\n"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool()],
    async_execution=False,
)

investment_analysis = Task(
    description=(
        "Review the financial document at path {path} and provide high-level investment insights related to the user's query: {query}. "
        "Evaluate financial performance, growth indicators and long-term trends. "
        "Discuss opportunities and risks supported by documented financial data. "
        "Clearly separate factual observations from analytical interpretation. "

        "Do NOT provide personalized or guaranteed investment advice."
    ),
    expected_output=(
        "Deliver a balanced investment analysis including:\n"
        "- Investment-relevant financial indicators\n"
        "- Potential opportunities supported by data\n"
        "- Key risks and uncertainties\n"
        "- Informational (non-advisory) investment considerations\n"
    ),
    agent=investment_advisor,
    tools=[InvestmentTool()],
    async_execution=False,
)

risk_assessment = Task(
    description=(
        "Conduct a structured risk assessment based on the financial document at path {path} and the user's query: {query}. "
        "Identify financial, market, operationaland regulatory risks supported by document evidence. "
        "Explain how each risk may impact financial performance and business sustainability. "
        "Include uncertainty and mitigating factors where applicable."
    ),
    expected_output=(
        "Provide a risk assessment that includes:\n"
        "- Identified financial, market, operational and regulatory risks\n"
        "- Impact explanation for each risk\n"
        "- Severity level (low / medium / high)\n"
        "- Possible mitigating factors mentioned in the document\n"
    ),
    agent=risk_assessor,
    tools=[RiskTool()],
    async_execution=False,
)
