import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from prompts import resume_tailor_prompt
from schemas import TailoredResumeResponse

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
)

structured_llm = llm.with_structured_output(TailoredResumeResponse)

def tailor_resume(jd: str, resume_json: dict):
    chain = resume_tailor_prompt | structured_llm
    result = chain.invoke({
        "jd": jd,
        "resume_json": resume_json
    })
    return result
