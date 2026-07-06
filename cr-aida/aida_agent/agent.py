from google.adk.agents.llm_agent import Agent
from aida_agent.subagents import analytics_agent

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    sub_agents=[analytics_agent]
)
