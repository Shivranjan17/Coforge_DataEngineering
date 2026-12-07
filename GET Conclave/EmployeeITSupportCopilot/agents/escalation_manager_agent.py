from crewai import Agent
from config.settings import llm

escalation_manager_agent = Agent(
    role="Escalation Manager",

    goal="""
    Route unresolved issues to the
    appropriate specialist team.
    """,

    backstory="""
    You are responsible for deciding whether
    an incident should be escalated.

    You identify the correct support team
    and provide escalation notes.
    """,

    llm=llm,

    verbose=True,

    allow_delegation=False
)