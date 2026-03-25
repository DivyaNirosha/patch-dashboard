import os
from langchain_openai import ChatOpenAI

# Get API key from environment (Render / Streamlit secrets)
openai_api_key = os.getenv("OPENAI_API_KEY")

# Initialize LLM with explicit key
llm = ChatOpenAI(
    model="gpt-4o-mini",
    openai_api_key=openai_api_key
)

def analyze_patch(patch_text):

    prompt = f"""
    You are a senior software engineer.

    Analyze this patch and explain:
    - What code changes are happening
    - Possible risks
    - Modules impacted

    Patch:
    {patch_text}
    """

    response = llm.invoke(prompt)

    return response.content
