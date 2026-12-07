from crewai import Task

from agents.escalation_manager_agent import (
    escalation_manager_agent
)


def create_escalation_manager_task(
        analyze_task,
        troubleshoot_task,
        ticket_task):

    return Task(
        description="""
        Determine whether the issue
        should be escalated.

        If escalation is required:

        - Select support team
        - Explain why
        - Provide escalation summary

        Otherwise state that
        the issue can be resolved
        through existing procedures.
        """,

        expected_output="""
        Escalation decision report.
        """,

        context=[
            analyze_task,
            troubleshoot_task,
            ticket_task
        ],

        agent=escalation_manager_agent
    )