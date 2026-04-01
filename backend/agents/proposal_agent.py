from langchain_core.prompts import PromptTemplate
from config.llm_config import get_llm

def proposal_agent(req, feat, tech, cost):

    print("🔹 Proposal Agent Started")

    prompt = PromptTemplate.from_template("""
    You are a requirement analysis expert.

    Analyze the project based on the following details:

    {input}

    IMPORTANT:
    - Adapt requirements based on domain
    - Consider target users and budget
    - Suggest realistic features

    Output:
    - Problem Statement
    - Target Users
    - Key Features
    - Constraints
    """)
    print("✅ Prompt ready")

    llm = get_llm()
    print("✅ LLM loaded")

    chain = prompt | llm
    print("🔗 Chain created")

    print("🚀 Invoking LLM...")
    response = chain.invoke({
        "r": req,
        "f": feat,
        "t": tech,
        "c": cost
    })

    print("✅ Response received")

    output = response.content
    print("📤 Proposal ready")

    return output