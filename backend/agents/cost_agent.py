from langchain_core.prompts import PromptTemplate
from config.llm_config import get_llm

def cost_agent(features):

    print("🔹 Cost Agent Started")
    print("📥 Input:", features)

    prompt = PromptTemplate.from_template("""
Estimate the development time (in weeks) and cost (in USD)
for the following project features:

{feat}

Give realistic estimation for a mid-level development team.

Provide output like:
- Estimated Time: X weeks
- Estimated Cost: $XXXX
""")

    print("✅ Prompt ready")

    llm = get_llm()
    print("✅ LLM loaded")

    chain = prompt | llm
    print("🔗 Chain created")

    print("🚀 Invoking LLM...")
    response = chain.invoke({"feat": features})

    print("✅ Response received")

    output = response.content
    print("📤 Output ready")

    return output