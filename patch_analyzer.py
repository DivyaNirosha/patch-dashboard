from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
print(os.getenv("OPENAI_API_KEY"))

llm = ChatOpenAI(model="gpt-4o-mini")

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