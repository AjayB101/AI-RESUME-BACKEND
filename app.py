from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ai_service import tailor_resume
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Resume Tailor API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResumeRequest(BaseModel):
    jd: str
    resume_json: dict


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/tailor-resume")
async def tailor_resume_api(payload: ResumeRequest):
    try:
        response = await tailor_resume(
            payload.jd,
            payload.resume_json,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    try:
        return response.model_dump()
    except Exception:
        # If response is already a dict or serializable, return as-is
        return response
