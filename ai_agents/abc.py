import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate

from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_classic import hub # predefined prompts are there

load_dotenv()

# ai agent ke liye tools and llm
search_tool=DuckDuckGoSearchRun()
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")


# react-> reasoning + action, react is one of the design pattern
# prompt=hub.pull("hwchase17/react")   depreceated now # reactagent prompt ...  hwchse is creator
# 1 
from langsmith import Client
prompt=Client().pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)



#2
# prompt = PromptTemplate.from_template("""Answer the following questions as best you can. You have access to the following tools:

# {tools}

# Use the following format:

# Question: the input question you must answer
# Thought: you should always think about what to do
# Action: the action to take, should be one of [{tool_names}]
# Action Input: the input to the action
# Observation: the result of the action
# ... (this Thought/Action/Action Input/Observation can repeat N times)
# Thought: I now know the final answer
# Final Answer: the final answer to the original input question

# Begin!

# Question: {input}
# Thought:{agent_scratchpad}""")



# creating agent, main guy deciding everything, thinking
agent = create_react_agent(
    llm=llm,
    tools=[search_tool],
    prompt=prompt
)


# wrap it with agentexecutor,    agent ki baat maanke sare kaam karta hai, like hitting api endpt
agent_executor= AgentExecutor(
    agent=agent,
    tools=[search_tool],
    verbose=True # so agent sochega hame dikhega
)

response = agent_executor.invoke({"input":"3 ways to reach bengaluru from delhi"})
print(response)



