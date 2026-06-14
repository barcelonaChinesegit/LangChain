from typing import Optional
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from sympy import true
from typing_extensions import Annotated, TypedDict

# 1.Pydantic
model = init_chat_model(model="gpt-4o-mini")

# Pydantic对象
class Joke(BaseModel):
    """给用户讲一个笑话"""
    setup:str = Field(description="这个笑话的开头")
    punchline:str = Field(description="这个笑话的妙语")
    rating:Optional[int] = Field(default=None,description="从1-10分，给这个笑话评分")

class Response(BaseModel):
    """用以对话的方式回应。"""
    content:str = Field(description="用于对用户查询的会话响应")

class FinalResponse(BaseModel):
    """最终回复，选择合适的输出结构"""
    final_output:Joke|Response = Field(description="最终的回复")
    # final_output:Union[Joke, Response] = Field(description="最终的回复") 3.9以下版本用这个写法，且from typing import Union

model_with_structured = model.with_structured_output(FinalResponse)
print(model_with_structured.invoke("分别讲一个关于唱歌和跳舞的笑话"))
print(model_with_structured.invoke("你是谁？"))

