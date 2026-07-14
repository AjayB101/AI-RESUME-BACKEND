import os
import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from typing import Any

from prompts import resume_tailor_prompt
from schemas import TailoredResumeResponse

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    max_tokens=8902,
    api_key=os.getenv("GROQ_API_KEY"),
)

structured_llm = llm.with_structured_output(TailoredResumeResponse)


async def tailor_resume(jd: str, resume_json: dict) -> Any:
    """Run the resume tailoring chain in a thread to avoid blocking the event loop.

    Returns the structured LLM response object (likely a Pydantic model).
    """
    chain = resume_tailor_prompt | structured_llm

    def _invoke():
        return chain.invoke({
            "jd": jd,
            "resume_json": resume_json,
        })

    result = await asyncio.to_thread(_invoke)
    return result
