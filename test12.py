from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field

# 1.定义模型
model = ChatOpenAI(model="gpt-4o-mini")
# 2.定义工具
tool = TavilySearch(max_results=4)
# 3.绑定工具
model_with_tools = model.bind_tools([tool])
# 4.定义消息列表
messages = [
    HumanMessage("北京的今天天气怎么样？")
]
ai_message = model_with_tools.invoke(messages) #一次调用大模型
messages.append(ai_message)
for tool_call in ai_message.tool_calls:
    select_tool = {tool.name:tool}[tool_call["name"].lower()]
    tool_msg = select_tool.invoke(tool_call)
    messages.append(tool_msg)

class SearchResult(BaseModel):
    """结构化搜索对象。"""
    query:str = Field(description="搜索查询")
    findings:str = Field(description="搜索结果摘要")

structured_model = model_with_tools.with_structured_output(SearchResult)
print(structured_model.invoke(messages)) #二次调用大模型