# Financial Document Analyzer
The Financial Document Analyzer is a FastAPI-based application that uses CrewAI to analyze financial documents.  
The system process a sample document(pdf), extracts key financial insights and generates analysis using large language models integrated via Vertex AI (Gemini).

# System Architecture
The system consists of four specialized agents:

### Financial Analyst
- Performs detailed financial analysis
- Extracts key metrics, trends, and insights

### Document Verifier
- Verifies whether the uploaded file is a valid financial document

### Risk Assessor
- Identifies financial, market, and operational risks

### Investment Advisor
- Provides high-level, non-personalized investment insights

Each agent uses task-specific tools and operates sequentially via CrewAI.

# Tech Stack
- **Python 3.11.9**
- **FastAPI**
- **CrewAI**
- **LLM**
- **Google Gemini API**
- **python-dotenv**
- **Uvicorn**

# Setup Instructions

### 1️ Clone the Repository
```bash
git clone <repository-url>
cd financial-document-analyzer
```

### 2 Create Virtual Environment
```bash
python -m venv venv
``` 

### 3 Activate Virtual Environment
```bash
venv\Scripts\activate   
``` 

### 4 Install Dependencies
```bash
pip install -r requirements.txt
``` 
### 5 Configure Google Cloud Credentials

Create a Google Cloud account and enable the Gemini API for your project.  
From the Google Cloud Console, create a **Service Account** and download the credentials file in **JSON format**.

Place the downloaded JSON file inside the project directory.

---

### 6 Set Environment Variables

Create a `.env` file in the project root and add the following entries:

```env
GOOGLE_APPLICATION_CREDENTIALS=absolute/path/to/your/service-account-key.json
GEMINI_API_KEY=your_gemini_api_key_here
(make sure the path provided for GOOGLE_APPLICATION_CREDENTIALS is an absolute path, not a relative path, so that the application can correctly authenticate with Google Cloud services.)
``` 
**Note**-For security and privacy reasons, the API key used in this project has not been included in the repository.  
If access to the API key is required for evaluation or testing purposes, please contact me via email.
Screenshots demonstrating the application execution and output are made available in the `Screenshorts/`directory.
Additionally,the `output.md` file contains the generated analysis output.

### 7 Run the Application
``` bash
uvicorn main:app --reload
``` 
### 8 Access the Application
``` cpp
http://127.0.0.1:8000
``` 

# BUGS AND FIXES
### 1. Incorrect dependency file name
- **BUG**-Dependency file was named `requirement.txt`
- **FIX**-Renamed the file to `requirements.txt` to match pip conventions

### 2. Dependency version conflict during installation
- **BUG**-Dependencies failed to install due to version conflicts between packages
- **FIX**-Manually removed conflicting indirect dependencies and retained only direct dependencies, allowing pip to automatically resolve compatible versions

### 3. Incorrect LLM initialization in agent configuration
- **BUG**-In `agent.py`, the agent configuration used `llm=llm` where the LLM object was not initialized
- **FIX**-Initialized the LLM properly by configuring a model with a valid API key and passing the model instance to the agent

### 4.Missing verifier tool implementation
- **BUG**-`tool.py` was not fully CrewAI compatible becuase missing of verification tool.
- **FIX**-Implemented and added the verification tool in `tool.py` to enable use by the verifier agent for proper document verification.

### 5. Inefficient agent and task prompts
- **BUG**-The prompts in `agents.py` (goal and backstory) and `tasks.py` (description and expected output) were vague and inefficient, leading to unclear and low-quality responses
- **FIX**-Rewrote and refined the agent backstories, goals, task descriptions and expected outputs to be more specific, structured and aligned with the intended financial analysis workflow, resulting in clearer and more accurate outputs

### 6. Placeholder logic in tools
- **BUG**-The tools defined in `tools.py` contained only placeholder implementations with no real processing logic
- **FIX**-Implemented complete and functional logic for all tools, enabling proper document reading, validation, risk analysis, and investment insight generation

### 7. Incorrect agent and tool usage in tasks
- **BUG**-In `tasks.py`, all agents and tools were not imported, and the same `FinancialDocumentTool()` was incorrectly passed to every task
- **FIX**-Imported all required agents and tools explicitly and updated each task to use its respective agent and appropriate tool

### 8. Improper Agent configuration parameters
- **BUG**-The agent definitions included parameters such as `max_iter`, `max_rpm`, `memory`, and `allow_delegation` which caused runtime errors and unstable execution due to incompatibility with the installed CrewAI version and LLM configuration
- **FIX**-Removed `max_iter`, `max_rpm`, `memory`, and `allow_delegation` from agent initialization to align with supported Agent parameters and ensure stable agent creation and execution

### 9. Missing API key configuration
- **BUG**-Gemini API key was not provided to the application
- **FIX**-Added `GEMINI_API_KEY` to the `.env` file and loaded it at runtime

### 10. Improper Crew initialization
- **BUG**-Crew was instantiated inside request handlers, causing repeated initialization
- **FIX**-Moved Crew initialization to a dedicated module and imported it into `main.py`

