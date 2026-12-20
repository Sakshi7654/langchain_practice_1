from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name:str="dinesh"  # default name passed
    age: Optional[int]=None 
    email:EmailStr
    cgpa: float = Field(gt=0, lt=10, default=9, description='a decimal value represnting xya') # just like annotation
    pros: Optional[list[str]] = Field(default=None, description='lkfha')

# regular expressions can also be used...like for phone numbers

new_stu={'name':'rohan', 'email':'abc'}   # if we pass integer, then error
# this abc email will throw an error

# corecion
stu={'age':'32'} # if here we bychance pass string, then pydantic is smart enough to parse it

student=Student(**new_stu)
print(type(student))  # ->pydntic object


# type conversions also bcz pydantic se we cant do this 
stu_dict=dict(stu);
print(stu['age'])  # now can access values
stu_json=stu.model_dump_json() # convert to json


# evrrything is same