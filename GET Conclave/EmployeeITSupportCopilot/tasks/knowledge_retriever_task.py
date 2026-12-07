from crewai import Task

from agents.knowledge_retriever_agent import (
    knowledge_retriever_agent
)


def create_knowledge_retriever_task(
        analyze_task):

    return Task(
        description="""
        Review the incident analysis.

        Identify related support procedures,
        solutions and troubleshooting guides.

        Provide useful knowledge that can
        help resolve the issue.
        """,

        expected_output="""
        Knowledge base references and solutions.
        """,

        context=[analyze_task],

        agent=knowledge_retriever_agent
    )