import os
from deepagents import create_deep_agent
from langchain_ollama import ChatOllama
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()

tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

def internet_search(query: str, max_results: int = 5):
    """Run a web search"""
    return tavily_client.search(query, max_results=max_results)

model = ChatOllama(model="qwen3", temperature=0.1)

agent = create_deep_agent(
    model=model,
    tools=[internet_search],
    system_prompt="Conduct research and write a polished report in spanish latam.",
)

result = agent.invoke({"messages": [{"role": "user", "content": "Qué es graphRAG en agentes de IA?"}]})
print(result)