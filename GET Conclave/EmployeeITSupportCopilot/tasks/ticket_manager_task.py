from crewai import Task

from agents.ticket_manager_agent import (
    ticket_manager_agent
)


def create_ticket_manager_task(
        analyze_task,
        troubleshoot_task):

    return Task(
        description="""
        Review the incident analysis and
        troubleshooting recommendations.

        Determine whether:

        1. A new support ticket should be created

        OR

        2. An existing support ticket should be updated

        Decision Rules:

        - If the issue description contains a ticket
          number such as INC-1001, INC1001,
          SR-1001, Service Request, Existing Ticket,
          Previously Reported, Follow Up,
          treat it as an existing ticket.

        - Otherwise create a new ticket.

        Provide a professional incident record.

        Include:

        - Action Performed
          (Create Ticket or Update Ticket)

        - Ticket ID

        - Incident Title

        - Incident Category

        - Severity

        - Business Impact

        - Troubleshooting Performed

        - Current Status

        - Recommended Next Steps

        Ensure the ticket is written in a format
        suitable for enterprise service desk teams.
        """,

        expected_output="""
        A structured enterprise support ticket
        containing:

        - Create or Update Decision

        - Ticket ID

        - Incident Title

        - Incident Category

        - Severity

        - Business Impact

        - Troubleshooting Performed

        - Current Status

        - Recommended Next Steps
        """,

        context=[
            analyze_task,
            troubleshoot_task
        ],

        agent=ticket_manager_agent
    )