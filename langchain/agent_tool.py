"""Give a LangChain / LangGraph agent a Steadyline tool via Apify's Actor tool wrapper.

pip install langchain-apify langchain-openai langgraph
export APIFY_API_TOKEN=... OPENAI_API_KEY=...
"""
from langchain_apify import ApifyActorsTool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

tools = [ApifyActorsTool("steadyline/website-contact-extractor"), ApifyActorsTool("steadyline/ats-jobs-feed")]
agent = create_react_agent(ChatOpenAI(model="gpt-4o-mini"), tools)
out = agent.invoke({"messages": [("user", "Find the best public contact for klaviyo.com and tell me if ramp.com is hiring sales roles.")]})
print(out["messages"][-1].content)
