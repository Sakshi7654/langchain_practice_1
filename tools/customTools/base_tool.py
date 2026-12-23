from typing import Type
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(..., description="The first number to multiply")
    b: int = Field(..., description="The second number to multiply")

class MultiplyTool(BaseTool):
    name: str = "multiply"
    description: str = "Multiply two numbers"
    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self, a: int, b: int) -> int:
        return a * b

multiply_tool = MultiplyTool()

result = multiply_tool.invoke({"a": 3, "b": 4})   #The method must be named _run, but you call the tool with invoke
print(result)              # 12
print(multiply_tool.name)  # multiply
print(multiply_tool.args)

# async version of tool can aslo be made like async def _run(...)