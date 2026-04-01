from langchain_core.prompts import PromptTemplate
from config.llm_config import get_llm

def techstack_agent(requirements):

    print("🔹 Tech Stack Agent Started")
    print("📥 Input:", requirements)

    prompt = PromptTemplate.from_template("""
Suggest the best tech stack for the following project:

{req}

ONLY return in this format:

Frontend:
...

Backend:
...

Database:
...

APIs / Tools:
...

Deployment:
...

Keep it modern and industry-relevant.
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