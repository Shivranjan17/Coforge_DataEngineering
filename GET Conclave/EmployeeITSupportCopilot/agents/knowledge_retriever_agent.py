from crewai import Agent
from config.settings import llm

knowledge_retriever_agent = Agent(
    role="Knowledge Retrieval Specialist",

    goal="""
    Retrieve relevant troubleshooting procedures,
    support articles and known solutions.
    """,

    backstory="""
    You know enterprise IT knowledge bases,
    standard operating procedures and historical
    support resolutions.

    Your job is to find the most useful information
    that can help solve the reported issue.
    """,

    llm=llm,

    verbose=True,

    allow_delegation=False
)