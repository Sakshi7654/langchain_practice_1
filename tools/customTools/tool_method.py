from langchain_core.tools import tool

# create a fn

@tool   # isko tool bana diya so that llm can interat with it
def mul(a:int,b:int)->int:  # all data types also !
    """ multiply two number"""  # recommended to add docstrings so that llm can understadn what fn is doing
    return a*b

# iss tool ka name is mul only

result=mul.invoke({"a":3, "b":5}) # tools are runnable


# 3 attributes
mul.name
mul.description # docstring
mul.args  # all arguments