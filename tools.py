import os
from dotenv import load_dotenv
load_dotenv()
from crewai.tools import BaseTool
from langchain_community.document_loaders import PyPDFLoader

class FinancialDocumentTool(BaseTool):
    name: str = "financial_document_reader"
    description: str = "Reads and extracts text from a financial PDF document"

    def _run(self, path: str = "data/sample.pdf") -> str:
        if not os.path.exists(path):
            return "Error: File not found."

        docs = PyPDFLoader(path).load()
        full_report = ""

        for doc in docs:
            content = doc.page_content
            content = " ".join(content.split())
            full_report += content + "\n"
        print("Full Report:", full_report)
        return full_report

class InvestmentTool(BaseTool):
    name: str = "investment_analyzer"
    description: str = (
        "Extracts high-level investment insights from financial document content, "
        "focusing on performance indicators, profitability, growth signals, and risks."
    )

    def _run(self, financial_document_data: str) -> str:
        if not financial_document_data:
            return "Investment Analysis Failed: Financial document data is missing."

        text = financial_document_data.lower()
        insights = []

        # Revenue & Performance
        if "revenue" in text or "sales" in text:
            insights.append(
                "Revenue-related information is present, allowing assessment of the company’s operating performance."
            )

        # Profitability
        if "profit" in text or "net income" in text or "earnings" in text:
            insights.append(
                "Profitability indicators detected, enabling evaluation of earnings strength and margin performance."
            )

        # Losses & Financial Stress
        if "loss" in text or "decline" in text:
            insights.append(
                "Loss or decline indicators identified, which may signal financial stress or operational challenges."
            )

        # Growth & Expansion
        if "growth" in text or "expansion" in text or "increase" in text:
            insights.append(
                "Growth-related indicators found, suggesting potential expansion, scaling efforts, or improving performance."
            )

        # Risk & Uncertainty
        if "risk" in text or "uncertainty" in text or "volatility" in text:
            insights.append(
                "Risk-related terminology detected, highlighting areas that may require careful investment consideration."
            )

        if not insights:
            insights.append(
                "No strong investment-specific indicators were detected. "
                "The document may lack sufficient financial detail for meaningful investment evaluation."
            )

        return (
            "Investment Analysis Summary:\n"
            + "\n".join(f"- {item}" for item in insights)
        )



class RiskTool(BaseTool):
    name: str = "risk_assessor"
    description: str = (
        "Identifies and summarizes key financial, operational, market, and regulatory risks "
        "present in a financial document."
    )

    def _run(self, financial_document_data: str) -> str:
        if not financial_document_data:
            return "Risk Assessment Failed: Financial document data is missing."

        text = financial_document_data.lower()
        risks = []

        # Financial & Leverage Risk
        if "debt" in text or "liabilities" in text or "leverage" in text:
            risks.append(
                "Leverage risk detected due to references to debt or liabilities, which may impact financial stability."
            )

        # Profitability & Loss Risk
        if "loss" in text or "decline" in text or "negative" in text:
            risks.append(
                "Profitability risk identified, indicating potential operational or financial performance challenges."
            )

        # Market & Volatility Risk
        if "volatility" in text or "uncertainty" in text or "market conditions" in text:
            risks.append(
                "Market risk highlighted through mentions of volatility or uncertain economic conditions."
            )

        # Regulatory & Compliance Risk
        if "regulatory" in text or "compliance" in text or "legal" in text:
            risks.append(
                "Regulatory or compliance risk identified, which may affect operations or financial outcomes."
            )

        # Liquidity & Cash Flow Risk
        if "liquidity" in text or "cash flow" in text:
            risks.append(
                "Liquidity risk indicators found, suggesting potential challenges in meeting short-term obligations."
            )

        if not risks:
            risks.append(
                "No significant explicit risk indicators were identified. "
                "However, absence of risk mentions does not imply risk-free operations."
            )

        return (
            "Risk Assessment Summary:\n"
            + "\n".join(f"- {risk}" for risk in risks)
        )


class VerificationTool(BaseTool):
    name: str = "document_verifier"
    description: str = "Verifies if a document is a financial document"

    def _run(self, path: str = "data/sample.pdf") -> str:
        if not os.path.exists(path):
            return "Verification Failed: File does not exist."

        if not path.lower().endswith(".pdf"):
            return "Verification Failed: File is not a PDF."

        try:
            docs = PyPDFLoader(path).load()
        except Exception:
            return "Verification Failed: Unable to read PDF content."

        combined_text = " ".join(doc.page_content.lower() for doc in docs)

        financial_keywords = [
            "balance sheet",
            "income statement",
            "cash flow",
            "revenue",
            "profit",
            "loss",
            "assets",
            "liabilities",
            "equity",
            "financial"
        ]

        matched = [k for k in financial_keywords if k in combined_text]

        if matched:
            return (
                "Verification Successful:\n"
                f"Financial terminology detected: {', '.join(matched)}"
            )

        return (
            "Verification Inconclusive:\n"
            "Document is readable but lacks strong financial indicators."
        )
