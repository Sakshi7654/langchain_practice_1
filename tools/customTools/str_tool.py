# strictly enforcing using pydantic model

from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(..., description="The first number to multiply")   #required=True → ...: ... is Pydantic's way of marking a field as required. required=True isn't a proper Field argument
    b: int = Field(..., description="The second number to multiply")

def multiply_func(a: int, b: int) -> int:
    return a * b

multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput
)

result = multiply_tool.invoke({"a": 3, "b": 4})
print(result)                    # 12
print(multiply_tool.name)        # multiply
print(multiply_tool.description) # Multiply two numbers
print(multiply_tool.args)