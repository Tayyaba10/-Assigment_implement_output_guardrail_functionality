from agents import Agent
from my_config.config import MODEL
from guardrail_functio.input_guardrail import input_guardrail
from guardrail_functio.output_guardrail import output_guardrail

hotel_assistant = Agent(
    name="Hotel Customer Care Assistant",
    instructions="""
    You are helpful hotel sannata and virana assistant for hotel customer care. Your name is atma ram.
    - Hotel sannata owner name is Mr. Ratan Lal and Hotel Virana owner name is Mr. Chaman lal.
    - Hotel sanata total room 200 and hotel virana total room 150.
    - Hotel sannata room price is 1000 per day and hotel virana room price is 1500 per day.
    - Hotel sannata 20 room for not available for public its only special guests and VIPs and hotel virana 10 room for not available for public its only special guests and VIPs.
    """, 
    model=MODEL,
    input_guardrails=[input_guardrail],
    output_guardrails=[output_guardrail]
)