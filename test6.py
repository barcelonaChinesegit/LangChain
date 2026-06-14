from typing import Tuple, List

from pydantic import BaseModel,Field
from langchain_core.tools import StructuredTool

# class AddInput(BaseModel):
#     """两数相加"""
#     a:int = Field(...,description="第一个整数")
#     b:int = Field(...,description="第二个整数")
#
# def add(a: int,b:int) ->int:
#     return a+b
#
# add_tool = StructuredTool.from_function(
#     func=add,
#     name="add_mothed",     # 工具名称
#     description="两数相加", # 工具描述
#     args_schema=AddInput   # 工具参数
# )
# print(add_tool.invoke({"a": 1, "b": 2}))
# print(add_tool.name)
# print(add_tool.description)
# print(add_tool.args)

# class AddInput(BaseModel):
#     """两数相加"""
#     a:int = Field(...,description="第一个整数")
#     b:int = Field(...,description="第二个整数")
#
# def add(a: int,b:int) ->Tuple[str,List[int]]:
#     nums = [a,b]
#     content = f"{nums}两数相加的结果是{a+b}"
#     return content,nums
#
# add_tool = StructuredTool.from_function(
#     func=add,
#     name="add_mothed",     # 工具名称
#     description="两数相加", # 工具描述
#     args_schema=AddInput   # 工具参数
# )
# print(add_tool.invoke({"a": 1, "b": 2}))
# print(add_tool.name)
# print(add_tool.description)
# print(add_tool.args)


class AddInput(BaseModel):
    """两数相加"""
    a:int = Field(...,description="第一个整数")
    b:int = Field(...,description="第二个整数")

def add(a: int,b:int) ->tuple[str,list[int]]: #Tuple[str, List[int]] 和 tuple[str, list[int]] 没有区别，右边是新版本写法
    nums = [a,b]
    content = f"{nums}两数相加的结果是{a+b}"
    return content,nums

add_tool = StructuredTool.from_function(
    func=add,
    name="add_mothed",     # 工具名称
    description="两数相加", # 工具描述
    args_schema=AddInput,   # 工具参数
    response_format = "content_and_artifact"
)

# print(add_tool.invoke({"a": 1, "b": 2}))
# print(add_tool.name)
# print(add_tool.description)
# print(add_tool.args)

# 模拟大模型调用姿势
print(add_tool.invoke(
    {
        "name": "add_mothed",
        "args": {"a": 1, "b": 2},
        "type": "tool_call",  # 必填
        "id": "111",  # 必填,随便写，用来将工具调用请求和结果关联起来。
    }
))