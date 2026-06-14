from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence

# 1.定义OpenAi模型
model = ChatOpenAI(model="gpt-4o-mini")

# 2.定义消息
messages = [
    SystemMessage(content="请帮我进行翻译,由英文翻译成中文!"),
    HumanMessage(content="my name is xiaoming!")
]

# 3.定义输出解析器
parser = StrOutputParser()
# print(parser.invoke(result))

# 4.定义链
chain = model | parser
print(chain.invoke(messages))
