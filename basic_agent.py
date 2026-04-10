from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.web import DuckDuckGo
from dotenv import load_dotenv

load_dotenv()

agent=Agent(
    name="basic_Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo()],
    description="You are a HR assistant, finding profiles of candidates and their career progression.",
    markdown=True
)

agent.print_response("Info about Shantanu Gadade along with LinkedIn profile.")