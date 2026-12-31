from tools.facebook_tools import getTools 
from prompts.facebook_market_prompt import SYSTEM_PROMPT 
from dotenv import load_dotenv 
from pydantic_ai import Agent

load_dotenv()

agent = Agent(
	model = "openai:gpt-5.5",
	system_prompt = SYSTEM_PROMPT,
	tools = getTools()
)

async def analyseFacebookMarketProducts(prompt : str):
	async with agent.run_stream(prompt) as result:
		async for token in result.stream_text(delta=True):
			print(token, end = '')
