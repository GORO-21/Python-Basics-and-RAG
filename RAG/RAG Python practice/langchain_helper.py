import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

## Lib for agents coding 
from langchain_classic.agents import load_tools
from langchain_classic.agents import initialize_agent
from langchain_classic.agents import AgentType


# Load GROQ_API_KEY from the .env file next to this script
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True, encoding="utf-8-sig")
print("Key loaded:", bool(os.getenv("GROQ_API_KEY")))

chat_model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5,
)


def generate_pet_name(animal_type, pet_color):
    prompt = PromptTemplate.from_template(
        "I have a {animal_type} pet and I want a cool name for it. "
        "Suggest five cool names for my pet, considering that its colour is {pet_color}."
    )

    # Prompt -> model -> plain text
    name_chain = prompt | chat_model | StrOutputParser()

    return name_chain.invoke({"animal_type": animal_type, "pet_color": pet_color})



#### Agents 
# Before we can interact with the agents we need to import some lib which are wriiten in code above 

def langchain_agent():
    chat_model_1 = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.5,
)
    tools = load_tools(["wikipedia", "llm-math"], llm = chat_model_1) # Tools defining 

    agent = initialize_agent(
        tools,chat_model_1, agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose = True)

    result = agent.run(
        "What is average age of a dog? Multiply the age by 3"
    )

    print(result)


if __name__ == "__main__":
    langchain_agent()

    # print(generate_pet_name("Cat", "Black"))




