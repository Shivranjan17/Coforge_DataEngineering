from crewai import Crew

from agents.issue_analyzer_agent import (
    issue_analyzer_agent
)

from agents.knowledge_retriever_agent import (
    knowledge_retriever_agent
)

from agents.troubleshooting_agent import (
    troubleshooting_agent
)

from agents.ticket_manager_agent import (
    ticket_manager_agent
)

from agents.escalation_manager_agent import (
    escalation_manager_agent
)

from tasks.issue_analyzer_task import (
    create_issue_analyzer_task
)

from tasks.knowledge_retriever_task import (
    create_knowledge_retriever_task
)

from tasks.troubleshooting_task import (
    create_troubleshooting_task
)

from tasks.ticket_manager_task import (
    create_ticket_manager_task
)

from tasks.escalation_manager_task import (
    create_escalation_manager_task
)


def main():

    print("\n" + "=" * 70)
    print("         EMPLOYEE IT SUPPORT COPILOT")
    print("=" * 70)

    issue = input(
        "\nDescribe your IT issue:\n\n"
    )

    print("\n" + "=" * 70)

    if (
        "INC" in issue.upper()
        or "TICKET" in issue.upper()
        or "SR-" in issue.upper()
    ):
        print("Existing Incident Detected")
    else:
        print("New Incident Detected")

    print("=" * 70)

    
    analyze_task = create_issue_analyzer_task(
        issue
    )

    
    retrieve_task = create_knowledge_retriever_task(
        analyze_task
    )

    
    troubleshoot_task = create_troubleshooting_task(
        analyze_task,
        retrieve_task
    )

   
    ticket_task = create_ticket_manager_task(
        analyze_task,
        troubleshoot_task
    )

    
    escalation_task = create_escalation_manager_task(
        analyze_task,
        troubleshoot_task,
        ticket_task
    )

    crew = Crew(
        agents=[
            issue_analyzer_agent,
            knowledge_retriever_agent,
            troubleshooting_agent,
            ticket_manager_agent,
            escalation_manager_agent
        ],

        tasks=[
            analyze_task,
            retrieve_task,
            troubleshoot_task,
            ticket_task,
            escalation_task
        ],

        verbose=True
    )

    print("\n")
    print("=" * 70)
    print("STARTING IT SUPPORT WORKFLOW")
    print("=" * 70)

    result = crew.kickoff()

    print("\n")
    print("=" * 70)
    print("FINAL OUTPUT")
    print("=" * 70)

    print(result)

    print("\n")
    print("=" * 70)
    print("WORKFLOW COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()