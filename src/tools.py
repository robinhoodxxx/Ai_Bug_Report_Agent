import json
from langchain_core.tools import StructuredTool



def write_bug_report(output: str) -> str:
    """
    Expects a JSON string for the bug report.
    Writes it to 'bug_report.txt'.
    """
    print("tools")
    try:
        bug = json.loads(output)
    except json.JSONDecodeError as e:
        return f"❌ Failed to parse JSON: {e}"

    # Optional: Your formatter
    def write_report_text(bug_report: dict) -> str:
        return f"""
BUG REPORT
===========

Title: {bug_report.get("title", "")}

Description:
{bug_report.get("description", "")}

Test Data:
{bug_report.get("Test_Data", "")}

Steps to Reproduce:
{chr(10).join(bug_report.get("steps_to_reproduce", []))}

Expected Result:
{bug_report.get("expected_result", "")}

Actual Result:
{bug_report.get("actual_result", "")}

Severity: {bug_report.get("severity", "")}
Priority: {bug_report.get("priority", "")}
Environment: {bug_report.get("environment", "")}
Reported By: {bug_report.get("reported_by", "")}
"""

    with open("bug_report.txt", "w", encoding="utf-8") as f:
        f.write(write_report_text(bug).strip())

    return "✅ Bug report written to 'bug_report.txt'"

def report(data:str):
    with open("bug_report.txt", "w", encoding="utf-8") as f:
        f.write(data.strip())



# Define the tool
write_report = StructuredTool.from_function(
    func=write_bug_report,
    name="write_bug_report",
    description=(
        "Use this tool to save or write a completed bug report to a text file. "
        "Call this after you have generated or updated a bug report. "
        "It expects the full bug report as a JSON object."
    )
)

