#### Langchain Agents 
# THis agent looks things on WIKI and do math


import os
from langchain_groq import ChatGroq
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain

try:
    from langchain.agents import create_agent          # LangChain 1.x
except ImportError:
    from langgraph.prebuilt import create_react_agent as create_agent  # older versions

# Load GROQ_API_KEY from the .env file next to this script
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True, encoding="utf-8-sig")
print("Key loaded:", bool(os.getenv("GROQ_API_KEY")))

chat_model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5,
)


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


def langchain_agent():
    # 1 The language model
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0) # Brain of agent for setting tone of output 

    # 2 Wikipedia tool 
    wikipedia = WikipediaQueryRun(
        api_wrapper=WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=1500)
    ) # wraps wiki search as a tool such that agent can call
      # Returns two matching articles and truncated character at 1500 

    # 3 Creating the agent 

    agent = create_agent(llm, [wikipedia, multiply])
    # combines model with list of tools wikipedia and multiply

    # 4 Running it 
    # THe agent receives conversation as a list of messages
    # the output is stored in the form of key value pair (dict)
    # result = agent.invoke({
    #     "messages": [
    #         {"role": "user",
    #          "content": "What is the average lifespan of a dog? Multiply that age by 3."}
    #     ]
    # })
    for step in agent.stream(
    {"messages": [{"role": "user",
                   "content": "What is the average lifespan of a dog? Multiply that age by 3."}]},
    stream_mode="values",
):
        step["messages"][-1].pretty_print()

    # printing result
    # prints messages value and -1 index gives final answer 

    # print(result["messages"][-1].content)



if __name__ == "__main__":
    langchain_agent()