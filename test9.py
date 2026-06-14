from typing import Optional
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from sympy import true
from typing_extensions import Annotated, TypedDict

# 1.Pydantic
# model = init_chat_model(model="gpt-4o-mini")
#
# # Pydantic对象
# class Joke(BaseModel):
#     """给用户讲一个笑话"""
#     setup:str = Field(description="这个笑话的开头")
#     punchline:str = Field(description="这个笑话的妙语")
#     rating:Optional[int] = Field(default=None,description="从1-10分，给这个笑话评分")
#
# class Data(BaseModel):
#     """获取关于笑话的暑假列表"""
#     jokes:list[Joke]
#
# model_with_structured = model.with_structured_output(Data)
# print(model_with_structured.invoke("分别讲一个关于唱歌和跳舞的笑话"))

# 2.TypedDict
# model = init_chat_model(model="gpt-4o-mini")
#
# class Joke(TypedDict):
#     """给用户讲一个笑话"""
#     setup:Annotated[str,...,"这个笑话的开头"]
#     punchline:Annotated[str,...,"这个笑话的妙语"]
#     rating:Annotated[Optional[int],...,"从1-10分，给这个笑话评分"]
#
# model_with_structured = model.with_structured_output(Joke,include_raw=true)
# print(model_with_structured.invoke("讲一个关于唱歌和跳舞的笑话"))

# 3.JSON Schema
model = init_chat_model(model="gpt-4o-mini")
json_schema = {
    "title": "joke",
    "description": "给用户讲一个笑话。",
    "type": "object",
    "properties": {
        "setup": {
            "type": "string",
            "description": "这个笑话的开头",
        },
        "punchline": {
            "type": "string",
            "description": "这个笑话的妙语",
        },
        "rating": {
            "type": "integer",
            "description": "从1到10分，给这个笑话评分",
            "default": None,
        },
    },
    "required": ["setup", "punchline"],
}
model_with_structured = model.with_structured_output(json_schema)
print(model_with_structured.invoke("讲一个关于跳舞的笑话"))
