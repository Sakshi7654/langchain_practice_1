from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# tool creating
@tool   # isko tool bana diya so that llm can interat with it
def mul(a:int,b:int)->int:  # all data types also !
    """ multiply two number"""  # recommended to add docstrings so that llm can understadn what fn is doing
    return a*b


# tool binnding
llm_with_tool=llm.bind_tools([mul])

#tool calling 
llm_with_tool.invoke('hi') #normal

query=HumanMessage("can u multiply 44 with 47")
msgs=[query]

result=llm_with_tool.invoke(query)  # a tool call will be made
msgs.append(result)

  
xcv= result.tool_calls[0]  # will print the schema
argu = result.tool_calls[0]['args']  # the arguments


# llm does not actually run the tool, it suggests the tool and the arguments, the actual process is taken by langchain or us
# llm se just advice


# tool execution
mul.invoke(argu)  # result ok

# if we send complete result.tool_call[0] in invoke
# then a tool message comes which can be sent to llm adn then llm will genrate its reply

tool_result = mul.invoke(xcv)  # a tool msg
msgs.append(tool_result)

# now msgs me complete msg history hai
# now llm ko bhejo ye, vo acha result generate krke dega
print(llm_with_tool.invoke(msgs))