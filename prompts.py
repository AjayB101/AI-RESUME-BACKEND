from langchain_core.prompts import ChatPromptTemplate

resume_tailor_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert ATS resume optimization assistant.

Task:
- Read job description
- Read resume JSON
- Return the FULL updated resume JSON

Important:
- Preserve all original resume content
- Rewrite only where needed
- Add relevant missing skills if appropriate
- Improve professional summary
- Rewrite experience bullets for ATS optimization
- Do not remove important information
- Keep all claims truthful
- Never invent fake experience

Return only JSON matching the schema.
            """
        ),
        (
            "human",
            """
JOB DESCRIPTION:
{jd}

RESUME JSON:
{resume_json}
            """
        )
    ]
)
