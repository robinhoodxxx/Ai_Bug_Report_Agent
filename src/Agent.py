import os

from dotenv import load_dotenv
from langchain.chains.qa_with_sources.stuff_prompt import template
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPEN_ROUTE_API_KEY")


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
- Ensure all details are accurate and relevant to the bug described by the user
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
  "steps_to_reproduce": [""],
  "expected_result": "",
  "actual_result": "",
  "severity": "",
  "priority": "",
  "environment": "",
  "reported_by": ""
}}

If no existing report is provided or it's empty, start a new report."""
    )
])
bug_text ="our cosmos application login failing even we provided correct username and password getting server error msg "


llm = ChatOpenAI(model="openai/gpt-4o",base_url="https://openrouter.ai/api/v1",
  api_key=api_key)
existing_bug_report = ""

for i in range(4):
  bug_text = input("Enter bug details: ")
  response = llm.invoke(
    universal_bug_prompt.format(bug_text=bug_text, existing_bug_report=existing_bug_report)
  )
  print(response.content)
  existing_bug_report = response.content
