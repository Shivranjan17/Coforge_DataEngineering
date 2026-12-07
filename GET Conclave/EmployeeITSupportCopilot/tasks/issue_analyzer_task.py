from crewai import Task

from agents.issue_analyzer_agent import issue_analyzer_agent


def create_issue_analyzer_task(user_issue):

    return Task(
        description=f"""
        The following issue has been reported by an employee:

        {user_issue}

        Analyze the issue carefully.

        Provide:

        1. Issue Category
        2. Possible Root Cause
        3. Severity Level (Low, Medium, High, Critical)
        4. Business Impact
        5. Incident Summary

        Think like a real enterprise IT support analyst.

        Do not make unsupported assumptions.
        Base conclusions on information provided.
        """,

        expected_output="""
        A structured issue analysis report containing:

        - Issue Category
        - Root Cause
        - Severity
        - Business Impact
        - Summary
        """,

        agent=issue_analyzer_agent
    )