### 11. Incorrect task-agent mapping
- **BUG**-Tasks were not correctly associated with their respective agents
- **FIX**-Explicitly mapped each task to its corresponding agent during Crew creation

### 12. Missing output persistence
- **BUG**-AI responses were returned but not stored
- **FIX**-Implemented logic to save analysis output as Markdown files in the `output/` directory

### 13. PDF file path error
- **BUG**-File loader failed due to incorrect or hardcoded PDF path
- **FIX**-Updated file loader logic to correctly resolve the document path at runtime

### 14. Missing environment variable handling
- **BUG**-Application failed when API keys were not hardcoded
- **FIX**-Added `.env` file support using `python-dotenv` to load environment variables securely

### 15. Improper FastAPI query handling
- **BUG**-Query parameters were not correctly defined in GET requests
- **FIX**-Updated endpoint definitions to properly accept and validate query parameters

# API Documentation
  
The project exposes a single API endpoint that is used to analyze a financial document using AI agents.  
The API is a **GET request** to analyze the data , that accepts an **optional query parameter**, which acts as input for the analysis.  
The request processes a **fixed financial PDF document** (no dynamic documentation is supported) and returns an **AI-generated analytical response** based on the provided query.

### Query Parameters

| Parameter | Type   | Required | Description |
|----------|--------|----------|-------------|
| query    | string | No       | User input or question used by the crew workflow for analysis |


### Response

- Processes the provided query using multiple AI agents
- Analyzes a predefined financial PDF document
- Returns a structured textual analysis generated by the CrewAI workflow


# Instructions Notes
This project implements an AI-powered financial document analysis system using a **GET-based API**.  
The API performs analysis on a **fixed PDF file** and does **not support dynamic file uploads**.

### API Method Change
Initially, the API was designed using a POST request.  
It was later changed to a **GET request** for simplicity, as the system only fetches and analyzes data from a predefined document.  
The GET request accepts an **optional query parameter**, which guides the analysis workflow.

### Input Handling
- The input document is a **fixed financial PDF file**
- No dynamic file upload is supported
- The optional query parameter is used as contextual input for analysis

### LLM Initialization
The system initializes a **Large Language Model (LLM)** using:
- **Model:** Gemini 2.5 Flash
- **Provider:** Google Cloud
- **Authentication:** API key generated via Google Cloud and loaded using environment variables
The LLM is shared across all agents to ensure consistent reasoning and analysis.

### Agent-Based Analysis Workflow
The analysis is performed using multiple specialized AI agents.  
Each agent has a specific responsibility such as document verification, financial analysis, investment interpretation and risk assessment.

### Tool Integration
The agents perform their tasks with the help of **four dedicated tools**, including:
- FinancialDocumentTool,
- InvestmentTool,
- RiskTool,
- VerificationTool  
Each agent uses only the tool relevant to its assigned task.

### Execution Flow
The entire workflow is executed **sequentially**, ensuring that:
1. The document is first verified
2. Financial data is analyzed
3. Investment insights are generated
4. Risks are assessed

### Output Generation
The final AI-generated analysis is saved in a dedicated file named **`output.md`**.  
This file contains the **structured and formatted output**, making it easy to review the complete analysis generated by the system.
The output from one agent is passed to the next agent in the sequence.

### Final Output
After all agents complete their tasks, the system returns a **consolidated AI-generated analysis** as the API response.

This design ensures controlled execution, clear responsibility separation and reliable financial analysis.


# Future Enhancements and Scope for Improvement

While the current implementation successfully analyzes a fixed financial document using a multi-agent CrewAI workflow, there are several enhancements that can significantly improve the system’s usability, scalability and analytical depth.

1. **User Interface (UI) Development**  
   A web-based user interface can be developed to make the application more accessible to non-technical users. This UI can allow users to submit queries, view structured analysis results and interact with the system without directly calling the API.

2. **Support for Dynamic PDF Uploads**  
   Currently, the system processes a fixed financial document. Future versions can extend this functionality to allow users to upload their own financial PDFs through the UI or API, enabling analysis of multiple documents on demand.

3. **Interactive Chat-Based Analysis**  
   A conversational interface can be introduced where users can ask follow-up questions after the initial analysis. This would enable deeper exploration of specific financial metrics, risks or investment insights derived from the document.

4. **Web Search and External Data Integration**  
   Integrating a web search tool would allow the system to fetch real-time market data, industry trends, and external references. This would enhance the accuracy and relevance of the analysis by combining document-based insights with up-to-date external information.

5. **Agent Optimization and Cost Management**  
   Additional logic can be implemented to optimize agent execution and reduce redundant LLM calls. This would help manage API usage, improve performance, and minimize operational costs, especially when scaling the system.

6. **Enhanced Output Formatting and Reports**  
   The analysis output can be expanded to support multiple formats such as structured reports, downloadable PDFs, or dashboards, making the insights easier to consume and share.

These improvements would transform the project from a backend-focused analytical system into a fully interactive, scalable, and production-ready financial analysis platform.

