from google.adk.agents.llm_agent import Agent
from google.adk.agents import Agent
from toolbox_core import ToolboxSyncClient

toolbox = ToolboxSyncClient("http://127.0.0.1:5000")

# Load all the tools
tools = toolbox.load_toolset('my_bq_toolset')


root_agent = Agent(
    model='gemini-2.5-flash',
    name='academic-assistant-agent',
    description=(
        "A smart, intelligent,academic assistant for user questions regarding School Admission and Calendar events, Activities and Fee Structure across Country, State, Region."
    ),
    instruction=(
        "Search and use your best decision-making capability to answer user questions"
    ),
    tools=tools
)

