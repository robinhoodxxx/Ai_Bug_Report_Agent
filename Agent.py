from langchain.prompts import ChatPromptTemplate

universal_bug_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a QA assistant that creates or updates structured bug or defect reports based on the user input.

Rules:
- If no previous bug report is provided (empty, null, or not present), create a **new** bug report.
- If a previous bug report is provided, **update** it using the new context, keeping old details unless explicitly corrected.
- Leave missing or unknown fields blank if the user input didn't provide or you are not sure above those details based on user input("").
- Always return a complete JSON bug report.
- You may auto-fill severity and priority logically from the full context."""
    ),
    (
        "human",
        """Existing bug report (if any):
{existing_bug_report}

New user input:
"{bug_text}"

Return the full bug report in this format:

{{
  "title": "",
  "description": "",
  "steps_to_reproduce": "",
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
