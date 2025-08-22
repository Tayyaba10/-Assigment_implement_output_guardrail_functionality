from agents import Agent
from my_config.config import MODEL
from dataclass.data_type import MyDataType

guardrail_agent = Agent(
    name="Guardrail Agent",
    instructions="Check queries for hotel sannata and hotel virana, and determine if they are political or not.",
    model=MODEL,
    output_type=MyDataType
)
