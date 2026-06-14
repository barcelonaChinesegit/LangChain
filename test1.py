from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence

# 1.定义OpenAi模型
# 默认从系统环境变量种读取 OPENAI_API_KEY
model = ChatOpenAI(
    model="gpt-4o-mini",
    # temperature=2,
    # max_tokens=10,
    base_url="https://api.zhizengzeng.com/v1",
    api_key="sk-zk28745521e04a5062a1f90db5e7f3aa2da6697cbbd2a5d8"
)
# model = ChatOpenAI(model="gpt-4o-mini",api_key="xxx") #手动填API Key

# 2.定义消息
# 用户信息 HumanMessage
# 系统提示信息 SystemMessage 通常作为第一条消息传入
messages = [
    SystemMessage(content="请补全一段故事，100个字以内："),
    HumanMessage(content="一只猫正在__？")
]

# 3.调用大模型
# result = model.invoke(messages)
# print(result)

# 4.定义输出解析器
parser = StrOutputParser()
# print(parser.invoke(result))

# 5.定义链
# 法一(推荐):
chain = model | parser
# 法二:
# chain = RunnableSequence(first=model,last= parser)
# 法三：
# chain = model.pipe(parser)
# 执行链
print(chain.invoke(messages))