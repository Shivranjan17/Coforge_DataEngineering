from crewai import Task

from agents.troubleshooting_agent import (
    troubleshooting_agent
)


def create_troubleshooting_task(
        analyze_task,
        retrieve_task):

    return Task(
        description="""
        Review the issue analysis and
        available knowledge.

        Generate troubleshooting steps.

        The instructions must be practical,
        sequential and easy to follow.
        """,

        expected_output="""
        Detailed troubleshooting guide.
        """,

        context=[
            analyze_task,
            retrieve_task
        ],

        agent=troubleshooting_agent
    )