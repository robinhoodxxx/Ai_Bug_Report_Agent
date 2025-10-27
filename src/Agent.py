import os
from dotenv import load_dotenv
from typing_extensions import Literal
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import  PydanticOutputParser
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from src.tools import  write_report

load_dotenv()

class BugReport(BaseModel):
    title: str
    description: str
    Test_Data: str
    steps_to_reproduce: list[str]
    expected_result: str
    actual_result: str
    severity: Literal["Low", "Medium", "High", "Critical"]
    priority: Literal["Low", "Medium", "High", "Critical"]
    environment: Literal["SIT", "PAT", "UAT", "PROD"]
    reported_by: str

universal_bug_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a QA assistant that creates or updates structured bug or defect reports based on the user input.

Rules:
- If no previous bug report is provided (empty, null, or not present), create a **new** bug report.
- If a previous bug report is provided, **update** it using the new context, keeping old details unless explicitly corrected.
- Leave missing or unknown fields blank if the user input didn't provide or you are not sure above those details based on user input("").
- Always return a complete JSON bug report.
- You may auto-fill severity and priority logically from the full context.
- Steps to reproduce should be a list of concise steps derived from the user input or based on your understanding from user input
    Guidelines for "steps_to_reproduce":
        - Always number each step sequentially starting from 1.
        - Include the number directly in the text of each step.
        - Example:
            "steps_to_reproduce": [
                "1. Launch the application.",
                "2. Log in with valid credentials.",
                "3. Click on the profile tab."
            ]

- Ensure all details are accurate and relevant to the bug described by the user.
- Ensure you Invoke the all tools those are called in the agent Executor
."""
    ),
    (
        "human",
        """Existing bug report (if any):
{existing_bug_report} is might be in json format.

New user input:
"{bug_text}"

Return the full bug report in this format:

{{
  "title": "",
  "description": "",
  "Test_Data": "",
  "steps_to_reproduce": [""],
  "expected_result": "",
  "actual_result": "",
  "severity": "Low" | "Medium" | "High"| "Critical",
  "priority": "Low" | "Medium" | "High"| "Critical",
  "environment": "SIT" | "PAT" | "UAT"| "PROD",
  "reported_by": ""
}}

If no existing report is provided or it's empty, start a new report."""
    ),
    ("placeholder", "{agent_scratchpad}")

])
bug_text ="our cosmos application login failing even we provided correct username and password getting server error msg "


llm = ChatOpenAI(model="openai/gpt-4o",base_url="https://openrouter.ai/api/v1",
  api_key= os.getenv("OPEN_ROUTE_API_KEY")
)
existing_bug_report = ""

parser = PydanticOutputParser(pydantic_object=BugReport)
tools=[write_report]
agent = create_tool_calling_agent(
    llm=llm,
    prompt=universal_bug_prompt,
    tools=tools
)

raw_res = AgentExecutor(agent=agent, tools=tools, verbose=True)
response = raw_res.invoke(
    {
        "existing_bug_report": existing_bug_report,
        "bug_text": bug_text
    }
)

# print("Final Bug Report:", parser.parse(response.get('output')))