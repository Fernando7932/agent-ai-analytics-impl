from google.adk.agents import Agent
from google.adk.code_executors import UnsafeLocalCodeExecutor
from .prompt import return_instructions_analytics
from .tools import download_gcs_csv


analytics_agent = Agent(
    model='gemini-3.5-flash',
    name="analytics_agent",
    instruction=return_instructions_analytics(),
    code_executor=UnsafeLocalCodeExecutor(),
    tools=[download_gcs_csv],
)