# get conversion rate first then multiply it by input ->2tools

import os
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import json

load_dotenv()

# tool 1, calls the API
@tool
def get_conversion_rate(base_currency: str, target_currency: str) -> float:
    """Get the current exchange rate between two currency codes, such as USD and INR."""
    key = os.getenv("EXCHANGE_API_KEY")
    url = f"https://v6.exchangerate-api.com/v6/{key}/latest/{base_currency}"
    data = requests.get(url, timeout=10).json()  # without time limit, it can go indefinitely

    if data.get("result") != "success":
        raise ValueError(f"API error: {data.get('error-type')}")
    return data["conversion_rate"][target_currency]

# tool 2, maths
@tool
def convert(amount: float, rate: Annotated[float, InjectedToolArg]) -> float:   # jab llm iss tool ko call karega to iss rate ko set krke nhi dega
    """Convert an amount using an exchange rate."""
    return round(amount * rate, 2)

tools = [get_conversion_rate, convert]

llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
llm_with_tools = llm.bind_tools(tools)

messages = [HumanMessage("What is the USD to INR rate, and convert 50 USD to INR?")]

ai_msg = llm_with_tools.invoke(messages)
messages.append(ai_msg)
# problem is dono content of msg, one getting the rate and then conversion is not tking place sequentially, but is going parallely, so conversion rate me kuchh bhi lake de dega vo

# so injected tool argument 



for tool_call in ai_msg.tool_calls:
    # execute 1st tool and get the value of conversion of rate
    # then execute the second tool
    if(tool_call['name']=='get_conversion_rate'):
        tool_msg1 = get_conversion_rate.invoke(tool_call)
         # now fetch this rate but it is json, not dictionary so..
        cr = json.loads(tool_msg1.content)['conversion_rate']
        messages.append(tool_msg1)
    if(tool_call['name']=='convert'):
        # current argument
        tool_call['args']['conversion_rate']=cr
        tool_msg2=convert.invoke(tool_call)
        messages.append(tool_msg2)

print(messages[-1].text)  # last me 2 tool msgs

print(llm_with_tools.invoke(messages).content)