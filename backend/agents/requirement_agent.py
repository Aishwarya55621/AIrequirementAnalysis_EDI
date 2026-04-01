from langchain_core.prompts import PromptTemplate
from config.llm_config import get_llm

def requirement_agent(user_input):

    print("🔹 Requirement Agent Started")
    print("📥 Input:", user_input)

    prompt = PromptTemplate.from_template("""
    You are a requirement analysis expert.

    Convert the following idea into structured software requirements.

    ONLY return the output in this exact format:

    Problem Statement:
    ...

    Target Users:
    ...

    Key Features:
    ...

    Constraints:
    ...

    DO NOT add extra explanation.

    Idea:
    {input}
    """)

    print("✅ Prompt ready")

    llm = get_llm()
    print("✅ LLM loaded")

    chain = prompt | llm
    print("🔗 Chain created")

    print("🚀 Invoking LLM...")
    response = chain.invoke({"input": user_input})

    print("✅ Response received")

    output = response.content
    print("📤 Output ready")

    return output
# def requirement_agent(x):
#     return "ok"