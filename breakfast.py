import os
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-6-luna",
    api_key=os.environ.get("OPENAI_API_KEY"),
)

messages = [
    HumanMessage(
        content=(
            "healthy breakfast ideas. "
            "Give 5 healthy breakfast ideas. "
            "If the ask is vague, keep the list vague. "
            "Return only a numbered list with each breakfast idea on its own line."
        )
    )
]

message_obj: AIMessage = llm.invoke(messages)

content = message_obj.content
text = (
    content
    if isinstance(content, str)
    else "".join(
        block.get("text", "") if isinstance(block, dict) else str(block)
        for block in content
    )
)

for line in (line.strip() for line in text.splitlines() if line.strip()):
    print(line)