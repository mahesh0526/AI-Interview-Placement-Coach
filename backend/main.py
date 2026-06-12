from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AI Interview & Placement Coach",
    description="Backend API for the AI Interview & Placement Coach project",
    version="1.0.0",
)


class RoadmapRequest(BaseModel):
    skills: list[str]
    target_company: str


class RoadmapResponse(BaseModel):
    roadmap: list[str]


@app.get("/")
def read_root():
    return {"message": "AI Interview & Placement Coach Backend Running"}


@app.post("/generate-roadmap", response_model=RoadmapResponse)
def generate_roadmap(request: RoadmapRequest):
    roadmap = [
        "Learn DSA",
        "Practice Aptitude",
        "Learn OOP",
        "Mock Interviews",
    ]
    return RoadmapResponse(roadmap=roadmap)
