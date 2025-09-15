from typing import List

from pydantic import BaseModel, Field, RootModel

class ContentAnalysisHttpRequest(BaseModel):
    contents: List[str] = Field(
        min_length=1,
        title="Contents",
        description="Text to run detection on",
    )

class ContentAnalysisResponse(BaseModel):
    start: int = Field(example=0)
    end: int = Field(example=14)
    detection_type: str = Field(example="hap")
    text: str = Field(example="I hate aliens!")
    detection: str = Field(example="has_hap")
    score: float = Field(example=0.923)

class ContentsAnalysisResponse(RootModel):
    root: List[List[ContentAnalysisResponse]] = Field(
        title="Response Text Content Analysis Unary Handler Api V1 Text Content Post"
    )

class Error(BaseModel):
    code: int
    message: str