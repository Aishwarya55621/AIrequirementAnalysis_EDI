
# from langchain_core.prompts import PromptTemplate
# from config.llm_config import get_llm      old syntax that breaks
from langchain_core.prompts import PromptTemplate
from config.llm_config import get_llm

def feature_agent(requirements):

    print("🔹 Feature Agent Started")
    print("📥 Input:", requirements)

    prompt = PromptTemplate.from_template("""
    Based on the project requirements below, break it into:

    1. Frontend Tasks
    2. Backend Tasks
    3. Additional Modules (AI, APIs, etc.)

    Requirements:
    {req}

    Give clear bullet points.
    """)

    print("✅ Prompt ready")

    llm = get_llm()
    print("✅ LLM loaded")

    chain = prompt | llm
    print("🔗 Chain created")

    print("🚀 Invoking LLM...")
    response = chain.invoke({"req": requirements})

    print("✅ Response received")

    output = response.content
    print("📤 Output ready")

    return output